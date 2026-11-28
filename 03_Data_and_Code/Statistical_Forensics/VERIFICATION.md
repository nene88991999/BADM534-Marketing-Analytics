# Verification Record

Checked November 28, 2026.

- Transcribed all 48 nonblank coefficient/SE pairs in Tables 1–7 of the recorded paper version, retaining decimal precision, stars, units, period, observation count, utility count, and page/column anchors. Inspected the seven table pages visually against the transcription.
- Executed `table_checks.py` with Python 3.13.5 and SciPy 1.15.3. All 48 star categories are compatible under a normal reference; one differs under the explicit Student G−1 alternative. Both findings remain in the released output.
- Passed six tests covering rounding, reference distributions, independent Gaussian quadrature, exhaustive enumeration of all 256 ordered four-person integer samples on support 1–4, incompatible joint moments, covariance bounds, and the equal-average household counterexample.
- Verified input, program, and result checksums. CSV output uses LF line endings. No original panel, external AI service, or downloaded third-party program was executed.
- Verified 138 complete matching Python listings across the notes. The new example appears in M2 §2.37.5.
- Compiled the 742-page complete notes and 195-page Marketing Dialectics volume, Session 2 with 40 slides, Session 14 with 147 slides, and the 603-slide combined collection. Two new editable TikZ figures bring the total to 169.
- Rendered and inspected 32 selected pages covering new sections, code, figures, glossary entries, slides, and neighboring transitions. Resolved the new figure's initial spacing issue; final affected builds have no overfull-box warnings.
- Verified 287 glossary entries, local links in the new guides, release pointers, and regenerated LLM context. Source records identify 23 readings/case documents and two unchanged CC BY 4.0 PDFs.

The verified calculations concern rounded published summaries and expressly synthetic examples. Their validity does not establish the original causal design, identify data fabrication, or demonstrate downstream losses caused by the HBS article. The case assessment states each demonstrated numerical or inferential failure separately.
