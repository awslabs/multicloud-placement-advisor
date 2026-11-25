# How the AI Is Used

Where the Multicloud Placement Advisor uses AI, what each AI task decides, and how its work is checked and put in your hands. This guide follows the app in order: the questions, the analysis, Review & Adjust, then the results.

Each task has its own page with the detail. This page is the overview.

---

## Words used in this guide

- **Amazon Bedrock** — the AWS service the tool uses to run AI models. Every AI task uses the model the deployment is configured with.
- **Validated** — an answer the AI checked during the assessment, which gave it its tier.
- **Tier** — Small, Medium or Large: how strongly something applies. Each tier covers a band of a scale from 1 up to at most 10; the bands are set on Configure Model.
- **Quote** — words copied from your answer that the AI must give as evidence. The tool checks they really are your words.

---

## In short

The AI reads your answers and proposes judgements. It never sets a score you cannot see and change, and it does not do the final calculation.

| When | AI task | What it decides | Detail |
|---|---|---|---|
| During the questions | **Validating your answers** | Whether an answer has enough detail, its tier, and follow-up questions when it does not | [Validating your answers](./validating-answers.md) |
| When you finish the questions | **Sizing factors** | Whether each Yes affects each factor, and by how much | [Sizing factors](./sizing-factors.md) |
| When you finish the questions | **Finding requirements** | Which technical requirements your answers show, and how difficult each one is | [Finding requirements](./finding-requirements.md) |
| When you finish the questions | **Scoring gravity** | How strongly each answer ties the workload to each provider | [Scoring gravity](./scoring-gravity.md) |
| On the Results page | **The results chat** | Answers to your questions about your results | [The results chat](./results-chat.md) |

---

## Rules every AI task follows

- **Your answers are the evidence.** Every judgement in validation and the analysis must quote your own words. A quote that is not in your answer is refused. Most tasks ask the AI again with the failure listed; when finding requirements, a link whose quote is not your words is not proposed.
- **Its output is checked in code.** Validation and the analysis return a fixed structure that the tool checks: the quotes, that each tier and score is allowed, and that values stay inside their tier's band. The chat's replies are checked sentence by sentence before you see them.
- **No guessing on failure.** If the AI's output still fails its checks, or a call fails, the task fails openly with its cause, and no default value is filled in. Two tasks differ: in validation, if the AI's claim that an answer has enough detail still fails its checks, the answer counts as not having enough detail, so you get follow-up questions; in the chat, you see a short error and can ask again.
- **You review everything.** Every value the AI proposes is shown in Review & Adjust, with its reason, and you can change it.
- **No AI in the calculation.** The scores on the Results page are calculated from the values you accepted, by formulas you can see.
- **Findings, not decisions.** The tool reports findings about your workload. It does not recommend a provider, and the chat will not either.
- **Content filtering on a deployed stack.** Every AI call goes through the stack's Bedrock guardrail, a content filter. A local run has no guardrail.

---

## 1. During the questions

### What Happens

When you click **Validate & Continue**, the AI checks your answer against the question's severity test: the description of what a Small, Medium and Large case looks like. For a question with providers, it checks each provider's details separately.

- If the answer has enough detail, it gets its **tier**. That tier is kept for the requirements and gravity the answer creates. Factors are judged separately, each against its own test.
- If not, you see follow-up questions asking for the missing details.
- An answer under 10 characters is not sent to the AI: you are asked for more detail.
- If the check itself fails, you can **Retry check**, or **Continue without validation**. An answer you do not validate is sized later by a fixed calculation instead of the AI, and is marked ⚠ in Review & Adjust.

When you upload a scenario, each answer is checked the same way on the **Scenario Validation** page.

See [Validating your answers](./validating-answers.md).

---

## 2. When you finish the questions

### What Happens

The analysis runs three AI tasks at the same time, on your Yes answers. Sizing factors and scoring gravity read only validated answers; finding requirements decides links for every Yes answer and sizes only the validated ones:

- **Sizing factors**, for readiness;
- **Finding requirements**, for readiness;
- **Scoring gravity**, for gravity.

All three must succeed. If one fails, the whole analysis fails, shows the cause and offers **Retry analysis**; no partial result is shown.

---

## 3. Review and Adjust

### What Happens

Review & Adjust shows everything the three analysis tasks proposed, section by section: factor values, then requirements, then provider gravity. Each value has the AI's reason. You can change it and give your own reason, link a factor or requirement the AI did not link, or unlink a requirement. Values from answers you did not validate are marked ⚠.

When you click **Accept and Continue**, the results are calculated from the values you accepted. There is no AI in this step.

---

## 4. The results

### What Happens

**Ask About This Report** opens the results chat. It is given your results, your Review & Adjust changes and the worked calculations, and answers questions about them. It does not change your results, and it does not tell you which provider to choose. See [The results chat](./results-chat.md).

---

## Related documentation

- [Your Workload Details](../workload-details.md) — what the AI is told about your workload
- [Multicloud Readiness](../readiness.md) and [Gravity](../gravity.md) — where each AI task fits in the results
- [How the Tool Is Tested](../../testing/how-the-tool-is-tested.md) — how the AI's behaviour is tested
- [Architecture](../../reference/architecture.md) — where the AI calls run and how they are secured
