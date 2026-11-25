<!--
Fill in "Every pull request", then tick the types of change below and fill in the section for each one you
ticked. Delete the sections you did not tick. The "Pull request description" check lists anything still
empty, and runs again when you edit this description. The contributing guidelines explain each requirement:
https://github.com/awslabs/multicloud-placement-advisor/blob/main/CONTRIBUTING.md
-->

## Summary

<!-- What this pull request does, and the issue it fixes (Fixes #123). A typo, a broken link or a small doc
correction needs no issue. -->

## Type of change

- [ ] Docs, tests, or code that does not change what the AI receives or what the results are
- [ ] How answers are checked: the answer-check prompts and rules, a question in `questions.json`, or a question knowledge file
- [ ] How an analysis is scored: the analysis AI steps and their prompts, a factor knowledge file, `requirements.json`, a factor link in `questions.json`, tier bands, `drivers.json`, `model_config.json`, or a scoring calculation
- [ ] A test scenario or its oracle
- [ ] The AI model, or how AI calls are made and retried
- [ ] The eval harness in `tests/ai/`
- [ ] Something that is deployed: the stack, the packaging, or the code and configuration it deploys
- [ ] The web interface

---

## Every pull request

**Changes**

<!-- What changed, file by file or area by area. -->

**User experience**

<!-- What a user sees before and after this change, or "No user-visible change". -->

**Docs changed**

<!-- The docs this pull request updates, or "None needed" and why. -->

**Test suites**

<!-- Pass counts for each: the Python suite, the lint and format checks (pre-commit), the frontend tests, the
frontend build, and the two dependency audits. -->

---

## How answers are checked

<!-- Run the questioning eval on the questions your change affects, or on every question when the shared prompts or
rules change. -->

- **Run id(s):**
- **Questions covered:**
- **Results:** <!-- the per-task bands, and how they compare with a run before your change -->
- **Anything worse than before, and why:**

## How an analysis is scored

<!-- Run the analysis eval on the scenarios whose answers your change touches, or on every scenario when a shared
AI step, prompt or calculation changes. -->

- **Run id(s):**
- **Scenarios covered:**
- **Effect on results:** <!-- which scores, gravity, requirements or findings change, for which scenarios, and why -->
- **Results:** <!-- live runs, oracle match and judge bands, and how they compare with a run before your change -->
- **Anything worse than before, and why:**

## A test scenario or its oracle

- **Issue where the workload story and expected outcome were agreed:**
- **Run id:** <!-- the analysis eval on this scenario -->
- **Result against the oracle:** <!-- live runs, and which oracle fields matched -->

## The AI model, or how AI calls are made

<!-- Run both evals on every scenario and every question. -->

- **Questioning eval run id and results:**
- **Analysis eval run id and results:**
- **Anything worse than before, and why:**

## The eval harness

<!-- Run one scenario and one question, once each, to show the harness still runs end to end. -->

- **Analysis eval run id:**
- **Questioning eval run id:**

## Something that is deployed

<!-- Deploy your branch to your own AWS account before you ask for review. -->

- **Region:**
- **What you checked:** <!-- the part you changed, an assessment through to Results, and the audit report download -->
- **In-place update:** <!-- for a change to the template or the packaging: did updating an existing stack work? -->
- **Cleanup finished:** <!-- yes / no -->

## The web interface

- **Screenshots, before and after:**
- **Components used:** <!-- the existing Cloudscape components and page layouts it follows -->

---

## Checklist

- [ ] I have read the [contributing guidelines](https://github.com/awslabs/multicloud-placement-advisor/blob/main/CONTRIBUTING.md)
- [ ] This pull request covers one issue and holds no unrelated changes
- [ ] My branch is rebased on the latest `main`, and its commit messages follow [Conventional Commits](https://www.conventionalcommits.org/)
- [ ] I have reviewed every line of this change myself, including any AI-generated code
- [ ] New behaviour has new tests
- [ ] New dependencies are pinned, pass the dependency audits, and are listed in `licences.md`
- [ ] There are no credentials, customer data or sensitive workload details in the change or this description

## Acknowledgment

By submitting this pull request, I confirm that you can use, modify, copy, and redistribute this contribution, under
the terms of the [project license](https://github.com/awslabs/multicloud-placement-advisor/blob/main/LICENSE).
