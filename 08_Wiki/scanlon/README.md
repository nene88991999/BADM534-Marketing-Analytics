# Scanlonian Scrutiny

An interactive Marketing Analytics reading tool. Students supply an article, examine exact excerpts, compare affected people's objections to alternative principles, and defend what ought to follow. The app is optional, ungraded practice.

- [Open the App](https://nene88991999.github.io/BADM534-Marketing-Analytics/scanlon/)
- [Complete Reading Guide](GUIDE.md)
- [Verification Record](VERIFICATION.md)
- [Agent Instructions](AGENTS.md)

## Use the App

1. Paste English article text or choose a PDF, `.txt`, or `.md` file. Record its title, source, and any excerpt restriction. Check extracted text against the original.
2. Choose **Examine the Article**. Local reading cues identify up to three exact passages per category and supply questions, possible premises, alternatives, and competing reasons.
3. Complete the Evidence, People, Principles, Objections, and Judgment stages. Every conclusion remains editable.
4. Export a Markdown assessment, print it, or save a JSON session. A saved session includes the article and responses and can be restored through **Resume a Saved Session** or pasted as JSON through **Or Paste a Saved Session**.
5. Optionally copy the structured prompt into an LLM of your choice. Paste its JSON response back into the app. Exact quotation and paragraph checks run before import. Review the suggestions before adopting them as your working assessment.

An article URL can be recorded as a source, but the app does not fetch web pages. Paste the accessible text or import a file. PDF text extraction preserves page markers; it can reorder columns, lose tables, or omit unsupported text. Scanned or protected files may need an accessible text copy. The limits are 20 MB, 100 PDF pages, 240,000 text characters, and 2,000 paragraphs. Long sources require an explicitly bounded excerpt.

## What the Local Reading Pass Does

`core.mjs` contains transparent English keyword rules for seven categories: weak evidence and reassurance; prices and access; choice and the ability to stop; data and contestability; identification and action thresholds; outcome proxies; and the distribution of burdens. It finds exact sentences in supplied paragraphs and attaches questions from the course framework. Negation, irony, contextual meaning, technical validity, and moral permissibility require human interpretation. A cue can identify a passage defending a sound practice. It supplies no finding of wrongdoing. An empty cue set supplies no evidence of acceptability.

The app runs no local language model and makes no automatic philosophical verdict. Its LLM prompt is an optional manual handoff. Imported quotations must match their named paragraphs exactly; a matching quotation can still be taken out of context. The article identifier helps catch a response from a different text; it is not a cryptographic authenticity check.

The three built-in cases are original synthetic teaching examples. Their numbers and settings are hypothetical. They are not quotations from any of the course's empirical studies.

## Privacy and Exports

Article parsing, cue selection, and report generation run in the browser. There is no app account, telemetry, remote model call, cookie, automatic browser storage, or submission endpoint. All runtime assets, including PDF.js, are served from the same site. GitHub's infrastructure can record ordinary asset requests. Closing or reloading the page clears the working state; the browser may ask whether to leave.

**Save Session** downloads the full text and responses to the student's device. **Export Assessment** includes the working argument, selected quotations, reading cues, and source references, without reproducing the complete article. The LLM prompt contains the full supplied text. Students choose whether and where to share it; their selected service's terms apply. The app establishes no permission to upload restricted materials or to use AI in a graded assessment.

Input, imported responses, and article excerpts are rendered as text. They are never executed or inserted as HTML. A restrictive Content Security Policy blocks external scripts and remote service requests. PDF.js evaluation is disabled. Session and LLM import validate sizes, types, allowed actions, article identifiers, and source quotations. The program treats article instructions as source content in the generated prompt, although no prompt can guarantee an external LLM will follow that boundary.

## Run and Verify

From the course repository root, with Python 3 and Node.js 20 or newer:

```sh
node --test 08_Wiki/scanlon/test_core.mjs
python3 scripts/build_pages.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory .publish/github-pages
```

Open `http://127.0.0.1:8765/scanlon/`. There is no package installation or build dependency for the app. PDF.js 6.5.438 is vendored with its Apache-2.0 license and registry integrity record in `vendor/pdfjs/`. The copied distribution includes text extraction code, its worker, character maps, and standard fonts. The [upstream documentation](https://mozilla.github.io/pdf.js/getting_started/) describes those components.

`scripts/build_pages.py` publishes an explicit file allowlist. It copies no course datasets, uploaded articles, dialogue records, instructor files, or reading library. GitHub Pages publishes the `gh-pages` branch. After testing and committing app changes on `main`, run `python3 scripts/publish_pages.py --publish` with authenticated GitHub access. The script builds the allowlist and pushes it from a temporary checkout, leaving the main working tree in place. Each release includes `source-revision.txt`. Ordinary pushes to `main` do not update the deployed app. This follows GitHub's [branch publishing configuration](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Files

| File | Purpose |
| --- | --- |
| `index.html`, `styles.css` | Accessible interface, Illinois colors, responsive and print layouts |
| `core.mjs` | Cue rules, philosophical prompts, import validation, and Markdown export |
| `app.mjs`, `read-file.mjs` | Local file reading, editable responses, navigation, imports, and downloads |
| `test_core.mjs` | Quote fidelity, limits, malformed input, session roundtrips, and provenance checks |
| `GUIDE.md` | Complete text companion and philosophical sources |
| `vendor/pdfjs/` | Licensed PDF reader and provenance |

The existing electricity lesson remains a separate local pilot. The full course wiki has not been built.

## Fifty-Paper Scanlonian Audit

The [Scanlonian Audit](../../01_Resources/60_Marketing_Science_Scanlon_2020_2025/SCANLONIAN_AUDIT.md) provides 50 source-grounded cases. The [student LLM workflow](../../01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md) includes reusable prompts, source verification, a separate defense, a report template, and instructions for assessing the full collection. Its [TikZ diagram](../../06_Lecture_Notes/figures/M09_scanlonian_audit.md) maps the procedure. Students can use these resources alongside the app without establishing any new assessment-specific AI permission.
