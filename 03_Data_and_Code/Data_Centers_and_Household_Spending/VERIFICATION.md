# Replication and Presentation Checks

Verified on November 30, 2026, with Python 3.13.5 and the versions in `requirements.txt`. The analysis uses actual public area-level aggregates. No household microdata, synthetic empirical outcomes, or external AI calls enter the spending calculation.

## Numerical Verification

`python study.py` completed from the included, checksum-verified source files. It produced all 108 planned comparisons, 54 ranked discretionary comparisons, 5,400 geographic placebo comparisons, and the documented sensitivity results. The selected six-month apparel gap was independently reconstructed from the raw fractional indexes and released weights: −3.05730519 log points, or −3.01104228%. The reconstruction agrees with the released result within numerical rounding.

`python -m unittest discover -s . -p test_study.py -v` passed seven checks:

1. Nonnegative weights sum to one, and the comparison population has the specified exclusions.
2. Direct calculations from the raw indexes recover all six primary estimates.
3. Perturbing post-period observations leaves fitted weights unchanged.
4. A separate synthetic benchmark with a known ten-log-point change is recovered exactly.
5. The complete specification grid has no duplicate design cells, and observed-minus-comparison changes reproduce each gap.
6. Repeating the selection rule across every placebo target reproduces the released minima.
7. Resampling a constant series returns its known value.

The synthetic benchmark in the tests evaluates code behavior. It is separate from the observed public-data findings. A passing calculation does not validate causal attribution.

## Figures and Documents

Eight editable TikZ figures were generated from the declared mechanisms and released tables. The plotted apparel path, specification points, donor omissions, and placebo distribution use the same CSV records as the reported calculations. Figure previews and PDF diagrams use Illinois Blue `#13294B` and Illini Orange `#FF5F05`, with labels and line styles supplementing color.

The 45-slide deck and all 22 standalone case-note pages were rendered and visually inspected. The integrated volumes were rebuilt, and their changed contents entries, module additions, case entry, and transition to the glossary were checked. The complete notes have 830 pages; Marketing Dialectics has 273. The new deck has no overfull-box warnings. No overfull-box errors were found in the final notes-build output. Some underfull line-spacing warnings remain without visible clipping or overlap on the inspected pages.

The two original conceptual paintings have exact prompts, hashes, dimensions, descriptions, and locations in the slides' asset records. Neither image is presented as historical or empirical evidence.

`python scripts/check_lecture_code.py` verified 159 matching, syntactically valid Python source blocks across the course, including the two complete programs in this case. The new deck, source, companion, worksheet, and session metadata agree on 45 slides, 170 minutes, the activity at minutes 75–100, and the break at 100–110. The calendar retains fifteen meetings.

## Interpretation

The strongest negative comparison remains accompanied by the positive primary recreation result, the donor omission that reverses the apparel sign, both conditional stability intervals, and the full geographic search diagnostic. The utility records preserve the earlier rate plan and specified connection costs paid by the company. These conditions materially limit causal interpretation.

The case concerns a new xAI facility, outside the earlier paper's four-owner subgroup. Its six-month spending window lies within 2020–2025, while its exact estimates use the November 28, 2026 data vintage. The analysis demonstrates a household-outcome question the earlier study could have considered. It establishes neither that the authors observed and withheld the result nor a causal refutation of their utility-price coefficient.

The [release checks](release_checks.json) record hashes for the public inputs, programs, generated results, figures, and final PDFs.
