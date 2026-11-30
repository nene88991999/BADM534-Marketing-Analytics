# Building the Lectures

`source/sessions.json` contains the projected content and substantive presenter notes. `theme.tex` supplies the shared Beamer format. Conceptual diagrams are in `figures/`, shared analytical figures are included from `../06_Lecture_Notes/figures/`, and original artistic images are in `assets/`. Midpoint worksheets are in `activities/`.

## Requirements and Commands

Use Python 3, `pypdf`, and a XeLaTeX-compatible Tectonic installation. Tectonic may download TeX packages on the first run. Building executes the local authoring script and TeX sources, not the reference notebooks in the resource library.

From the repository root:

```sh
python3 05_Slides/build_slides.py --tectonic /path/to/tectonic
```

The command writes 15 session PDFs, editable LaTeX files, complete Markdown companions, and a combined PDF with session bookmarks. Intermediate products are under ignored `05_Slides/build/`.

```sh
python3 05_Slides/build_slides.py --sources-only
python3 05_Slides/build_slides.py --tectonic /path/to/tectonic --only 14
python3 05_Slides/build_slides.py --tectonic /path/to/tectonic --only 14 --presenter
```

Presenter mode writes a two-screen PDF to the selected session's build directory. The public deck remains the single-screen version. Rebuild the full collection after individual edits to refresh the combined PDF.

## Calculations and Companions

```sh
python3 03_Data_and_Code/Lecture_Examples/session_examples.py all
python3 03_Data_and_Code/Lecture_Examples/retention_welfare.py
python3 scripts/check_lecture_code.py
```

The small examples use only Python's standard library. They cover the projected calculations, including an independent grid check for budget allocation and enumeration of recommendation lists. The retention example writes a separate aggregate CSV and JSON. Empirical cases retain their complete programs, environments, and verification records in the linked data folders and module notes.

## Source and Schedule Checks

```sh
python3 05_Slides/check_sessions.py
```

The checker compares the 15 meeting plans with their session sources, verifies 40–50 slides and 170 minutes per meeting, checks midpoint activities and local links, compares generated companions, verifies artwork hashes, and reads every PDF page count. It does not replace visual inspection.

## Rendering and Review

Render PDFs with Poppler, inspect every page, and review compilation warnings before publication. Check code and equation readability, chart labels, table widths, and text near the orange rules. Check presenter mode separately. Page counts must agree with the content source, and every local link in a companion must resolve. Compilation verifies TeX execution; it does not establish the validity of an empirical interpretation.

The [verification record](verification.json) identifies the current revision, artifact hashes, compilation, visual review, source comparisons, and execution scope. Earlier revisions remain in dated fields.

## Historical Tobacco Case

Edit `source/tobacco_case.json`, then run `python build_tobacco_case.py --tectonic /path/to/tectonic`. The builder uses the common theme and frame renderer. Images remain in `../03_Data_and_Code/Tobacco_Advertising/data/ads/`. After analysis changes, run the case pipeline and `src/sync_notes.py` to refresh the exact Python blocks and generated TikZ before rebuilding PDFs. Render and inspect all 45 case slides and changed notes pages.

## Grubhub Case

Run `python build_grubhub_case.py --tectonic /path/to/tectonic` after synchronizing the case figures. The maintained source is `source/grubhub_case.json`; the builder creates the PDF, TeX, and complete Markdown companion and verifies 45 pages.

## Household-Budget Case

Edit `source/household_case.json` and run `python build_household_case.py --tectonic /path/to/tectonic` from this folder. The builder creates the 45-slide PDF, LaTeX source, and complete Markdown companion. Run the analysis and `sync_notes.py` in `../03_Data_and_Code/Data_Centers_and_Household_Spending/` before rebuilding analytical figures. Preserve the full specification record and the activity on slides 22–26.
