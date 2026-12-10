# Daily Brew take-home

This project covers **Part B (required)** and **Part A (chosen)**. It uses the company's fictional Daily Brew brand and no real customer data.

## Project status

- Part A: the Classic and Hazelnut product pages use the same template and separate JSON files. The offer banner is controlled by `config/offer.json` and appears only between its configured dates, inclusive.
- Part B: the supplied full-KB baseline is retained in `baseline.py`. `optimized.py` retrieves up to three entries with a small BM25 ranker and answers clear order-status/refund handoffs without calling a model.
- Evaluation questions and expected-answer criteria are in `eval/`. **Measured results and answer scores are not filled in yet.** Do not present placeholder values as evaluation results; complete the provider run and manual scorecard below.

## Run Part A (under 5 minutes)

Requires Python 3.10 or newer; the web page itself uses no JavaScript package installation.

1. Open a terminal in this folder.
2. Run `python -m http.server 8000`.
3. Open `http://localhost:8000`.
4. Use the product selector at the bottom to switch between Classic and Hazelnut, or open `http://localhost:8000/?product=hazelnut` directly.

The product data is in `products/classic.json` and `products/hazelnut.json`; the active offer and dates are in `config/offer.json`. The browser fetch API needs a local web server; opening `index.html` directly as a file will not load JSON reliably.

## Run Part B

The model adapter uses an OpenAI-compatible Chat Completions endpoint and Python's standard library. By default it targets OpenAI; `OPENAI_BASE_URL` can point to another compatible provider.

1. Copy `.env.example` to `.env` and add your provider API key locally. Never paste the key into chat, commit `.env`, or include it in AI logs.
2. Set `BREW_MODEL` to a model enabled for your account. Set `OPENAI_BASE_URL` only if you are using another compatible provider.
3. Check `eval/model_pricing.json` and enter the actual provider's input and output price per million tokens and the USD/INR conversion rate you choose. Keep the pricing source and check date with the numbers.
4. Run `python eval/run_eval.py`. It sends the same 15 questions to the baseline and improved assistant. The order handoff is local and should be counted as zero tokens and zero provider calls.
5. Read every answer against `eval/expected.md`, then run `python eval/score_results.py` and mark each answer good (`g`) or bad (`b`).
6. Run `python eval/summarize.py` to print the README table using provider-reported token usage and measured latency.

The exact cost formula is `((avg input tokens Ã— input USD / 1,000,000) + (avg output tokens Ã— output USD / 1,000,000)) Ã— 1,000 Ã— USD/INR`. The reported cost is an estimate based on the price snapshot you enter; it excludes taxes and any provider-specific fees. For a skipped question, token counts are zero. Latency includes assistant-side work; the provider latency is also printed separately to make the network/model portion visible.

## Results

Pending the first real provider run and manual review. Fill this table from `python eval/summarize.py`; do not estimate or fabricate measured values.

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (â‚¹) | Avg latency (s) | Good answers (out of 15) |
|---|---:|---:|---:|---:|---:|
| Baseline | Pending | Pending | Pending | Pending | Pending |
| Mine | Pending | Pending | Pending | Pending | Pending |

## Design choices

- **BM25 retrieval:** this ranks entries using word overlap weighted by how informative a term is, so each model prompt carries only the top three entries instead of all 16. A few query synonyms cover the two Hinglish shelf-life examples. This is deterministic and has no embedding API cost.
- **Local support handoff:** explicit missing-order, tracking, and refund questions receive a fixed empathetic request for the order number. This saves a model call and avoids inventing order details; a real deployment would connect the handoff to an authenticated support workflow.
- **Same model for both versions:** isolates the savings from retrieval and the handoff. It makes the baseline comparison easier to interpret.
- **Safety:** the system prompt and KB both prohibit medical advice, and unknown product facts should be escalated rather than guessed.

## If I had one more week

I would add a larger, human-reviewed multilingual evaluation set; compare BM25 with embeddings on retrieval recall; add a real order lookup only behind authentication and least-privilege access; and monitor answer quality, handoff rate, latency, and cost before gradually releasing to customers.

## Safe product-page release (bonus)

Preview both JSON products on desktop and at 375 px, validate every JSON file, check the active and expired offer dates, and review accessibility and links before release. Publish behind a feature flag or staged rollout, monitor errors and conversion, and keep the previous page bundle available for a quick rollback.

## Interview preparation

Be ready to explain BM25 scores, why the top-three cutoff is used, what happens when retrieval finds no entry, why order questions are skipped, and how API usage differs from local token estimates. Do not claim the results are good until you have reviewed and scored each answer yourself.

