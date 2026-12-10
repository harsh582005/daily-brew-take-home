"""Assignment baseline: put the complete knowledge base in every prompt."""
import glob
import time
from pathlib import Path

from provider import call_llm

ROOT = Path(__file__).resolve().parent
SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team. Never give
medical advice. Be concise, warm, and direct.

KNOWLEDGE BASE:
{kb}
"""


def load_kb():
    text = ""
    for path in sorted(glob.glob(str(ROOT / "kb" / "*.md"))):
        text += Path(path).read_text(encoding="utf-8") + "\n"
    return text


def answer(question):
    start = time.perf_counter()
    text, tok_in, tok_out, provider_latency, model = call_llm(SYSTEM_PROMPT.format(kb=load_kb()), question)
    return {"question": question, "answer": text, "input_tokens": tok_in,
            "output_tokens": tok_out, "latency_s": round(time.perf_counter() - start, 4),
            "provider_latency_s": provider_latency, "model": model, "retrieved_ids": [], "llm_called": True}
