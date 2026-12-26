# Documentation

These docs cover everything you need to deploy, use, trust and tune the tool. They follow the [Diátaxis](https://diataxis.fr) framework, which groups docs by what you are trying to do: guides, explanation and reference, plus a testing area that uses the same split.

Start with the [project README](../README.md): what the tool does, and a quick start to deploy or run it locally.

---

## Guides (how-to)
- [guides/user-guide.md](./guides/user-guide.md) — the assessment journey: context, priorities, questions (with a live progress map), review & adjust, results and the Findings Summary, comparing migration costs, chat, saving/resuming scenarios, reports and the PDF audit report
- [guides/model-configuration.md](./guides/model-configuration.md) — administrators: viewing and tuning the scoring model (scoring parameters, drivers, synergies, factors, requirements and questions), and keeping it in your repository
- [guides/managing-users.md](./guides/managing-users.md) — administrators: adding users, the user and model administrator roles, and removing access
- [guides/customising-knowledge-files.md](./guides/customising-knowledge-files.md) — adding your organisation's lessons learnt and directed questions, required facts, and changing tier criteria
- [guides/deployment.md](./guides/deployment.md) — deploy, clean up, and migrate the app in an AWS account you control, or run it locally
- [guides/managing-dependencies.md](./guides/managing-dependencies.md) — where the Python and frontend packages are listed, how to add, upgrade or fix one, and what the automatic dependency checks do
- [guides/using-the-api.md](./guides/using-the-api.md) — complete an assessment from a program: each API call's request and response, and what your client owns

## Explanation (how and why it works)
- [explanation/workload-details.md](./explanation/workload-details.md) — the first screen: what you enter and how readiness and gravity use it
- [explanation/readiness.md](./explanation/readiness.md) — multicloud readiness, in the order you meet it in the app
- [explanation/gravity.md](./explanation/gravity.md) — provider gravity and migration complexity, in the order you meet it in the app
- [explanation/findings-summary.md](./explanation/findings-summary.md) — the Findings Summary: highest gravity provider, how firm its lead is, gravity spread, readiness and migration complexity
- [explanation/knowledge-files.md](./explanation/knowledge-files.md) — what knowledge is (external and organisational), the question and factor files, and which AI task reads which part
- [explanation/ai/how-the-ai-is-used.md](./explanation/ai/how-the-ai-is-used.md) — every AI task, when it runs and what happens when it fails
- [explanation/ai/validating-answers.md](./explanation/ai/validating-answers.md) — how the AI checks each answer and sets its tier
- [explanation/ai/sizing-factors.md](./explanation/ai/sizing-factors.md) — how the AI scores factors from validated answers
- [explanation/ai/finding-requirements.md](./explanation/ai/finding-requirements.md) — how the AI finds requirements and their difficulty
- [explanation/ai/scoring-gravity.md](./explanation/ai/scoring-gravity.md) — how the AI scores gravity per provider
- [explanation/ai/results-chat.md](./explanation/ai/results-chat.md) — the chat assistant on the Results page

## Reference (facts to look up)
- [reference/calculation-methods.md](./reference/calculation-methods.md) — every method the tool uses to produce a number, with its published source
- [reference/architecture.md](./reference/architecture.md) — components, data flow, security architecture, and how running locally differs from a deployment
- [reference/code-reference.md](./reference/code-reference.md) — developers: every application code file, its language, what it does, what uses it and what to know before changing it
- [reference/configuration-files.md](./reference/configuration-files.md) — how the app gets its configuration, every configuration file and its rules, and how to set your own defaults before deploying
- [reference/audit-report.md](./reference/audit-report.md) — the PDF audit report: what it holds, and how to verify it against its embedded data
- [reference/supported-platforms.md](./reference/supported-platforms.md) — the Python, Node.js and operating-system versions the app supports, and which of them a pull request tests
- [reference/report-file.md](./reference/report-file.md) — the report file: every field of the JSON file Download Full Report saves, for reading it as a data source

## Testing (shipped proofs)
- [testing/how-the-tool-is-tested.md](./testing/how-the-tool-is-tested.md) — what each test suite proves, how the AI evals judge the AI, and what is not tested
- [testing/running-the-tests.md](./testing/running-the-tests.md) — installing the dependencies and running every suite, including the live AI evals
- [testing/ai-eval-settings.md](./testing/ai-eval-settings.md) — every live AI eval setting, run ids, what a run folder holds, progress logs and exit codes
- [testing/reading-the-results.md](./testing/reading-the-results.md) — the terminal output, the test report, coverage and the AI eval reports
- [testing/writing-a-scenario-and-oracle.md](./testing/writing-a-scenario-and-oracle.md) — build a scenario in the app, write its oracle, run it through the AI and read the result
