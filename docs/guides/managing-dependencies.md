# Managing Dependencies

This guide explains where the app's packages are listed, how to add, upgrade, remove or fix one, and what the automatic checks do. It assumes you have never used a lock file.

---

## Words used in this guide

- **Direct dependency** — a package the app uses itself, such as FastAPI. You list it.
- **Transitive dependency** — a package that a direct dependency needs. You do not list it, but it is installed.
- **Lock file** — a file that lists every package an install uses, each with its exact version, so every install gets the same ones.
- **Re-lock** — regenerate the Python lock file after you change a direct dependency.
- **Audit** — a check of the locked packages against published lists of known vulnerabilities.

---

## In short

1. The Python packages the Lambda uses are listed by name in `app/backend/requirements.in`. `python3 scripts/lock_requirements.py` turns that list into `app/backend/requirements.txt`, which pins every package a deploy installs. On Windows, use `py` in place of `python3`.
2. To add, remove or change a Python package, edit `requirements.in`, re-lock, and commit both files.
3. The frontend's packages are in `app/frontend/package.json` with exact versions, and `package-lock.json` is its lock file.
4. Every pull request runs the dependency checks: the lock is current, and the audits find no known vulnerability.
5. Keep [licences.md](../../licences.md) in step with the packages you add or remove.

---

## Where the dependencies are

| File | What it holds | You edit it |
|---|---|---|
| `app/backend/requirements.in` | The Python packages the Lambda uses directly, by name | Yes |
| `app/backend/requirements.txt` | The lock file: every package a deploy installs with its exact version. The script generates it | No: run the script |
| `app/backend/requirements-dev.txt` | The test and local-development packages, each pinned with `==`. It includes `requirements.txt` | Yes |
| `app/frontend/package.json` | The frontend's packages, at exact versions (no `^`) | Yes |
| `app/frontend/package-lock.json` | The frontend's lock file. `npm install` writes it | No: npm writes it |
| `licences.md` | Each package's licence | Yes, when a package is added or removed |

---

## What the Python lock covers

The lock lists what a deploy installs, not what your own computer would install. The deploy script installs Linux wheels for Python 3.13, whatever system you deploy from, and the lock script resolves with the same settings: `manylinux2014_x86_64` wheels first, and `manylinux_2_28_x86_64` for a package that publishes no `manylinux2014` wheel. So you get the same list on Windows, macOS and Linux.

The script needs network access to the package index. It uses only the Python standard library and pip.

---

## Add, change or remove a Python package

1. Edit `app/backend/requirements.in`. Write the package name; the lock holds the version.
2. Re-lock:

   ```bash
   python3 scripts/lock_requirements.py
   ```

   The script keeps every version the lock already pins and adds what the new package needs.
3. Check the result:

   ```bash
   python3 scripts/lock_requirements.py --check
   ```

   It prints `requirements.txt matches requirements.in` and changes nothing. When the two disagree it lists each package that is added, removed or at another version, and exits with an error.
4. Commit `requirements.in` and `requirements.txt` together, run the tests, and update [licences.md](../../licences.md).

To move one package to its newest version, name it. To move everything, use `--upgrade`:

```bash
python3 scripts/lock_requirements.py --upgrade-package pillow
python3 scripts/lock_requirements.py --upgrade
```

If pip cannot resolve the requirements, the script shows the end of pip's message. A pinned version that conflicts with a new package is the usual cause: name the packages it mentions with `--upgrade-package`.

---

## Fix a package with a known vulnerability

1. Run the audit ([Running the Tests: Before you release](../testing/running-the-tests.md#before-you-release)). It names each vulnerable package and the version that fixes it.
2. Move the package to a fixed version: `python3 scripts/lock_requirements.py --upgrade-package <name>`.
3. Run the audit again, and the tests.

The script resolves for the Lambda's platform. When a fixed version has no wheel for it, pip reports that no matching distribution is found. Look at the wheels the package publishes before you decide how to proceed.

---

## Frontend packages

Install a package with its exact version, so that `package.json` has no `^`, and let npm update the lock file:

```bash
cd app/frontend
npm install --save-exact <name>@<version>
```

Use `npm ci` to install exactly what the lock file lists.

---

## Test-only Python packages

Add a package that only the tests or the local run use to `app/backend/requirements-dev.txt` with `==` and an exact version. The file includes `requirements.txt`, so installing it gives the tests everything the Lambda uses, at the locked versions.

---

## What the automatic checks do

On every pull request, and every Monday, the **Dependency checks** job runs on Linux:

- **The lock is current.** `python3 scripts/lock_requirements.py --check` finds `requirements.txt` equal to what `requirements.in` resolves to.
- **The locked Python packages have no known vulnerability.** `pip-audit` reads the lock file.
- **The frontend's production packages have none at moderate level or above.** `npm audit --omit=dev --audit-level=moderate` reads the lock file.

The same pull request runs the Python and frontend test suites on Linux and Windows; [Supported Platforms and Versions](../reference/supported-platforms.md) lists what runs where. The Monday run lets a newly published advisory show up without a code change.

---

## Update pull requests

Dependabot opens one pull request each week for each of Python, the frontend and the GitHub Actions the workflows use. Each groups the minor and patch updates, and a major update gets its own pull request. A Python update changes `requirements.txt`, so the **Dependency checks** job shows whether the new versions still resolve for the Lambda. Dependabot may write a package with its extras, such as `fonttools[woff]==4.69.1`; the checks read that as `fonttools`, because every package an extra adds is already in the lock. When it fails, run `python3 scripts/lock_requirements.py --upgrade-package <name>` for the packages it names and push the result.

---

## Related documentation

- [Running the Tests](../testing/running-the-tests.md) — install the dependencies and run the audits
- [Supported Platforms and Versions](../reference/supported-platforms.md) — what is tested, and on what
- [Deployment Guide](./deployment.md) — how the Lambda package is built
- [licences.md](../../licences.md) — each package's licence
- [Contributing](../../CONTRIBUTING.md) — the rules for a change
