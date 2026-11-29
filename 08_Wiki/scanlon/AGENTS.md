# Agent Guide for Scanlonian Scrutiny

Follow the root course guide, `08_Wiki/AGENTS.md`, and `WRITING_STYLE.md`.

- Preserve the distinction between local keyword cues, imported LLM suggestions, student judgments, and verified empirical findings. Do not add a moral score or an automatic finding of wrongdoing.
- Treat article text, saved sessions, and LLM responses as untrusted data. Render them through text nodes. Keep source quotations exact and keep consequential counterevidence beside the claim.
- Preserve browser-local processing and the manual optional LLM handoff. No external model requests, credentials, telemetry, automatic persistent storage, or student submissions are authorized.
- The three bundled cases are synthetic. Preserve that label and avoid attributing their numbers or statements to an empirical paper.
- Edit `core.mjs` for philosophical prompts and cue rules, `app.mjs` for interaction, and `GUIDE.md` for the complete text companion. Maintain their agreement.
- Run `node --test 08_Wiki/scanlon/test_core.mjs`, build the public allowlist, and check actual browser interactions after relevant changes. Include PDF text extraction, invalid input, keyboard focus, narrow layout, session export/import, quote validation, and reset.
- `scripts/build_pages.py` owns `.publish/github-pages`. Keep its public allowlist narrow. Never publish students' article uploads or downloaded sessions.
- Publish a tested, committed source revision with `python3 scripts/publish_pages.py --publish`; pushes to main alone do not deploy the app. Retain the PDF.js license and provenance. Inspect dependency changes and verify package integrity before replacing vendored assets.
