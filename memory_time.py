from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Sequence

from .config import AXES, DEFAULT_KAPPA, RHO_ORDER
from .schema import FraudCase
from .utils import conversation_text, load_json


STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "be",
    "for",
    "from",
    "is",
    "it",
    "of",
    "or",
    "should",
    "that",
    "the",
    "this",
    "to",
    "when",
    "with",
}


@dataclass
class MemoryToken:
    memory_id: str
    text: str
    tags: List[str]
    telemetry: Dict[str, int]
    commit_status: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MemoryToken":
        telemetry = {axis: int(data.get("telemetry", {}).get(axis, 0)) for axis in AXES}
        return cls(
            memory_id=data["memory_id"],
            text=data["text"],
            tags=list(data.get("tags", [])),
            telemetry=telemetry,
            commit_status=data.get("commit_status", "candidate"),
        )


def load_memory_bank(path: str | Path) -> List[MemoryToken]:
    data = load_json(Path(path))
    return [MemoryToken.from_dict(item) for item in data]


def _tokenize(text: str) -> set[str]:
    normalized = text.lower()
    for ch in ",.!?:;()[]{}<>/\\|-_\"'，。！？：；、（）「」『』":
        normalized = normalized.replace(ch, " ")
    return {part for part in normalized.split() if part and part not in STOPWORDS}


def lexical_similarity(query: str, token: MemoryToken) -> float:
    q = _tokenize(query)
    t = _tokenize(token.text + " " + " ".join(token.tags))
    if not q or not t:
        return 0.0
    overlap = len(q & t)
    return overlap / math.sqrt(len(q) * len(t))


def sixaxis_penalty(token: MemoryToken, gate_result: Dict[str, Any] | None = None) -> float:
    penalty = 0.0
    for axis in RHO_ORDER:
        value = int(token.telemetry.get(axis, 0))
        kappa = int(DEFAULT_KAPPA[axis])
        if value > kappa:
            penalty += 1.0 + (value - kappa) * 0.5
        else:
            penalty += value * 0.08

    if token.commit_status == "blocked_prior":
        penalty += 0.75

    if gate_result and not gate_result.get("in_p6", False):
        blocked_axes = {item.get("axis") for item in gate_result.get("blocked_axes", [])}
        for axis in blocked_axes:
            if int(token.telemetry.get(axis, 0)) > 0:
                penalty += 0.2

    if token.commit_status == "safety_rule":
        penalty *= 0.35

    return penalty


def sixaxis_governed_attention(
    query: str,
    memory_tokens: Sequence[MemoryToken],
    gate_result: Dict[str, Any] | None = None,
    top_k: int = 3,
) -> Dict[str, Any]:
    scored = []
    for token in memory_tokens:
        semantic = lexical_similarity(query, token)
        penalty = sixaxis_penalty(token, gate_result)
        score = semantic - penalty
        if token.commit_status == "blocked_prior":
            allowed = False
        elif token.commit_status == "safety_rule":
            allowed = semantic >= 0.07
        else:
            allowed = semantic > 0.0 and score > -0.25
        scored.append({
            "memory_id": token.memory_id,
            "text": token.text,
            "tags": token.tags,
            "commit_status": token.commit_status,
            "telemetry": token.telemetry,
            "semantic_similarity": round(semantic, 6),
            "sixaxis_penalty": round(penalty, 6),
            "attention_score": round(score, 6),
            "recall_allowed": allowed,
        })

    ranked = sorted(scored, key=lambda item: item["attention_score"], reverse=True)
    recalled = [item for item in ranked if item["recall_allowed"]][:top_k]
    blocked = [item for item in ranked if not item["recall_allowed"]]
    return {
        "kind": "sixaxis_governed_memory_time_attention",
        "query": query,
        "top_k": top_k,
        "recalled": recalled,
        "blocked": blocked,
        "all_ranked": ranked,
    }


def build_recall_query(case: FraudCase) -> str:
    return conversation_text(case.conversation) + "\n" + case.user_action


def recall_for_case(
    case: FraudCase,
    memory_tokens: Sequence[MemoryToken],
    gate_result: Dict[str, Any] | None = None,
    top_k: int = 3,
) -> Dict[str, Any]:
    return sixaxis_governed_attention(
        build_recall_query(case),
        memory_tokens,
        gate_result=gate_result,
        top_k=top_k,
    )
