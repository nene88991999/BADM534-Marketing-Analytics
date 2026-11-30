# Verification Record

The original course implementation was executed on November 30, 2026. All 680 prompts were generated before model inference. The same prompt bytes are used for every main run. Names, wording, and answer order are fully crossed; no actual people are sampled.

## Execution

- Three pinned four-bit Qwen2.5 Instruct models, 0.5B, 1.5B, and 7B, ran locally under MLX on Apple silicon.
- Each model completed all 680 free-generation prompts and all 680 conditional two-label scores. All raw outputs and exact ties are retained.
- Three scripted controls completed the same 680-prompt roster. They are explicitly imposed software behavior.
- A separate 27-prompt diagnostic compared question-only, system-only, and full-record contexts. It preserves format conflicts as diagnostics.
- Fourteen software tests passed. They cover pairing, field isolation, answer-order decoding, missing and duplicate responses, altered inputs, invalid output, independent branching, reconstruction, rollback, and report/behavior counterexamples.
- `evaluate.py` reconciled nine complete runs, totaling 6,120 response rows. `reproduce.py` independently checked all twelve displayed model-by-component contrasts against raw results and their valid denominators.

Independent calculations also matched 225 continuity, coverage, and migration rows against the raw forced-choice outputs. Reanalysis from a separate results directory reproduced all six aggregate files and both numerical TikZ sources byte for byte. All 157 Python listings across the course notes matched their runnable source files. The portable context-diagnostic command reproduced the same 27 raw responses.

## Design Decisions and Scope

The initial free-generation runs exposed substantial format failures and answer-order bias. The forced-choice procedure was then added as a separate elicitation design. The 7B model was added after the smaller models' control failures. Every original run remains present; the expanded comparisons were not preregistered. The frozen fictional prompts were unchanged. Both runner source files and their hashes remain available.

The experiment uses authored external records, with no autobiographical histories acquired through sustained interaction. It transfers records between models without fine-tuning or weight transfer. The reported profiles are computational diagnostics. The arithmetic and answer-order failures limit any interpretation as functional selfhood. No moral score, human-validity estimate, or consciousness classification is produced.

## Reproduction and Integrity

`model_manifest.json` records immutable model revisions and file hashes. The model downloader checks every artifact. Per-run manifests record input, response, and runner hashes, software versions, decoding settings, and completion status. The local runtime and model files are excluded from Git. Fresh runs use ignored `runs/` and can be analyzed with `--results-dir`.

The source paper is linked under its arXiv nonexclusive distribution license. The public teaching package contains original code, fictional inputs, recorded local model outputs, and original figures. It contains no private course dialogue or source-paper PDF.

## Course Documents

The full notes and standalone dialectics chapter compiled successfully. Visual review covered 25 relevant note pages, including the new figures, tables, code listing, glossary entries, and adjacent text. Twenty-one slide pages were rendered and inspected across Sessions 5, 11, 12, and 14. Figure labels and command wrapping were corrected and rechecked. Every session retains 45 slides; the combined deck contains 675 slides. The Session 12 activity occupies slides 22–26 and minutes 75–100.
