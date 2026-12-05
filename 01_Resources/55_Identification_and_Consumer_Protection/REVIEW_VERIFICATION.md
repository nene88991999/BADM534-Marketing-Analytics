# Review Verification

Verified December 5, 2026. The [review scope](REVIEW_SCOPE.json) records source versions, retrieval, and limits. The [chapter review](CHAPTER_REVIEW.md) distinguishes source claims from the course's philosophical applications and retains material counterevidence.

## Calculations and Code

The [original example](../../03_Data_and_Code/Causal_Evidence_and_Unity/README.md) executed with Python 3.14.8 and passed its assertions. An independent enumeration of all 21 binary joint-outcome tables with the specified margins confirmed an average effect of .20 and a harmed share between zero and .20. Enumeration of the three-policy binary screen configurations confirmed that two-thirds passing margins permit a joint passing share between zero and two thirds.

`python3 scripts/check_lecture_code.py` verified 162 matching, syntactically valid source blocks. Downloaded reference code was not executed. The calculations are exact synthetic constructions; they supply no new empirical estimate or estimate of the prevalence of harmful research practices.

## Documents and Slides

The full lecture notes and standalone Marketing Dialectics document were rebuilt with Pandoc and Tectonic. Their lengths are 853 and 280 PDF pages. The updated builds reported no overfull boxes or missing characters. Existing underfull-box and package warnings remain.

Rendered inspection covered the new M6 section and surrounding pages (full PDF pages 405–409), the new M9 section and surrounding pages (761–766), the added glossary entries (832 and 840), and the affected covers and contents pages. The standalone M9 addition and its boundary were also inspected on PDF pages 189–193. Tables, equations, code, and prose were readable without clipping.

Sessions 10 and 14 were rebuilt from their maintained source. Rendered inspection covered changed slides 43 and 45 in Session 10 and slides 10, 13, 22, and 38 in Session 14. The combined deck was regenerated. The session checker verified 15 sessions, 675 slides, 45 slides per session, 170 minutes per session, 15 midpoint activities, and 996 local links. Existing artwork and editable diagrams were preserved.

## Publication Checks

Changed Markdown file links resolve locally. `git diff --check` passed. Private collaboration files, local source copies, and render previews remain excluded from publication. The course context is regenerated from the maintained public sources with `python3 scripts/build_llm_context.py`.
