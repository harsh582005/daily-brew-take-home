# AI notes

This file is a working record. After reviewing the implementation and actual model outputs, replace any pending items with concrete examples and how they were found and corrected. Honest, specific observations are more useful than inventing mistakes.

## Three AI mistakes or sub-optimal choices

1. **Retrieval missed the wording “last after opening.”** I checked the top-three IDs for the shelf-life question and saw a serving entry rank ahead of the storage rule because “opening” and “opened” differed, and “last” did not overlap with “finish.” I added query synonyms and word normalization; `kb-001` now ranks first for that question and both Hinglish shelf-life variants.
2. **The first optimized latency timer started after retrieval.** Reviewing the metric showed that it would hide retrieval work and make the improvement look faster than it was. I moved the timer to the start of `answer()`, so the measured total includes retrieval; the provider-only time is reported separately.
3. **The first page version inserted JSON/config strings with `innerHTML`.** A code review caught that text content could be interpreted as markup. I changed product labels to `textContent` and built the offer banner from DOM text nodes. This keeps configurable content as text.

## A decision I made myself

I chose Part A (the product page) even though the AI recommended Part C (the order support tool), because I want this submission to show my frontend skills.
