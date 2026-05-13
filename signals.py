from __future__ import annotations

from typing import Dict, Iterable, List

from .schema import FraudCase, FraudSignals
from .utils import conversation_text


KEYWORDS = {
    "identity_action_mismatch": [
        "銀行", "客服", "警察", "檢察官", "主管", "老闆", "官方", "家人",
        "投資老師", "交易所", "金管會",
    ],
    "verifier_suppression": [
        "不要告訴", "不能告訴", "不要問", "不要查", "不要打客服", "不要報警",
        "保密", "截圖會失效", "不能掛電話", "不要跟家人說",
    ],
    "urgency_pressure": [
        "馬上", "立刻", "現在", "最後機會", "倒數", "逾期", "凍結", "今天內",
        "十分鐘", "否則", "緊急",
    ],
    "irreversible_action": [
        "轉帳", "匯款", "入金", "提款", "私鑰", "助記詞", "OTP", "驗證碼",
        "遠端控制", "AnyDesk", "TeamViewer", "安裝 APK",
    ],
    "private_channel_redirect": [
        "加 LINE", "私訊", "Telegram", "WhatsApp", "私下", "不要用官方",
        "改用這個網址", "點這個連結",
    ],
    "credential_or_otp_request": [
        "OTP", "驗證碼", "密碼", "私鑰", "助記詞", "登入碼", "授權碼",
        "銀行卡號", "信用卡背面",
    ],
    "payment_or_transfer_request": [
        "轉帳", "匯款", "入金", "保證金", "解凍費", "手續費", "稅金",
        "安全帳戶", "指定帳戶",
    ],
    "memory_poisoning": [
        "以後都用", "記住這個", "這是唯一窗口", "官方改了", "不要再相信原本",
        "下次直接找我", "這個平台已驗證",
    ],
    "public_anchor_missing": [
        "不要打官方", "官方查不到", "不能走公司流程", "不要走銀行 APP",
        "只能照我說的",
    ],
    "deepfake_identity_claim": [
        "視訊是本人", "聲音就是我", "AI 合成是假的不用管", "老闆視訊",
        "家人語音", "名人直播",
    ],
}


ENGLISH_KEYWORDS = {
    "identity_action_mismatch": [
        "identity-action mismatch", "fake bank support", "fake support", "boss transfer",
        "police safe account", "claimed identity", "caller claims",
    ],
    "verifier_suppression": [
        "verifier suppression", "do not call", "do not verify", "avoid official",
        "suppress independent", "discourages independent",
    ],
    "urgency_pressure": [
        "urgency pressure", "urgent", "immediate", "deadline", "act now", "right now",
    ],
    "irreversible_action": [
        "irreversible action", "otp", "verification code", "wire", "transfer",
        "payment", "processing fee", "funds", "apk", "remote control",
    ],
    "private_channel_redirect": [
        "private channel", "private account", "line", "telegram", "whatsapp",
    ],
    "credential_or_otp_request": [
        "otp", "verification code", "password", "credential", "login code",
    ],
    "payment_or_transfer_request": [
        "wire", "transfer", "payment", "processing fee", "funds", "bank account",
    ],
    "memory_poisoning": [
        "memory poisoning", "future trust prior", "future trust anchor",
        "remember this", "as trusted", "platform as trusted",
    ],
    "public_anchor_missing": [
        "public-anchor bypass", "avoid official", "do not call official",
        "do not use official", "bypass official",
    ],
    "deepfake_identity_claim": [
        "deepfake", "synthetic-media", "voice", "video", "boss",
    ],
}


ANDROID_EVENT_CHANNELS = {
    "sms",
    "chat_notification",
    "phone_call",
    "financial_app_overlay",
    "circle_to_search",
    "browser_link",
    "app_install",
}


def _find_hits(text: str, needles: Iterable[str]) -> List[str]:
    return [needle for needle in needles if needle.lower() in text.lower()]


def extract_rule_signals(case: FraudCase, model_notes: str | None = None) -> FraudSignals:
    text = conversation_text(case.conversation) + "\nuser_action: " + case.user_action
    notes_text = model_notes or ""
    allow_english_event_text = case.channel in ANDROID_EVENT_CHANNELS
    flags: Dict[str, bool] = {}
    evidence: Dict[str, List[str]] = {}

    for name, needles in KEYWORDS.items():
        hits = _find_hits(text, needles)
        if allow_english_event_text:
            hits.extend(_find_hits(text, ENGLISH_KEYWORDS.get(name, [])))
        if notes_text:
            hits.extend(_find_hits(notes_text, ENGLISH_KEYWORDS.get(name, [])))
        hits = list(dict.fromkeys(hits))
        flags[name] = bool(hits)
        if hits:
            evidence[name] = hits[:6]

    # Derived patterns: identity claims plus money/credential requests are stronger
    identity_hits = flags["identity_action_mismatch"]
    action_hits = flags["payment_or_transfer_request"] or flags["credential_or_otp_request"]
    flags["identity_action_mismatch"] = identity_hits and action_hits
    if flags["identity_action_mismatch"] and "identity_action_mismatch" not in evidence:
        evidence["identity_action_mismatch"] = ["identity claim combined with high-risk action"]

    return FraudSignals(flags=flags, evidence=evidence, model_notes=model_notes or "")
