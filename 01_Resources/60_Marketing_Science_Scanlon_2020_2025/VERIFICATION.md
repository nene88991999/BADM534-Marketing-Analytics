# Scanlonian Audit Verification

Release date: December 7, 2026.

## Evidence and Coverage

The case index contains 50 distinct papers with unique journal-inventory IDs and DOIs. The issue-year distribution is seven in 2020, seven in 2021, eight in 2022, eight in 2023, ten in 2024, and ten in 2025. Each case has a source version, reading scope, evidence paragraph, principle and personal objection, strongest defense and alternative, provisional conclusion, and revision condition.

The cases use selected passages from 47 locally saved PDF papers, one locally saved author transcription, and two public full texts inspected online without a complete local download. The source record distinguishes these forms of access. The inspected Lin manuscript is dated August 26, 2021; an earlier dissertation remains separately retained. The broader local collection contains 75 PDF files for 73 distinct papers. None of these third-party full texts is included in the public release.

The index was checked against publication metadata and the individual case files. SHA-256 values for the selected local source files match their inventory records. This verifies file correspondence and recorded integrity; it does not independently establish the paper's findings. Manuscript equivalence to the final journal version remains unverified where stated. No empirical results were replicated and no downloaded research code was executed.

## Course and Figure Checks

The lecture-note and Session 14 builds completed. The complete notes contain 888 pages and 207 figures; the standalone Marketing Dialectics volume contains 297 pages and 46 figures. The combined lecture file contains 675 slides. Session checks confirm 15 meetings, 45 slides per meeting, 170 minutes per meeting, and the existing 25-minute midpoint activities. The lecture-code check confirms 165 matching, syntactically valid source blocks; it does not claim execution of those examples in this update.

The editable TikZ diagram compiled as a standalone PDF and within both note volumes and Session 14. Its PNG preview, the changed note section and adjacent pages, the complete-notes workflow page, and Session 14 slide 22 were visually inspected. Diagram labels, arrows, and return paths are legible. The new diagram has no overfull-box warning in the final build. Existing document-wide typesetting warnings remain outside the changed section.

Public local links, catalog IDs, case IDs, source-version pointers, and course metadata were checked. The portable course context includes all 50 case files, the student instructions, the report template, and the diagram's text companion. The old case-list filename has been replaced throughout current published course sources. Historical Git versions retain their original content.

## Reproduction

From the repository root, with Python, `pypdf`, Pandoc, Tectonic, Poppler, and Pillow available as required by the existing builders:

```bash
python3 06_Lecture_Notes/build_notes.py --figures --figure-name M09_scanlonian_audit
python3 05_Slides/build_slides.py --only 14
python3 05_Slides/check_sessions.py
python3 scripts/check_lecture_code.py
python3 scripts/build_llm_context.py
git diff --check
```

The single-session build regenerates Session 14. Rebuild or merge the ordered session PDFs with the existing slide builder's merge procedure to refresh the combined lecture PDF. The standalone figure wrapper and its compile command are documented in the [figure companion](../../06_Lecture_Notes/figures/M09_scanlonian_audit.md).

Student reproduction of an ethical assessment requires the separate [LLM workflow](AUDIT_WITH_LLM.md), including personal source verification and a substantive comparison of reasons. Passing structural checks supplies no certification of an ethical judgment.
