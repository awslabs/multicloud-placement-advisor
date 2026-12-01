# The PDF Audit Report

**Generate PDF Report** on the Results page gives you a PDF of your analysis to keep for audit: the findings, the numbers behind them, every answer, and how the scoring was configured on the day. The PDF also carries the full report data inside it, so anyone can check later that the PDF and the data match.

This page tells you how to make the PDF, what is in it, and how to verify it.

---

## Words used in this guide

- **Audit report** — the PDF record of one analysis, made with **Generate PDF Report**.
- **Full report** — the report data **Download Full Report** saves as `report-<name>-<date>.json`; the PDF carries a copy of it as an attachment named `report.json`. [The Report File](./report-file.md) describes its fields.
- **Attachment** — a file stored inside the PDF, which a PDF reader can save separately.
- **Fingerprint** — a SHA-256 hash: a 64-character code calculated from a file. Any change to the file gives a different code, so matching codes show the file is unchanged.
- **Appendix** — the sections after the main findings: the answers given (A), the methods and configuration (B), and the embedded data (C).

---

## In short

- Click **Generate PDF Report** on the Results page to save a PDF of your analysis.
- It holds the findings, the readiness considerations, provider gravity, every answer, and the scoring configuration on the day.
- It carries the full report data inside it, with a fingerprint, so anyone can check later that the PDF and the data match.

---

## Making the PDF

### What Happens

You click **Generate PDF Report** on the Results page. The button shows **Generating…** while the PDF is made, which takes a few seconds, and then your browser saves the file. There is no preview and nothing is stored: the PDF is made from the results on your screen and sent straight to you.

The file is called `audit-report-<name>-<date>.pdf`, where `<name>` is your workload name.

### What You'll See

- **Generating…** on the button while the PDF is made.
- Your browser's usual download.
- If the PDF can't be made, a red message at the top of the page, **The PDF report could not be generated**, with the reason. Close it with the ✕ and try again.

### Can I make one from an uploaded report?

Yes. Open the report with **Upload Analysis Report** on the home page, then click **Generate PDF Report** on its Results page.

---

## What Is in the PDF

Every section starts on a new page, so you can print only the pages you need. The contents table on the cover lists each section's pages, and tells you which pages to print to leave out the appendices.

### Cover

| Item | What it tells you |
|------|-------------------|
| Analysis run at | When the analysis ran (UTC) |
| Bedrock model | The AI model that produced the AI values |
| App version | The version of the tool that ran the analysis |
| Answers assessed | How many questions, and how many you answered Yes |
| Analysis status | That Review & Adjust was completed before the report was made |
| Report generated | When you made the PDF |
| Model configuration | Where the scoring configuration came from, and its fingerprint |
| Report fingerprint | The fingerprint of the data inside the PDF (see [Verifying the PDF](#verifying-the-pdf)) |

If a report carries no record of when or with which model it ran, the cover says **Not recorded in the result**.

### 1. Executive summary

- **What was assessed**: the workload name and description you entered, your current provider, the providers compared, the operating model, and your driver priorities.
- **Findings**: the four findings from the Findings Summary (Highest Gravity Provider, Gravity Lead, Multicloud Readiness, Migration Complexity), each with the numbers it rests on.
- **Answers the provider finding depends on**: the answers which, if left out one at a time, change which provider has the most gravity.
- Whether any values were changed in Review & Adjust.

### 2. Readiness considerations

Every point your readiness score is short of 100 is a **readiness consideration**: something about the workload, its requirements or its organisation to address to improve readiness, or to plan for before a migration. This section shows:

- each driver's points lost, split between its factors and the difficulty of its requirements, with the main cause of each;
- the driver scores, with a worked example of the calculation;
- the factor scores;
- the requirements that apply, with their difficulty and the answers behind them;
- your answers to the workload constraint questions.

### 3. Provider gravity

- Each provider's gravity total, its share of all gravity, and how often it came first when the AI scores were varied within their tiers.
- How solid the result is, and what happens to the totals when each answer is left out.
- A subsection per provider: every answer that creates gravity for it, the AI score, the gravity per driver, and the AI's reason for the score in full, then the provider's benefits and risks.
- The cost of leaving your current provider, and how the migration complexity score is worked out.

### Appendix A. Answers given

Every Yes answer in full, with the text you gave for each provider and the tier the answer check assigned; then every No answer.

### Appendix B. Methods, configuration and record

- **Methods**: the named method behind each number.
- **Scoring configuration on the day**: every setting that affects the scores, taken from the configuration the analysis used: parameters (gravity scale, tier bands, firm-lead threshold, priority exponent, difficulty settings, readiness and migration complexity bands), the factor weight on each driver, factor tier bands, requirement difficulties and tier bands, synergies, and a fingerprint of each configuration file. Changing any of these changes the scores of a new analysis. All but the gravity scale and the gravity tier bands are changed on the **Configure Model** page; those two are set in the model configuration file in your repository.
- **Model configuration provenance**, the **AI stages** of the analysis, and the **Review & Adjust changes**.

### Appendix C. Embedded data and verification

The report fingerprint in full, and how to check it.

---

## Verifying the PDF

### What is the fingerprint?

The PDF contains an attached file, `report.json`: the full report, the same content **Download Full Report** saves. The **report fingerprint** is the SHA-256 hash of that file. Its first 16 characters are printed on the cover and at the foot of every page; Appendix C prints it in full.

### How do I check it?

1. Save the attachment `report.json` from the PDF. Most PDF readers list attachments in a side panel (in Adobe Acrobat Reader, the paperclip icon). On the command line, `pdfdetach -saveall audit-report.pdf` (from Poppler) saves it.
2. Work out its SHA-256:
   - macOS or Linux: `shasum -a 256 report.json`
   - Windows (PowerShell): `Get-FileHash report.json`
3. Compare the result with the fingerprint in Appendix C. If they match, the attached data is the data the PDF was made from.

### Why does this matter?

The PDF is a readable record; the attachment is the exact data behind it. Matching fingerprints show that neither has been changed since the PDF was made.

### Opening the analysis again

Upload the saved `report.json` with **Upload Analysis Report** on the home page. The results open exactly as they were.

---

## The File Format

The PDF is **PDF/A-3b**, the archival form of PDF: it embeds its fonts and needs nothing outside the file to display, so it opens the same way in years to come. PDF/A-3 allows attached files, which is how the report data travels with it.

---

## If the PDF Can't Be Made

| Message | What it means |
|---------|---------------|
| **The PDF renderer is not available** | The PDF software isn't installed where the tool is running. When you run the tool on your own computer, start it with `scripts/run_local.py`, which checks for it; see [Run locally](../guides/deployment.md#run-locally) |
| **Authentication required** | Your sign-in has expired. Sign in again and retry |
| **The PDF is too large to download** | The report is too big to return in one download. Download Full Report still saves all of it |
| **Request validation failed** | The results on the page can't be made into a PDF, for example results from an edited or damaged report file. Run the analysis again, or upload the original report |

---

## Related Documentation

- [User Guide: Saving Your Work](../guides/user-guide.md#saving-your-work) — the scenario and report files
- [Findings Summary](../explanation/findings-summary.md) — the four findings and how each is calculated
- [Calculation Methods](./calculation-methods.md) — every method behind the numbers
