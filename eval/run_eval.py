"""Run both implementations on exactly the same 15 questions and capture usage."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import baseline
import optimized


def main():
    questions = [line.strip() for line in (ROOT / "eval" / "questions.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    for name, implementation in (("baseline", baseline), ("optimized", optimized)):
        print(f"Running {name} on {len(questions)} questions…")
        results = []
        for number, question in enumerate(questions, 1):
            print(f"  {number}/{len(questions)}", flush=True)
            results.append(implementation.answer(question))
        output = ROOT / f"results_{name}.json"
        output.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved {output.name}")


if __name__ == "__main__":
    main()
