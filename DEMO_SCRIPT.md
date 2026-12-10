# Five-minute demo outline

Use this as a speaking guide, not as a script to read word for word. Record only after the evaluation table contains real measurements and answer scores.

## 0:00–0:20 — Set the context

“This take-home includes the Brew Buddy assistant and a reusable Daily Brew product page. I chose the product page because I wanted to show my frontend skills. I’ll first show the two product records using one template, then explain how the assistant reduces prompt size and handles order questions.”

## 0:20–1:15 — Show Part A

- Open the Classic product page and point out price, benefits, ingredients, FAQs, and reviews.
- Switch to Hazelnut and show that the same layout is rendered from `products/hazelnut.json`.
- Show `config/offer.json`; explain that its start and end dates determine whether the banner appears.
- Resize the browser to 375 px and briefly show the mobile layout.

## 1:15–2:40 — Explain Part B

- Show the 16-entry `kb/` folder and the 15 questions plus their expected-answer checklist.
- Compare `baseline.py`, which includes the whole knowledge base, with `optimized.py`, which ranks entries using BM25 and includes at most three.
- Explain the local no-model handoff for an order-status question.
- Demonstrate one safety case and one unanswerable question from the real evaluation output.

## 2:40–3:50 — Show evidence

- Open the completed README results table and explain the exact cost formula and pricing snapshot.
- Show the manual scorecard and one answer you marked bad, explaining what was missing or unsafe.
- Do not claim savings or quality parity unless the measured table supports that claim.

## 3:50–4:35 — Walk through one AI mistake

Use a concrete item from `AI_NOTES.md`. Explain how you noticed it, the correction, and what check showed the correction worked.

## 4:35–5:00 — Close

“With another week I’d grow the multilingual evaluation set, compare retrieval recall, and add an authenticated support lookup. The repository includes the run steps and the choices I made.”

## Before recording

- Replace the pending results with actual provider measurements and manually reviewed scores.
- Check both products and the active/expired offer states.
- Capture the page at 375 px.
- Avoid showing API keys, local `.env` contents, account settings, or private browser tabs.
