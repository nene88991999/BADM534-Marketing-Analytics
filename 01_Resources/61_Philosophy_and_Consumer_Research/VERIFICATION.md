# Verification Record

Checked December 7, 2026.

## Source and Content Checks

- Nine source files have PDF signatures, parse successfully, and match the page counts and SHA-256 checksums in `SOURCE_INVENTORY.json`.
- The inventory contains 13 source records with separate download and reading statuses. Selected passages, full-text HTML, and abstract-only readings are identified explicitly.
- The reference ledger contains the 191 records present in the focal article's Crossref deposit. Completeness against the printed bibliography has not been established.
- All new resource Markdown file links and catalog paths resolve locally. Both resource catalogs contain one entry for this collection.
- Original PDFs, extracted text, and raw source metadata are ignored by Git. No downloaded research code was executed. No new empirical estimate is reported.

## Course Build and Rendering

The maintained slide JSON and M9 Markdown were rebuilt with the existing course builders. Sessions 1 and 2 each contain 45 rendered pages including the cover. The combined lecture deck contains 675 pages. Meeting allocations remain 15 sessions of 170 minutes.

The complete lecture notes contain 889 pages; the separate Marketing Dialectics volume contains 298. Their release metadata was updated to these observed counts. Changed slide pages were rendered and visually inspected: Session 1 pages 6–8 and Session 2 pages 8–9. The new M9 subsection and neighboring page breaks were inspected in the separate volume, PDF pages 7–10. No clipping or overlap was observed on these pages.

Build commands use locally installed Pandoc, Tectonic, and Poppler binaries:

```sh
python3 05_Slides/build_slides.py --only 1 --tectonic /path/to/tectonic
python3 05_Slides/build_slides.py --only 2 --tectonic /path/to/tectonic
python3 06_Lecture_Notes/build_notes.py --pandoc /path/to/pandoc --tectonic /path/to/tectonic --pdftoppm /path/to/pdftoppm
python3 scripts/build_llm_context.py
git diff --check
```

The combined slide PDF was regenerated from all 15 session PDFs using the builder's existing append-and-outline procedure. The shared LLM context was regenerated after the source and release metadata changes. Source copies remain outside that context.
