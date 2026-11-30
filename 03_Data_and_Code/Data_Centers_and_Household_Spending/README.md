# Data Centers and Household Budgets

By Nathan Yang

The third course case investigates whether the arrival of Colossus in Memphis coincided with reduced discretionary spending by Shelby County residents. It uses frozen public Affinity Solutions spending indexes released by Opportunity Insights, a documented comparison plan, and public institutional records. The findings identify a fragile apparel-spending decline; they do not establish that data-center entry caused household harm.

## Findings

The most negative of 54 specified discretionary comparisons is an apparel gap of **−3.01%** for November 2024–April 2025 under the synthetic comparison. The corresponding twelve-month gap is **−2.54%**. The primary recreation comparison is **+13.80%**, and accommodation and food services is **+2.93%**. Five of the 54 discretionary comparisons are negative. Removing Cleveland from the synthetic comparison changes the twelve-month apparel estimate to **+1.89%**; removing Jacksonville changes it to **−5.04%**.

These are relative changes in nominal card-spending indexes, not dollars lost per household or causal welfare effects. The method retains every specified comparison and ranks the negative results explicitly. Forty-four of fifty comparison areas produce an equally or more negative minimum when subjected to the same specification search. That diagnostic supplies no randomization p-value because the areas were not randomly assigned.

The ethical and scientific standard concerns how the evidence is produced and communicated. The public-data case makes the household outcome explicit, exposes design choices, includes contrary findings, and links conclusions to the institution that would transmit the cost. Its transparent procedures do not make its causal identification stronger than an independently validated utility study.

## Materials

The case also supplies a household-outcome analysis the earlier utility-price study could have considered. The six-month apparel window falls within 2020–2025; the frozen public-data vintage is November 28, 2026. It challenges the sufficiency of the chosen outcome for broad household reassurance. It does not show that the earlier authors observed and withheld this result.

- [Detailed notes](../../06_Lecture_Notes/cases/Data_Centers_and_Household_Budgets.md) and [notes PDF](../../06_Lecture_Notes/Data_Centers_and_Household_Budgets_Case.pdf).
- [45-slide deck](../../05_Slides/C03_Data_Centers_and_Household_Budgets.pdf) and [complete slide companion](../../05_Slides/C03_Data_Centers_and_Household_Budgets.md).
- [Analysis plan](PROTOCOL.md), [data dictionary](DATA_DICTIONARY.md), [source manifest](source_manifest.json), and [source guide](../../01_Resources/58_Data_Centers_and_Household_Spending/README.md).
- [Results](results/README.md), [verification](VERIFICATION.md), and [midpoint activity](../../07_Labs/Data_Centers_and_Household_Budgets/README.md).

## Reproduce the Analysis

Use Python 3.13.5, the version used for verification. From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python study.py
python -m unittest discover -s . -p test_study.py -v
python sync_notes.py
```

The three frozen CSV inputs are included. `python study.py --download` retrieves the same files from a pinned public commit and verifies SHA-256 checksums before analysis. The ordinary run requires no account, API key, private data, or network connection. It regenerates the CSV tables, JSON summary, and three figures in `results/`. The notes include the complete analysis and test programs.

`sync_notes.py` copies the full programs and generated analytical figures into the notes' source and preserves their captions. Build the PDFs with the repository's `06_Lecture_Notes/build_notes.py` and `05_Slides/build_household_case.py`; see their command-line help. TeX, Pandoc, and Poppler are presentation dependencies, separate from the statistical environment.

## Public Data and Attribution

Spending data provider: **Affinity Solutions**. Public release: **Opportunity Insights Economic Tracker**, commit `f624a1d3eb7a0a30a12e07b0d8b12922ca352438`. Cite the [tracker](https://tracktherecovery.org) and its [accompanying paper](https://opportunityinsights.org/wp-content/uploads/2020/05/tracker_paper.pdf) (Chetty et al., 2020). The upstream [reuse instructions](https://github.com/OpportunityInsights/EconomicTracker/blob/f624a1d3eb7a0a30a12e07b0d8b12922ca352438/README.md) permit use with provider attribution and these links. Access to the public aggregates does not grant access to the underlying transactions.

The sample has residence-based city-area indexes, represented by a county in Memphis. No identifiable consumer data or actual household billing panel is included. Source documents remain linked; the original analysis code and figures are maintained here. The two existing resource catalogs are unchanged by this case-specific source manifest.
