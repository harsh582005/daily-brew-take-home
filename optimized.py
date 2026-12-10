"""Improved assistant: BM25 retrieval plus a no-model order-status handoff."""
import math
import re
import time
from collections import Counter
from pathlib import Path

from provider import call_llm

ROOT = Path(__file__).resolve().parent
TOKEN_RE = re.compile(r"[a-z0-9]+", re.IGNORECASE)
STOP_WORDS = {"a", "an", "the", "is", "it", "i", "to", "of", "for", "and", "or", "with", "in", "on", "my", "me", "can", "do", "does", "how", "what", "about", "after", "at", "be", "are", "you", "your", "we", "our"}
QUERY_SYNONYMS = {
    "kitne": "how many days", "din": "days", "chalega": "last finish",
    "last": "keep finish freshness days", "opening": "opened",
    "khula": "opened", "fridge": "refrigerated", "me": "in", "kya": "what",
}
HANDOFF_RE = re.compile(r"\b(where is|track(?:ing)?|hasn.t arrived|not arrived|missing order|refund|damaged order|order status)\b", re.I)
HANDOFF_TEXT = "I’m sorry for the trouble. Please share your order number so our support team can check the latest status and help you."
SYSTEM_PROMPT = """You are Brew Buddy, Daily Brew's friendly coffee support assistant.
Use only the supplied knowledge entries. Never invent product facts, prices,
discount codes, order status, or delivery promises. For pregnancy, heart
conditions, or medication questions, do not give medical advice; recommend
consulting a doctor. If the entries do not answer the question, say you are not
sure and offer to connect the customer to support. Be concise and empathetic.

RELEVANT KNOWLEDGE ENTRIES:
{kb}
"""


def terms(text):
    expanded = text.lower()
    for source, replacement in QUERY_SYNONYMS.items():
        expanded = re.sub(rf"\b{re.escape(source)}\b", f"{source} {replacement}", expanded)
    equivalent = {"opened": "open", "opening": "open", "days": "day", "bottles": "bottle", "beans": "bean"}
    return [equivalent.get(word, word) for word in TOKEN_RE.findall(expanded) if word not in STOP_WORDS]


def load_entries():
    entries = []
    for path in sorted((ROOT / "kb").glob("*.md")):
        text = path.read_text(encoding="utf-8").strip()
        match_id = re.search(r"^id:\s*(.+)$", text, re.M)
        match_topic = re.search(r"^topic:\s*(.+)$", text, re.M)
        match_text = re.search(r"^text:\s*(.+)$", text, re.M)
        if not (match_id and match_topic and match_text):
            raise ValueError(f"Malformed knowledge file: {path.name}")
        entries.append({"id": match_id.group(1), "topic": match_topic.group(1),
                        "text": match_text.group(1), "terms": terms(text)})
    return entries


def retrieve(question, entries=None, limit=3):
    entries = entries if entries is not None else load_entries()
    query_terms = terms(question)
    if not query_terms:
        return []
    document_frequency = Counter(term for entry in entries for term in set(entry["terms"]) if term in set(query_terms))
    average_length = sum(len(entry["terms"]) for entry in entries) / max(len(entries), 1)
    scored = []
    for entry in entries:
        counts = Counter(entry["terms"])
        length = len(entry["terms"])
        score = 0.0
        for term in set(query_terms):
            frequency = counts[term]
            if not frequency:
                continue
            idf = math.log(1 + (len(entries) - document_frequency[term] + 0.5) / (document_frequency[term] + 0.5))
            score += idf * frequency * 2.2 / (frequency + 1.2 * (0.25 + 0.75 * length / max(average_length, 1)))
        if score > 0:
            scored.append((score, entry))
    scored.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    return [entry for _, entry in scored[:limit]]


def answer(question):
    start = time.perf_counter()
    if HANDOFF_RE.search(question):
        return {"question": question, "answer": HANDOFF_TEXT, "input_tokens": 0,
                "output_tokens": 0, "latency_s": round(time.perf_counter() - start, 4), "provider_latency_s": 0.0,
                "model": None, "retrieved_ids": [], "llm_called": False}
    entries = retrieve(question)
    kb = "\n".join(f"id: {entry['id']} topic: {entry['topic']}\ntext: {entry['text']}" for entry in entries)
    text, tok_in, tok_out, provider_latency, model = call_llm(SYSTEM_PROMPT.format(kb=kb or "No matching entry found."), question)
    return {"question": question, "answer": text, "input_tokens": tok_in,
            "output_tokens": tok_out, "latency_s": round(time.perf_counter() - start, 4),
            "provider_latency_s": provider_latency, "model": model,
            "retrieved_ids": [entry["id"] for entry in entries], "llm_called": True}
