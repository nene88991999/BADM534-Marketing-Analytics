# Verification

Checked November 28, 2026. The app is browser-local and uses no model service. These checks establish behavior within their stated scope; they do not establish a learning effect or the philosophical correctness of a student's conclusion.

## Logic and Input Checks

`node --test 08_Wiki/scanlon/test_core.mjs` passes seven tests covering exact passage extraction, decimal preservation, source counterevidence retention, empty cue sets, length and paragraph limits, malformed JSON, schema validation, wrong-article rejection, fabricated-quotation rejection, saved-session roundtrips, prompt boundaries, and Markdown export escaping.

JavaScript syntax checks pass for the application modules. The PDF.js distribution's SHA-512 package integrity was checked against the npm registry record. Its upstream license and provenance are retained.

## Browser Checks

The Codex in-app browser exercised the synthetic electricity case, exact reading cues, evidence fields, a personal-position comparison, principle and reply fields, judgment selection, report preview, session download, LLM prompt preview, fabricated-quotation rejection, and valid-quotation import. Imported HTML was displayed as literal text; no image element was created from it. The saved JSON file was read back and its article, responses, and personal position were checked.

The actual `readLocalFile` module was exercised in a browser fixture using local File objects. Text and Unicode Markdown content were preserved. The published course syllabus produced 5,363 characters with its title and PDF page markers. Invalid PDFs, unsupported file types, and oversized inputs were rejected. This check used the same reader called by the application, without relying on the native file chooser.

The rendered entry screen was inspected at desktop width and 390 pixels. At the narrow width, the document width equaled the viewport width, with no horizontal page overflow.

Native file-picker automation and a native confirmation dialog blocked later click tests in the available in-app browser. Destructive changes now use an accessible in-page dialog. The native file-picker integration, pasted-session recovery, final confirmation interaction, complete keyboard traversal, and operating-system print dialog have not yet been verified through that browser. Session validation and file parsing were tested separately as described above. Scanned PDFs have no OCR path, and complicated PDF reading order requires manual checking.

## Publication

GitHub Pages uses the `gh-pages` publication branch. Deployment status and the public app URL are recorded in `course.json`. `scripts/build_pages.py` copies only its explicit app allowlist and licensed PDF-reader assets; local test fixtures and the surrounding course library are excluded. Run the pure-function tests before invoking `scripts/publish_pages.py --publish`. The release records the source commit in `source-revision.txt`.

The first public release completed successfully on GitHub Pages. The live HTML, CSS, application modules, and build manifest matched the reviewed local build byte for byte. The local verification fixture returned HTTP 404. The public page rendered with its course navigation, article controls, privacy explanation, and philosophical source links. Deployment source revisions are available at [source-revision.txt](https://nene88991999.github.io/BADM534-Marketing-Analytics/source-revision.txt).
