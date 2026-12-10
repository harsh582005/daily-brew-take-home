# Codex conversation excerpt

This is a copy of the user-facing conversation for this assignment. It does not include tool calls or a full platform export; add the full Codex session export before submission if available. No API key was entered in this chat.

## User

“this task is given by one company i want to perform this with you are help and i need to understand every aspect of this task”

## Assistant

“I’ll read the assignment first, separate the company’s requirements from your request, then we can work through it step by step so you understand each part as we implement it.”

## Assistant

“I reviewed the assignment. The company’s instructions are: **complete Part B, then choose either Part A or Part C**. Bonus items are optional. The assignment estimates 12–15 hours over five days from when you received it. We can work through the code together, and I’ll explain the choices as we go.

**What Part B asks you to build:** an AI coffee assistant that answers from its knowledge base. You’ll add entries to the knowledge base, write 15 test questions (including medical, off-topic, angry, Hinglish, and unanswerable cases), and improve the starter version in at least one way—such as retrieving only relevant entries or routing simple questions to a cheaper model. Then you’ll compare both versions on cost, tokens, latency, and answer quality. Those measurements and your own review of the answers matter.

**The choice:** Part A is a reusable product page driven by JSON, with two example products and a date-controlled offer banner. Part C is a support tool that searches orders, suggests editable replies for open tickets, and flags delayed shipments or repeat tickets. I recommend Part C if you want to demonstrate Python and data handling; Part A is a better fit if you want to emphasize frontend work.

The submission also needs project instructions for your AI tool (`AGENTS.md` or `CLAUDE.md`), AI session logs, `AI_NOTES.md` describing three AI mistakes you caught and one decision you made yourself, a README with run steps and results, a GitHub repo, and a short demo video.”

## User

“i think we can start with part A”

## Assistant

“Great—we’ll pair **Part A with the required Part B**. We’ll build the product page from JSON and verify it displays both products, then work through the Brew Buddy assistant and its measurements. I’ll explain the requirements and implementation choices as we go.”

## User

“ok”

## Assistant

“I’ll start with a small project structure for both parts, keeping the product content in JSON and the assistant’s knowledge base separate. I’ll begin with Part A so you can see the reusable page idea in practice, then we’ll add Part B and its measurements.”

## Assistant

“Part A is now wired so one page template loads either product from its own JSON file; the offer dates are in a separate config file. That means changing products or promotion dates won’t require editing the page layout. Next I’ll check both product views at phone width, then we’ll build the assistant baseline and its improvement.”

## User

“anything left for the submission”

## Assistant

“Yes. The project foundation is ready, but these submission steps remain:

- Run Part B with a real model and record actual token use and latency.
- Review and score all 15 answers against `eval/expected.md`, then fill the results table in the README.
- Check Part A at 375 px and verify both products and the offer banner display correctly.
- Add your exported AI session log to `ai-logs/`.
- Create or push the project to GitHub and submit the repo link.
- Record the demo video (up to five minutes), including your results table and one AI mistake you caught.”

## User

“so do all those”

## Assistant

“I’ll continue through the remaining items. I’ll keep any API key out of chat and the repository; the real model run needs a key available locally and network access. I’ll first finish the local checks and prepare the repo materials, while I check what access is available for the model run and GitHub submission.”

## User decisions

- Chose Part A to show frontend skills.
- Asked to complete the remaining submission preparation.
- Chose a public GitHub repository.
- Chose to keep the provider evaluation offline until later.
