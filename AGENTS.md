# Project guide for AI coding tools

## Goal
Build the Daily Brew take-home assignment: required Part B (Brew Buddy cost/quality improvement) and chosen Part A (JSON-driven product page).

## Working conventions
- Explain decisions and tradeoffs to the candidate as we work; keep implementation readable for a junior engineer to discuss in a live interview.
- Keep product content in `products/*.json`, promotional dates and copy in `config/offer.json`, and assistant knowledge in `kb/`.
- Keep API credentials out of source control. Use `.env.example` and a local `.env` ignored by Git.
- Preserve and improve the supplied baseline instead of replacing it without explanation.
- Do not make up evaluation results. Run the same questions against both versions, record actual usage and latency, and manually score answers against `eval/expected.md`.
- Prefer small, standard-library implementations before adding dependencies.

## Run
Part A: `python -m http.server 8000` from the project root, then open `http://localhost:8000`.
Part B: see the README after the assistant implementation and install steps are added.

## Safety and scope
- Brew Buddy only answers from the local knowledge base, declines medical advice, and hands order status questions to support.
- Never commit secrets or real customer data. Part C is not selected for this project.
