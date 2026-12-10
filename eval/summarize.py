"""Summarize actual provider usage and manual scores in the assignment's table format."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "eval"


def main():
    pricing = json.loads((EVAL / "model_pricing.json").read_text(encoding="utf-8"))
    for key in ("input_usd_per_1m_tokens", "output_usd_per_1m_tokens", "usd_to_inr"):
        if not isinstance(pricing.get(key), (int, float)):
            raise SystemExit(f"Set {key} in eval/model_pricing.json to the actual rate used.")
    scorecard_path = EVAL / "scorecard.json"
    scorecard = json.loads(scorecard_path.read_text(encoding="utf-8")) if scorecard_path.exists() else {}
    total_questions = len([line for line in (EVAL / "questions.txt").read_text(encoding="utf-8").splitlines() if line.strip()])
    rows = []
    for version, filename in (("Baseline", "results_baseline.json"), ("Mine", "results_optimized.json")):
        items = json.loads((ROOT / filename).read_text(encoding="utf-8"))
        measured_models = {item["model"] for item in items if item.get("model")}
        if measured_models and measured_models != {pricing["model"]}:
            raise SystemExit(f"Pricing model {pricing['model']} does not match measured model(s): {sorted(measured_models)}")
        n = len(items)
        avg_in = sum(item["input_tokens"] for item in items) / n
        avg_out = sum(item["output_tokens"] for item in items) / n
        usd = (avg_in * pricing["input_usd_per_1m_tokens"] + avg_out * pricing["output_usd_per_1m_tokens"]) / 1_000_000 * 1000
        inr = usd * pricing["usd_to_inr"]
        avg_latency = sum(item["latency_s"] for item in items) / n
        provider_latencies = [item["provider_latency_s"] for item in items if item.get("llm_called")]
        avg_provider_latency = sum(provider_latencies) / len(provider_latencies) if provider_latencies else 0
        scores = scorecard.get(version.lower() if version == "Baseline" else "optimized", [])
        good = f"{sum(score['good'] for score in scores)}/{total_questions}" if len(scores) == total_questions else "pending manual review"
        rows.append((version, avg_in, avg_out, inr, avg_latency, avg_provider_latency, good))
    print("Version | Avg input tokens | Avg output tokens | Est. cost / 1,000 (INR) | Avg latency incl. skipped (s) | Avg provider latency (s) | Good answers")
    for row in rows:
        print(f"{row[0]} | {row[1]:.1f} | {row[2]:.1f} | ₹{row[3]:.4f} | {row[4]:.3f} | {row[5]:.3f} | {row[6]}")
    print(f"Cost formula: ((avg input × ${pricing['input_usd_per_1m_tokens']}/1M) + (avg output × ${pricing['output_usd_per_1m_tokens']}/1M)) × 1,000 × ₹{pricing['usd_to_inr']}/USD")


if __name__ == "__main__":
    main()
