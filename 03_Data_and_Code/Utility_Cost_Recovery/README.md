# Utility Disclosures and Household Costs

A household advocate must assess whether an assurance about electricity affordability addresses infrastructure cost recovery. The example retrieves public disclosures, identifies passages for contextual reading, and compares claims about investment, customer charges, and revenue offsets. The resulting evidence establishes institutional mechanisms and stated plans. A data-center-specific causal effect requires a separate empirical comparison.

## Inputs and Reproduction

The purposeful selection contains six documents from five issuer families, including three earnings calls. Ten course-authored paraphrases retain speakers, locators, populations, evidence stages, counterevidence, and interpretation limits. These are assistant-prepared annotations checked against sources, with independent human coding pending. Counts describe the selection. They do not estimate prevalence among utilities.

From this directory, use Python 3.10 or later:

```sh
python3 analyze.py
python3 test_examples.py
```

Both commands run offline using committed metadata. `analyze.py` creates the [comparison matrix and coverage outputs](results/README.md), including two transparent bill calculations. The [data dictionary](DATA_DICTIONARY.md) defines every field. The [codebook](CODEBOOK.md) explains interpretation; the [methodological readings](../../01_Resources/42_Qualitative_Evidence/README.md) support the qualitative practices.

To retrieve the fixed public-source list:

```sh
python3 collect.py --download
python3 collect.py
```

The first command makes sequential requests and caches accessible documents with hashes and retrieval receipts. The second reprocesses the cache without network access. HTML extraction uses explicit article boundaries and excludes scripts and styles. PDF extraction, when used, requires `pypdf`; it removes repeated page furniture and retains page locators. Current verified runs use HTML renditions. The retrieval output and passage windows remain in ignored `.cache/`. Download failures remain unavailable; they never become zero-match documents. Inspect extracted boundaries and complete speaker turns before annotating. No API key, paid service, or external LLM upload is needed.

Direct automated retrieval of the Evergy and CenterPoint issuer-hosted PDFs and the SEC accounting disclosure returned HTTP 403. Separately accessible public ROIC transcript renditions were retrieved for both calls. Their selected passages were cross-checked against the issuer PDFs using the web reader. The PSEG passage was checked against its public transcript rendition and the regulator's related announcement; the original call recording was not independently transcribed. The accounting passage was checked with the web reader but remains absent from the machine-extracted corpus. The frozen snapshot records five successful document downloads and one unavailable document. A fresh collection writes a separate snapshot; it never silently replaces the committed release.

## Evidence and Course Coverage

M5 §5.27 supplies complete collection and analysis code, the qualitative procedure, and the source comparison. M6 §6.36 separates mechanism evidence from identification. M9 §9.33 uses the evidence in a stakeholder argument. Sessions 7 and 14 include the corresponding discussion. The [lab](../../07_Labs/Qualitative_Evidence/README.md) is optional ungraded practice.

The reviewed electricity paper itself allows cost recovery and reports positive residential spillovers. The case challenges categorical reassurance, residual causal attribution, and extrapolation beyond the study's 2020–2025 window. It does not claim that these disclosures overturn the historical coefficient. Most selected disclosures were made in 2026, after that window.

## Provenance and Rights

The instructor's existing analysis supplied research leads. The public adaptation uses independently checked third-party disclosures and original code and paraphrases; private notes and manuscripts are excluded. [sources.json](sources.json) identifies the primary documents and retrieval renditions. Full transcripts and lengthy extracts remain local because no redistribution permission was established. Public outputs contain metadata, counts, short original paraphrases, citations, and three brief [verbatim excerpts](data/excerpts.json) reproduced in boxes in M5. The [manifest](manifest.json) records hashes and the [verification record](VERIFICATION.md) distinguishes executed work from proposed qualitative checks.

## Standalone Case: Calls, Infrastructure, and Bills

[Detailed notes](../../06_Lecture_Notes/cases/Utility_Calls_and_Household_Costs.md) | [Notes PDF](../../06_Lecture_Notes/Utility_Calls_and_Household_Costs_Case.pdf) | [45-slide sequence](../../05_Slides/C03_Utility_Calls_and_Household_Costs.md) | [Activity](../../07_Labs/Qualitative_Evidence/CASE_STUDY.md)

The 170-minute alternative sequence develops institutional context, passage retrieval, directed coding, source triangulation, public claims, and a Scanlonian argument for proportionate inquiry. It preserves the six-document selection and ten annotations. Additional institutional readings in the resource guide are contextual references, outside the retrieval denominators.

```sh
python3 case_study.py
python3 case_study.py --local-corpus
```

The first command reproduces the [case tables](results/case/README.md) offline from the frozen metadata. The second additionally requires the existing frozen local documents; it checks their hashes and extracted counts and reruns passage selection without network requests. If a newly retrieved source differs, the verification stops for review. `data/case_retrieval_snapshot.json` records the executed passage assessment with counts and source hashes. It contains no full transcript passages.

The narrow rule finds zero of three known excerpts in 66 overlapping windows; the broader institutional rule finds two in 227 windows. The known targets are a partial positive benchmark, and the broader rule was designed using the selected examples. These are coverage diagnostics, with no estimated retrieval precision or generalization performance.
