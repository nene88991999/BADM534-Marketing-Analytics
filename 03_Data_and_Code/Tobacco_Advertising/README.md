# Tobacco Advertising, Agency, and Lung-Cancer Mortality

A cigarette manufacturer can increase sales by associating smoking with independence. The commercial gain leaves a separate question: whether that appeal respects the people who bear dependence and health risks. Historical advertisements, a 1981 company market analysis, and U.S. lung-cancer mortality records connect the marketing decision to its human stakes.

[Detailed Notes](../../06_Lecture_Notes/cases/Tobacco_Advertising.md) | [Notes PDF](../../06_Lecture_Notes/Tobacco_Advertising_Case.pdf) | [Slides](../../05_Slides/C01_Tobacco_Advertising.md) | [Activity](../../07_Labs/Tobacco_Advertising/README.md)

## Evidence

- **36 advertisements**, selected systematically from three frozen Stanford SRITA galleries. Each image lives in `data/ads/<archive_id>/ad.jpg`, beside its catalog HTML and source JSON. The selection includes international examples; it is not a probability sample of U.S. advertising exposure.
- **50 trading areas** from Table 16 of the 1981 Virginia Slims market analysis, with the corresponding reported regression; **20 magazine readership profiles** and **18 listed women's-magazine placements** from Tables 14 and 11.
- **1980–2017 annual lung and bronchus cancer mortality**, by sex and source race groups, from NCI's historical Cancer Statistics Review. The primary health comparison uses national, all-race, age-adjusted rates. Rates are deaths per 100,000, not death counts or campaign-attributable deaths.
- **Synthetic exercises** for cessation-support choices, retention value, comprehension experiments, prospective power, difference-in-differences, and protective outreach allocation. Every synthetic output has `synthetic` in its filename and an explicit flag or status.

The historical regression gives a slope of 0.008009 and correlation of 0.428629, reproducing the printed 0.008 and 0.43. The report itself acknowledges that existing market share helped determine advertising spending. The association therefore does not identify advertising lift. Women’s lung-cancer mortality rises from 24.13 in 1980 to 41.60 in 2002, then declines to 30.64 in 2017. These are population health outcomes; campaign-specific attribution requires additional exposure and counterfactual evidence.

## Reproduce

Python 3.11–3.13 is recommended; the release was executed on Python 3.13.5 with the pinned packages. Start from this folder:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/download_sources.py
python src/run.py
python src/verify.py
```

On Windows, create the environment with `py -3.13 -m venv .venv` and activate with `.venv\Scripts\activate` instead. The analysis runs offline. No API key, external AI service, paid database, or original company software is needed. Images and frozen PDFs are included in the repository.

To write an independent result directory:

```bash
python src/run.py --out /tmp/tobacco-replication
python src/verify.py --out /tmp/tobacco-replication
```

`download_sources.py` checks the 129 input hashes. Its optional `--fetch-missing` flag restores missing remote files only when their SHA-256 matches the frozen manifest. Changed web pages require restoring the committed snapshot. It never silently overwrites inputs. The source selection and manual transcription are documented in [Provenance](PROVENANCE.md); recomputation begins from those frozen observations.

The local `.gitattributes` preserves every input under `data/` byte for byte, including original line endings, so the source hashes remain valid after a Git checkout.

## Files and Outputs

| Path | Contents |
| --- | --- |
| `data/ads/` | Original web-resolution images, individual catalog pages, and source metadata |
| `data/raw/` | Company PDF/OCR, government tables, and archival context |
| `data/transcribed/` | Visually checked tables with PDF page and Bates locators |
| `data/ad_annotations.csv` | Separate AI-assisted visual codes and short excerpts |
| `src/` | Complete extraction, analysis, verification, and retrieval programs |
| `results/data/` | Machine-readable analytical tables |
| `results/` | Regression, prediction, clusters, reconciliations, mortality, and synthetic calculations |
| `results/figures/` | Rebuilt figures in PNG and vector PDF |
| `results/ad_gallery.html` | Offline image gallery with critical annotations and source links |
| `source_manifest.json` | URL, date, size, SHA-256, and input type |

Open `results/ad_gallery.html` locally after cloning or downloading the repository. GitHub's file view displays its source rather than running this local gallery. The Markdown notes and the individual image folders also display the ads directly on GitHub.

[Data Dictionary](DATA_DICTIONARY.md) | [Annotation Codebook](CODEBOOK.md) | [Provenance](PROVENANCE.md) | [Rights](RIGHTS.md) | [Method Map](METHOD_MAP.md) | [Calculation Checks](results/verification.json) | [Release Checks](REPLICATION_CHECKS.json)

## Rebuild the Course Exhibits

`python src/run.py` also writes nine editable TikZ files to `results/figures`. From a full course checkout, `python src/sync_notes.py` updates the exact Python blocks in the notes and copies the TikZ sources into the notes figure directory. Rebuild notes with `06_Lecture_Notes/build_notes.py --figures` and the case slides with `05_Slides/build_tobacco_case.py`. See the respective build guides for Pandoc, Tectonic, and Poppler requirements.
