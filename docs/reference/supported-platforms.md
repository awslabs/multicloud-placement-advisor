# Supported Platforms and Versions

What the app runs on, and which of those combinations a pull request tests automatically.

---

## Words used on this page

- **Tested** — a pull request runs the default test suites on that system. The live AI evals are not part of it: they call Bedrock and cost money.
- **Runner** — the machine GitHub provides to run a job: `ubuntu-latest` (Linux) or `windows-latest` (Windows).

---

## In short

| Part | Supported | Tested on every pull request |
|---|---|---|
| Python | 3.13 or newer to run the tests and the scripts | 3.13, on Linux and Windows |
| Node.js | 22.12 or newer | 22, on Linux and Windows |
| Linux | Yes | Yes |
| Windows | Yes. The scripts need no Bash or WSL | Yes. The PDF render tests skip (see below) |
| macOS | Yes | No |
| The deployed Lambda | Python 3.13 on x86_64 Linux (Amazon Linux 2023) | No: you test it by deploying |

---

## What a pull request runs

The **Tests** workflow has three jobs:

- **Python tests**, on Linux and on Windows: `python -m pytest`, the default suite. It needs no AWS credentials. It sets a region (`us-east-1`), because five backend tests fail without one.
- **Frontend tests**, on Linux and on Windows: `npm ci`, `npx tsc --noEmit -p tsconfig.json`, `npx vitest run`, then `npm run build`, the build a deploy runs.
- **Dependency checks**, on Linux only: the lock file and the two audits. See [Managing Dependencies](../guides/managing-dependencies.md#what-the-automatic-checks-do).

The jobs run separately, and a failure on one system does not stop the other.

---

## The audit PDF

The audit PDF needs WeasyPrint's native libraries (Pango and its dependencies). The Lambda gets them from a layer. On Linux, the Python job installs them, so the PDF render tests run. On Windows they are not installed, so those tests skip, and the PDF is not tested there. To run the app locally with the PDF, install the libraries as the [Deployment Guide](../guides/deployment.md#run-locally) describes.

---

## What is not tested

- **macOS.** The scripts use only the Python standard library and pip and run the same way, but nothing runs them on a Mac automatically.
- **Python newer than 3.13.** The Lambda runs 3.13, so that is the version the suites run on.
- **A running app.** No job starts the API or the web interface; see [How the Tool Is Tested](../testing/how-the-tool-is-tested.md#what-is-not-tested).

---

## Related documentation

- [Managing Dependencies](../guides/managing-dependencies.md) — the lock files and the dependency checks
- [Running the Tests](../testing/running-the-tests.md) — run the same suites yourself
- [Deployment Guide](../guides/deployment.md) — the Lambda runtime and the local run
