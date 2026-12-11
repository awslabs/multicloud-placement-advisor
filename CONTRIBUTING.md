# Contributing Guidelines

Thank you for your interest in contributing to the Multicloud Placement Advisor. Whether it's a bug report, a fix, a
new scenario, knowledge content, or a documentation improvement, we value feedback and contributions from the
community.

Please read through this document before you open an issue or a pull request. It sets out the flow to follow and
links to the guides that explain each step. It doesn't repeat them.

- [The contribution flow](#the-contribution-flow)
- [Reporting bugs and feature requests](#reporting-bugs-and-feature-requests)
- [When to open an issue first](#when-to-open-an-issue-first)
- [Making your change](#making-your-change)
- [Testing requirements](#testing-requirements)
- [Submitting a pull request](#submitting-a-pull-request)
- [Code of Conduct](#code-of-conduct) · [Security issue notifications](#security-issue-notifications) · [Licensing](#licensing)

---

## The contribution flow

1. **Find or open an issue.** Check the existing issues and pull requests first. Most changes start with an issue;
   see [When to open an issue first](#when-to-open-an-issue-first).
2. **Fork and branch.** Fork `awslabs/multicloud-placement-advisor` to your own account, clone your fork, and
   create a branch for your change from the latest `main`
   ([Fork a repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)
   covers forking, cloning and adding this repository as the `upstream` remote). You work on your fork; you do not
   need write access to this repository.
3. **Set up and run the app.** Install the dependencies
   ([Running the Tests: Before You Start](./docs/testing/running-the-tests.md#before-you-start)) and run the app on
   your machine ([Deployment Guide: Run locally](./docs/guides/deployment.md#run-locally)).
4. **Make your change**, following [Making your change](#making-your-change).
5. **Test it**, as [Testing requirements](#testing-requirements) asks for the kind of change you made.
6. **Open a pull request** against `main` and respond to review. See
   [Submitting a pull request](#submitting-a-pull-request).

---

## Reporting bugs and feature requests

Use GitHub issues, through the issue forms: **Bug report**, **Feature request**, **RFC** for a significant change,
and **Documentation problem**. Check existing issues first so there are no duplicates.

A good bug report includes:

- what you did, step by step, and what you expected;
- what happened instead, with the message or error the app showed;
- the version or commit, and whether it happened on a deployed stack or a local run (and the region);
- the area of the app: assessment questions and answer checks, Review & Adjust, Results, Configure Model, the audit
  report, chat, or deployment and cleanup.

Never paste credentials, customer data or sensitive workload details into an issue. If a saved scenario reproduces
the problem, remove anything sensitive from it before you attach it. To report a security issue, see
[Security issue notifications](#security-issue-notifications), not an issue.

---

## When to open an issue first

| Your change | Open an issue first? |
|---|---|
| A typo, a broken link, or a small doc correction | No; open the pull request directly |
| A bug fix | Yes, a bug report, so the bug and the expected behaviour are agreed. The pull request can follow straight away |
| A change to the scoring model: a question, factor, requirement, driver weight, scoring parameter or knowledge file that changes how answers are tiered | Yes, and agree the change before you build it. It changes the results every user sees, and the AI evals that prove it take time and cost money |
| A change to how the AI is asked or checked (prompts, rules, checks) | Yes, as above |
| A new feature or a change to the UI | Yes, a feature request. Use an RFC for a large or cross-cutting change: a new AI step, a change to a calculation method, or a new deployment shape |
| A new test scenario | Yes, briefly, so the workload story and its expected outcome are agreed before you write the oracle |

**AI-generated contributions** are welcome and follow the same process: start with an issue, agree the scope, and
meet the same bar. You are responsible for every line you submit, so review it yourself first.

---

## Making your change

Follow the guide for the part you are changing:

| You are changing | Follow |
|---|---|
| A configuration file in `data/` (questions, factors, requirements, drivers, scoring parameters, synergies, explanations, providers) | [Configuration Files](./docs/reference/configuration-files.md): "How to change it" for that file, and [Rules the tests check](./docs/reference/configuration-files.md#rules-the-tests-check) |
| A knowledge file in `data/knowledge/` | [Customising the Knowledge Files](./docs/guides/customising-knowledge-files.md) |
| A test scenario and its oracle | [Writing a Scenario and Its Oracle](./docs/testing/writing-a-scenario-and-oracle.md) |
| Application code | [Code Reference](./docs/reference/code-reference.md): what each file does and what to know before changing it. [Architecture](./docs/reference/architecture.md) for how the parts fit, including the [environment variables](./docs/reference/architecture.md#environment-variables) |
| The web interface | The existing Cloudscape components and page layouts. A new screen looks and behaves like the ones beside it |
| The stack, deployment or cleanup | [Deployment Guide](./docs/guides/deployment.md) and the template in `app/infrastructure/` |

Whatever you change:

- **Keep it focused.** One issue, one pull request. Don't mix a scoring change with an unrelated UI change.
- **Match the code around you.** Follow the style and structure of the file you are in, and keep comments and
  docstrings accurate for the code they sit on. Python is linted and formatted with Ruff through pre-commit; install
  the hooks once ([Lint and format](./docs/testing/running-the-tests.md#lint-and-format)) and every commit is
  checked.
- **Update the docs in the same pull request.** A change to behaviour, numbers, files, commands or the UI comes with
  its doc change. The docs describe the app as it is, in the present tense. When you rename anything, search
  `docs/` and `README.md` for the old name. The [docs index](./docs/README.md) shows where each topic lives.
- **Leave line endings to Git.** Text files use LF on every system, and `.gitattributes` makes Git store and check them out that way, including on Windows. Set your editor to save LF.
- **Dependencies** are listed in `app/backend/requirements.in` (Python) or `app/frontend/package.json`, locked
  (`python3 scripts/lock_requirements.py`, `npm install`), pinned exactly, pass the dependency audits, and are added to
  [licences.md](./licences.md). [Managing Dependencies](./docs/guides/managing-dependencies.md) shows how.
- **Keep the principles the model is built on:**
  - the configuration in `data/` is the source of truth for the scoring model;
  - the AI chooses only within limits the configuration sets, and every number it gives can be traced;
  - when an AI step fails, the app reports the failure and offers a retry, never a made-up number.

  [How the AI Is Used](./docs/explanation/ai/how-the-ai-is-used.md) explains these.

---

## Testing requirements

Run the tests that match your change, and put the results in your pull request: the
[pull request template](./.github/pull_request_template.md) has a section for each kind of change below. This
section says *which* tests to run; the linked guides say *how*.

### Every change: the test suites

Run the Python suite, the lint and format checks, the frontend tests and the frontend build
([Running the Tests: How to run](./docs/testing/running-the-tests.md#how-to-run)). Before you ask for review, also
run the dependency audits ([Before you release](./docs/testing/running-the-tests.md#before-you-release)). None of
these calls AWS or costs anything. Your pull request also runs these suites on Linux and Windows, and the dependency
checks, as the **Tests** workflow ([What runs on a pull request](./docs/testing/running-the-tests.md#what-runs-on-a-pull-request)). A change that adds behaviour adds tests for it;
[How the Tool Is Tested](./docs/testing/how-the-tool-is-tested.md) shows which suite covers what.

### Changes to the AI or the scoring model: the live AI evals

The live evals run the real AI in your own AWS account, so they cost money and take time. Run the eval your change
affects:

| You changed | Run | On |
|---|---|---|
| Docs, tests, or code that doesn't change what the AI receives or what the results are | None | |
| How answers are checked: the answer-check prompts and rules, a question in `questions.json`, or a question knowledge file | [Questioning eval](./docs/testing/running-the-tests.md#run-the-questioning-eval) | The questions affected. Every question when the shared prompts or rules change |
| How an analysis is scored: the analysis AI steps and their prompts, a factor knowledge file, `requirements.json`, a factor link in `questions.json`, tier bands, `drivers.json`, `model_config.json`, or a scoring calculation | [Analysis eval](./docs/testing/running-the-tests.md#run-the-analysis-eval) | The scenarios whose answers the change touches. Every scenario when a shared AI step, prompt or calculation changes |
| A test scenario or its oracle | [Analysis eval](./docs/testing/writing-a-scenario-and-oracle.md#step-7-run-your-scenario-through-the-ai) | That scenario |
| The AI model, or how AI calls are made and retried | Both evals | Everything |
| The eval harness in `tests/ai/` | Both evals | One scenario and one question, run once, to show the harness still runs end to end |

In the pull request, give each run's id and its results, and explain any result that is worse than before.
[Reading the Results](./docs/testing/reading-the-results.md#reading-the-ai-eval-reports) explains the reports.

### Changes to what gets deployed: a deployment

If your change alters anything that is deployed (the list is in
[What is packaged and where configuration is stored](./docs/guides/deployment.md#what-is-packaged-and-where-configuration-is-stored)),
deploy it to your own AWS account before you ask for review:

1. [Deploy](./docs/guides/deployment.md#deploy) a stack from your branch. For a change to the template or the
   packaging, also [update an existing deployment](./docs/guides/deployment.md#update-an-existing-deployment) to
   show that an in-place update works.
2. [Open the app](./docs/guides/deployment.md#open-the-app), sign in, and use the part you changed. Take an
   assessment through to Results and download the audit report, so you know the rest still works.
3. [Clean up](./docs/guides/deployment.md#cleanup) the stack.
4. In the pull request, say which region you used, what you checked, and that cleanup finished.

---

## Submitting a pull request

1. Keep your branch up to date with this repository's `main`: bring your fork's `main` up to date
   ([Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)),
   then rebase your branch on it ([About Git rebase](https://docs.github.com/en/get-started/using-git/about-git-rebase)).
   Don't merge `main` into your branch. A pull request can merge only when its branch is up to date with `main`.
2. Write commit messages that follow [Conventional Commits](https://www.conventionalcommits.org/) (for example
   `fix:`, `feat:`, `docs:`, `test:`), and make each commit one coherent change.
3. Push your branch to your fork and open a pull request from it into `main` of
   `awslabs/multicloud-placement-advisor`
   ([Creating a pull request from a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork)).
   Leave **Allow edits by maintainers** ticked, so a maintainer can push a small fix to your branch
   ([Allowing changes to a pull request branch created from a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/allowing-changes-to-a-pull-request-branch-created-from-a-fork)).
   GitHub fills the description with the
   [pull request template](./.github/pull_request_template.md). Fill it in:
   - **Summary:** what the pull request does, and the issue it fixes (`Fixes #123`).
   - **Type of change:** tick every kind of change it makes. These are the rows of
     [Testing requirements](#testing-requirements).
   - **Every pull request:** what changed, what a user sees before and after, the docs you changed, and the test
     suite results.
   - **One section for each type you ticked,** with the evidence that type needs: eval run ids and results, the
     effect on results, or the deployment you checked. Delete the sections for the types you did not tick.
   - **Checklist:** tick each item that is true.

   The **Pull request description** check fails until the summary, a type of change, every part of "Every pull
   request" and every field of each type you ticked are filled in. It runs again each time you edit the
   description; its message lists what is missing. On your first pull request, GitHub may hold the check until a
   maintainer approves it to run
   ([Approving workflow runs from forks](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks)).
4. Respond to review with new commits on the same branch
   ([Incorporating feedback in your pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/incorporating-feedback-in-your-pull-request)).
5. A maintainer merges the pull request once:
   - the **Pull request description** check passes;
   - two maintainers have approved it. A new push dismisses earlier approvals, so the latest push needs approval
     too;
   - its branch is up to date with `main`.

We review every pull request and want to help it land. A pull request that is out of scope or doesn't follow these
guidelines may be closed; you are always welcome to open an issue and try again.

---

## Code of Conduct

This project has adopted the [Amazon Open Source Code of Conduct](https://aws.github.io/code-of-conduct). For more
information see the [Code of Conduct FAQ](https://aws.github.io/code-of-conduct-faq) or contact
<opensource-codeofconduct@amazon.com> with any additional questions or comments. See also
[CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md).

## Security issue notifications

If you discover a potential security issue in this project, we ask that you notify AWS/Amazon Security via our
[vulnerability reporting page](http://aws.amazon.com/security/vulnerability-reporting/). Please do **not** create
a public GitHub issue. See also [SECURITY.md](./SECURITY.md).

## Licensing

See the [LICENSE](./LICENSE) file for our project's licensing. We will ask you to confirm the licensing of your
contribution. The open-source components the project uses, and their licences, are listed in
[licences.md](./licences.md).
