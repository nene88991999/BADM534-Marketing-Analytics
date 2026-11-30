# Grubhub: Fees, Exit, and Consumer Agency

A platform chooses when to disclose mandatory charges and how easily a subscriber can leave. The commercial outcome is conversion or retained revenue. The customer outcomes include informed comparison, time spent searching, and successful cancellation.

Read the [case notes](../../06_Lecture_Notes/cases/Grubhub.md), use the [45-slide deck](../../05_Slides/C02_Grubhub.pdf), and complete the [midpoint activity](../../07_Labs/Grubhub/README.md).

## Evidence and Scope

| Evidence | Unit and Coverage | Interpretation |
| --- | --- | --- |
| FTC and Illinois complaint | Selected historical records filed December 17, 2024 | Allegations and examples; the settlement contains no admission of the allegations. |
| Entered court order | December 31, 2024, N.D. Illinois | Case-specific disclosure and cancellation obligations. |
| Public menu snapshot | First 30 listings at one Chicago public address on November 29, 2026, local time | 29 fee schedules and one closed restaurant; a platform-ranked convenience sample. |
| Public bag observations | Three quantities of one item at a separate pilot restaurant | Actual displayed food subtotals and fees; final checkout required an account. |
| Synthetic decisions | A randomized trial, prediction, choice, retention, and adaptive allocation | Explicitly specified illustrations; no customer microdata or Grubhub treatment effects. |

The observed menus displayed delivery charges and service percentages before basket creation. The pilot confirmed zero charged delivery and service fees above the displayed USD 50 threshold. These observations are retained alongside the historical criticism. Taxes, tips, final checkout totals, customer behavior, and individual harm remain unobserved.

## Reproduce

From this directory, create an environment and run:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/run.py
```

All analyses run offline after dependency installation. The frozen inputs in `data/` are checked against [source_manifest.json](source_manifest.json). The [results](results/README.md) contain complete aggregate tables, the synthetic records, eight editable TikZ figures, and verification output. Use `python src/run.py --output /tmp/grubhub-reproduction` for a separate run. Python 3.13 and the pinned package versions were used for the course run.

The [data dictionary](DATA_DICTIONARY.md), [collection protocol](COLLECTION_PROTOCOL.md), [evidence codebook](CODEBOOK.md), [experiment protocol](EXPERIMENT_PROTOCOL.md), [method map](METHOD_MAP.md), and [provenance](PROVENANCE.md) define the observations and extensions. [Rights](RIGHTS.md) differ between government sources, numerical observations, and third-party interfaces.

## Verification

The pipeline verifies source hashes, distinct restaurant IDs, availability denominators, historical and current monetary sums, missing checkout fields, paragraph anchors, all-participant experimental estimates, choice shares, and retention boundaries. The live collection is a dated snapshot. Rerunning the Python reproduces the frozen calculations; a new browser collection would produce a new sample.
