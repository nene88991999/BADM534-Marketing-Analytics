# Review Verification

Verified December 5, 2026. The [review scope](REVIEW_SCOPE.json) records source versions, retrieval, and limits. The [chapter review](CHAPTER_REVIEW.md) distinguishes source claims from the course's philosophical applications and retains material counterevidence.

## Calculations and Code

The [original example](../../03_Data_and_Code/Causal_Evidence_and_Unity/README.md) executed with Python 3.14.8 and passed its assertions. An independent enumeration of all 21 binary joint-outcome tables with the specified margins confirmed an average effect of .20 and a harmed share between zero and .20. Enumeration of the three-policy binary screen configurations confirmed that two-thirds passing margins permit a joint passing share between zero and two thirds.

`python3 scripts/check_lecture_code.py` verified 162 matching, syntactically valid source blocks. Downloaded reference code was not executed. The calculations are exact synthetic constructions; they supply no new empirical estimate or estimate of the prevalence of harmful research practices.

## Documents and Slides

The full lecture notes and standalone Marketing Dialectics document were rebuilt with Pandoc and Tectonic. Their lengths are 859 and 284 PDF pages. The updated builds reported no overfull boxes or missing characters. Existing underfull-box and package warnings remain. The two-page syllabus was regenerated with ReportLab.

Rendered inspection covered the new or reflowed prose and its boundaries on full PDF pages 15–16, 18–19, 57–58, 292–293, 295–296, 411–412, and 768–772, as well as cover page 1 and contents pages 2 and 12. Standalone Marketing Dialectics pages 1–2 and 193–197 and both syllabus pages were inspected. Prose, figures, equations, and code remained readable without clipping.

All 15 session decks were compiled from maintained sources. Rendered inspection covered Session 1 slides 39–40, Session 2 slide 42, Session 7 slide 32, Session 9 slide 3, Session 10 slides 35 and 44, and Session 14 slides 13, 22, and 34. Unchanged session PDFs were preserved after exact comparison of all their page-content streams. All 675 pages of the combined deck match their individual decks in extracted text. The session checker verified 15 sessions, 45 slides and 170 minutes per session, 15 midpoint activities, and 1,001 local links. Artwork and editable diagrams were preserved.

The seven-part critique in M9 §9.90 is integrated into M1, M2, M5, and M6, the corresponding slides, both resource catalogs, syllabus coverage, and optional exercises. The new activity preserves the existing 25-minute allocation. Source claims, philosophical applications, and hypothetical mechanisms remain distinguishable. Students can reject the course critique through supported argument.

## Publication Checks

Changed Markdown file links resolve locally. `git diff --check` passed. Private collaboration files, local source copies, and render previews remain excluded from publication. The course context is regenerated from the maintained public sources with `python3 scripts/build_llm_context.py`.

## Subsequent Causal Information Extension

The [causal information extension](CAUSAL_DESCRIPTION_GAP.md) adds exact hard-intervention comparisons and related readings. The subsequent full notes and Marketing Dialectics builds contain 867 and 285 PDF pages. The [extension verification](../../03_Data_and_Code/Causal_Evidence_and_Unity/VERIFICATION.md) records its numerical, layout, and publication checks; the earlier review counts above describe the preceding release.
