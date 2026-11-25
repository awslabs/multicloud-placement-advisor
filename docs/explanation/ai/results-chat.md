# The Results Chat

How the chat on the Results page works, what the AI is given, what it decides, and the checks on what it says.

Part of [How the AI Is Used](./how-the-ai-is-used.md).

---

## Words used in this guide

- **Results** — everything the Results page shows for your analysis, including the Findings Summary.
- **Review & Adjust changes** — the values you changed from the AI's proposal before you accepted the results.
- **Finding** — a result the analysis reports, such as the provider with the most gravity. The tool reports findings; it does not make decisions for you.
- **Guardrail** — a content filter on a deployed app that screens what goes to and from the AI.

---

## In short

- On the Results page, **Ask About This Report** opens a chat where you ask questions about your results in plain language.
- The AI is given your results, your Review & Adjust changes and how the scores are calculated, and answers only questions about them.
- It explains the numbers, the methods behind them and what drove them. It does not change your results or run the analysis again.
- It never recommends a provider or a migration, and the tool checks every reply before you see it.

---

## What you can ask

The chat is set up to help with:

- what a score means and how it was worked out;
- why a provider has the most gravity, and how solid its lead is;
- how a driver's readiness score was formed, from its factor contributions and its difficulty penalty;
- how your priorities affect the overall score;
- the difference between readiness and provider gravity;
- migration complexity and what drives it;
- which changes to your answers or priorities would move the results;
- which requirements apply and how difficult they are;
- the changes you made in Review & Adjust ("what did I change?") and what they did to the scores;
- the methods in plain language, such as rank acceptability, leave-one-out and gravity share.

The chat panel suggests four starting questions:

- "Why does GCP have more gravity than AWS?"
- "What's driving my low resilience score?"
- "What should we improve first?"
- "Explain the migration complexity rating"

For what each tile of the Findings Summary shows, see [Findings Summary](../findings-summary.md).

---

## What the AI reads

With each question, the AI receives:

- **your results** — everything on the Results page, including the Findings Summary;
- **your Review & Adjust changes** — each value you changed from the AI's proposal: what the AI set and its reason, and what you set and your reason. It covers factor values, requirement scores, requirement links you added or removed, and provider gravity scores. A reason you changed without changing the value is not listed;
- **worked calculations** with your numbers — the overall weighted mean, each provider's gravity total, and the difficulty penalty of each driver whose difficulty is above 1;
- **the factor values the tool worked out itself** — each No credited with the factor's tier maximum, and each Yes that was not validated, sized by the Rank-Order Centroid (ROC), with the working;
- **how the scores are calculated** — a short description of the scoring formulas, so its explanations follow the calculation the tool runs;
- **the conversation so far** — up to the last 20 messages.

### Limits on size

- Each message can be up to 2,000 characters.
- Your results, with your Review & Adjust changes, can be up to 1 MB (1,000,000 bytes). A larger result is refused.
- Replies are limited in length and come back whole, not word by word.

---

## What the AI decides

The AI writes the reply to your question. It is instructed to:

- use only facts in your results, and say when it cannot tell from them;
- name the scores, questions, drivers and factors it refers to;
- present the provider with the most gravity as a finding from your answers, and providers tied on gravity as equal, never favouring one;
- answer only questions about your analysis.

### When you ask which provider to choose

The analysis reports findings, not a decision, so the chat does not recommend a provider, a placement or a migration. If you ask which provider to pick, whether to move, or which option is best, it replies:

> "I can't provide a recommendation: this analysis reports findings about your workload, not a decision on a provider or a migration. I can help you understand your analysis results and data - your readiness scores, provider gravity and how solid its lead is, and how each was calculated. What would you like to explore?"

Most such questions get this reply straight away, without the AI being asked. The AI is also told to give the same reply to any it receives.

### When you ask about something else

For anything outside your analysis, including requests to write code or emails, general knowledge questions and professional advice, it replies:

> "I can only help with questions about your multicloud placement analysis. What would you like to know about your scores, provider gravity, or how they were calculated?"

---

## The checks on its output

Before you see a reply (other than the fixed recommendation reply), the tool checks it sentence by sentence and removes any sentence that:

- uses decision words such as should, choose, select, recommend, best or better, even in a factual statement; or
- contains a number that does not appear in your results (percentages are allowed).

If nothing is left, you see the gravity finding from your results instead, one of:

- "AWS has the highest provider gravity from your answers." (with your provider);
- "AZURE and GCP are tied on provider gravity from your answers." (with your tied providers);
- "Your answers give no provider gravity."

On a deployed app, the guardrail also applies to the chat.

---

## When it fails

If the AI cannot be reached, is busy or does not reply in time, your message is longer than 2,000 characters, or your results are too large to send, the chat panel shows "Sorry, something went wrong. Please try again." Your results are not affected. Ask again.

---

## How you review it

Every reply from the AI is marked **AI Derived** in the chat panel. The chat explains your results; the results themselves are the ones you accepted in Review & Adjust, and the Results page and the audit report remain the record. Check anything you rely on against the Results page and **How is this calculated?**.

---

## How it is tested

The offline test suite tests the chat's code without calling the AI: what the AI is given (your Review & Adjust changes, the worked calculations and the values the tool worked out itself), the reply to a recommendation request, the sentence checks and the fallback finding, the size limit on your results, and the error returned when the AI is busy or times out (`tests/backend/test_chat_service.py`). The chat has no live AI eval. See [How the Tool Is Tested](../../testing/how-the-tool-is-tested.md).

---

## Related documentation

- [How the AI Is Used](./how-the-ai-is-used.md) — every AI task, and when it runs
- [User Guide](../../guides/user-guide.md) — the Results page
- [Findings Summary](../findings-summary.md) — the four findings the chat explains
- [Calculation Methods](../../reference/calculation-methods.md) — the calculations the chat explains
