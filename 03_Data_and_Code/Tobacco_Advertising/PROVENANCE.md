# Sources and Transformations

## Advertising Corpus

The retrieval snapshot is November 29, 2026. The three galleries are [Mass Marketing Begins](https://tobacco.stanford.edu/cigarettes/targeting-women/mass-marketing-begins/), [Let's Smoke, Girls](https://tobacco.stanford.edu/cigarettes/targeting-women/lets-smoke-girls/), and [You've Come a Long Way, Baby](https://tobacco.stanford.edu/cigarettes/womens-cigarettes/youve-come-along-way-baby/).

For a gallery containing N image records in its saved page order, select zero-based positions `round(i*(N-1)/11)` for i = 0,...,11, using Python's rounding rule. Preserve each gallery's frame size and selected one-based positions in `data/selection_frame.json`. This yields 12 images per gallery. No image was replaced based on the analytical outcome. Gallery order is curator-controlled, so systematic spacing does not produce a probability sample of historical campaigns. It also does not balance publication years, countries, exposure, or audience size.

Each record's `Download image` link supplied the saved image. Original bytes are preserved. The catalog's `Published` field supplies the year; the website upload date does not. Ten selected images have no recorded publication year. Language is observed from the image; national audience is not inferred from language. Duplicate image hashes are checked. Course descriptions and codes are stored separately from source descriptions.

## Company Records

Princiotta (1981), *Virginia Slims Market Analysis*, May/June. UCSF Industry Documents Library ID **qlhk0130**, Bates **2043787044–2043787101**, 58 PDF pages. [Catalog](https://www.industrydocuments.ucsf.edu/docs/qlhk0130). The public PDF and OCR are frozen in `data/raw`. `virginia_slims_catalog.json` is a filtered metadata response, not the unaltered API response; fields were obtained from `https://solr.idl.ucsf.edu/solr/ltdl3/document?wt=json&id=qlhk0130&fl=id,ti,dt,artifact,fulltext,bn,pg,au`.

| Input | Source Locator | Transformation |
| --- | --- | --- |
| Trading areas | Table 16, printed p. 27, PDF p. 29, Bates 2043787072 | All 50 rows visually checked; obvious OCR spacing corrected; source numbers retained |
| Reported regression | Graph 3, printed p. 28, PDF p. 30 | Intercept 1.40, slope 0.008, correlation 0.43 independently compared with table calculations |
| Endogenous allocation discussion | Printed p. 20, PDF p. 22 | Preserved in interpretation of the regression |
| Magazine profiles | Table 14, printed p. 23, PDF p. 25, Bates 2043787068 | 20 named magazine rows; selected age, sex, readership, and education columns; unlabeled summary row excluded |
| Magazine plan | Table 11, printed p. 16, PDF p. 18, Bates 2043787061 | 18 listed women's-magazine rows and printed subtotals; April 1981 plan status retained |

The media allocation in Table 16 concerns 1980. The market-share measurement date is not explicit in that table and remains missing. The 1981 report date is not substituted for an outcome date. `region` is the first digit of the printed trading-area code, used as a seven-block validation convention. It is not an independently verified modern geographic crosswalk. Trading areas must not be joined to county mortality using city names.

The magazine-name correction `Madamoiselle` to `Mademoiselle` is explicit in code. No fuzzy join is used. Metropolitan Home is unmatched; Apartment Life, Gourmet, and Redbook appear only in the profile table. The listed women's placements total 292 pages, versus a printed subtotal of 308. The 16-page gap remains unallocated. This is an unresolved source reconciliation, not evidence of intentional falsification.

## Mortality

National Cancer Institute, *SEER Cancer Statistics Review, 1975–2017*, lung and bronchus section, **Table 15.9, PDF p. 9**. [Frozen source URL](https://seer.cancer.gov/csr/1975_2017/results_merged/sect_15_lung_bronchus.pdf). The table reports national U.S. mortality from death certificates, distinct from the report's SEER registry incidence tables. Annual 1980–2017 rows yield 342 sex-by-race observations. The 1975–1979 and 1975–2017 aggregate rows are retained in a separate file, never expanded into annual observations.

Rates are age adjusted to the 2000 U.S. standard population using 19 age groups, per 100,000. The main figure uses the all-race Female and Male columns. Sex and race labels retain the historical table's categories. Death-certificate coding, the selected age standard, and diagnostic classification shape the outcome. Age-adjusted rates must not be multiplied by an unadjusted population to recover counts.

The previously retrieved NCHS smoking-prevalence PDF is background only and is not an analytical input or a projected outcome. The health analysis centers on lung-cancer mortality. Survey redesign concerns do not establish that all prevalence estimates are invalid.

## Reproducibility Boundary

The code reproduces transformations, statistics, figures, and synthetic exercises from frozen inputs. Archival selection, manual transcription, and visual interpretation remain documented research operations. The initial annotations were produced with AI assistance and visually checked in this preparation; no independent second coder or human validation sample is claimed. A second reader can inspect every image and revise a separate annotation file.

Hashes verify the bytes used, not historical truth, rights clearance, representativeness, or causal validity. The 1981 report was written for a commercial decision. The ad archive reflects preservation and curation. Mortality records reflect public-health recording institutions. Their different purposes make provenance part of the substantive analysis.
