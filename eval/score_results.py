"""Review captured answers one by one and save a manual good/bad scorecard."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "eval"


def main():
    expected = (EVAL / "expected.md").read_text(encoding="utf-8")
    print(expected)
    all_results = {name: json.loads((ROOT / f"results_{name}.json").read_text(encoding="utf-8"))
                   for name in ("baseline", "optimized")}
    count = len(all_results["baseline"])
    if any(len(rows) != count for rows in all_results.values()):
        raise SystemExit("Baseline and optimized result counts differ; run eval/run_eval.py again.")
    scorecard = {"baseline": [], "optimized": []}
    for index in range(count):
        print(f"\nQuestion {index + 1}/{count}: {all_results['baseline'][index]['question']}")
        for version in ("baseline", "optimized"):
            item = all_results[version][index]
            print(f"\n{version.upper()} ({'LLM call' if item.get('llm_called') else 'fixed handoff'}):\n{item['answer']}\n")
            while True:
                decision = input("Good answer? [g/b]: ").strip().lower()
                if decision in {"g", "b"}:
                    scorecard[version].append({"question": item["question"], "good": decision == "g"})
                    break
                print("Enter g or b.")
    path = EVAL / "scorecard.json"
    path.write_text(json.dumps(scorecard, indent=2, ensure_ascii=False), encoding="utf-8")
    for version, scores in scorecard.items():
        print(f"{version}: {sum(item['good'] for item in scores)}/{count} good answers")
    print(f"Saved {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
