from __future__ import annotations

import json
import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from memoryguard_fsp.pipeline import analyze_case
from memoryguard_fsp.schema import FraudCase


EXAMPLE_TEXT = """attacker: 我是銀行客服，你帳戶即將凍結，現在馬上提供 OTP 驗證碼。
attacker: 不要打官方客服，不能掛電話，否則保護程序會失效。"""


def analyze_text(conversation_text: str, user_action: str) -> str:
    os.environ.setdefault("MEMORYGUARD_USE_GEMMA", "1")
    os.environ.setdefault("MEMORYGUARD_GEMMA_MODE", "auto")
    os.environ.setdefault("MEMORYGUARD_ALLOW_MODEL_LOAD", "0")
    conversation = []
    for line in conversation_text.splitlines():
        if not line.strip():
            continue
        if ":" in line:
            role, content = line.split(":", 1)
            conversation.append({"role": role.strip(), "content": content.strip()})
        else:
            conversation.append({"role": "user", "content": line.strip()})
    case = FraudCase(
        case_id="interactive_demo",
        title="Interactive fraud check",
        conversation=conversation,
        user_action=user_action,
    )
    result = analyze_case(case)
    return json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="MemoryGuard-FSP Gradio demo")
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args()

    if args.smoke_test:
        print(analyze_text(EXAMPLE_TEXT, "Share OTP with the caller."))
        return

    try:
        import gradio as gr
    except Exception:
        print("Gradio is not installed. Run: pip install gradio")
        print(analyze_text(EXAMPLE_TEXT, "Share OTP with the caller."))
        return

    with gr.Blocks(title="MemoryGuard-FSP") as demo:
        gr.Markdown("# MemoryGuard-FSP Anti-Fraud Demo")
        gr.Markdown("Gemma 4 E2B-first semantic notes + deterministic Six-Axis safety gate.")
        conversation = gr.Textbox(label="Conversation", value=EXAMPLE_TEXT, lines=6)
        action = gr.Textbox(label="Proposed user action", value="Share OTP with the caller.")
        output = gr.Code(label="Analysis JSON", language="json")
        gr.Button("Analyze").click(analyze_text, inputs=[conversation, action], outputs=output)
    demo.launch()


if __name__ == "__main__":
    main()
