# Subscription Fees and the Next Purchase

A retailer can remind members of a prepaid fee to encourage spending. The decision depends on whether the next purchase advances their current purposes. The fee is irrecoverable in both alternatives; current discounts and service benefits still matter.

## Inputs and Comparison

The program uses 100 synthetic customers in four equally sized groups. Their current values for one purchase are USD 18, 22, 28, and 35. All have paid an irrecoverable USD 40 fee. The purchase costs USD 25 after membership benefits, and marginal cost is USD 20. Values incorporate other prospective benefits and burdens.

The benchmark purchases when current value covers the net price. The salience rule adds an imposed USD 10 pressure term to that choice score while holding current value fixed. This behavioral assumption produces the conflict; the calculation estimates neither an actual salience effect nor harm in the published study. Chosen commitment benefits or information that changes current value require a different comparison.

## Run and Results

```sh
python3 03_Data_and_Code/Sunk_Cost_Salience/sunk_cost_salience.py
```

Python 3's standard library is sufficient. Paths resolve relative to the script; no seed or external data are needed. `results/` contains both group-level CSVs and `comparison.json`.

| Outcome | Prospective Value | Fee Salience | Change |
| --- | ---: | ---: | ---: |
| Buyers, out of 100 | 50 | 100 | 50 |
| Spending, USD | 1,250 | 2,500 | 1,250 |
| Contribution, USD | 250 | 500 | 250 |
| Customer surplus, USD | 325 | 75 | −250 |
| Buyers with negative current surplus | 0 | 50 | 50 |

Independent assertions check cancellation of the past fee, buyer counts, and group sums. These checks verify the imposed comparison. They supply no empirical validation of the choice rule.

## Source and Interpretation

The motivating recommendation is to make the prepaid fee salient to encourage purchases (Iyengar, Park, and Yu, 2022, p. 1116), [published paper](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/00222437221080163.pdf). The source studies membership adoption using observational comparisons; it does not randomize the salience message modeled here. Original source files remain in the local resource collection and are excluded from Git.

[M9 §9.7.1](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#971-paid-commitment-and-the-next-purchase) develops the evidence and Kantian argument. [Practice](../../07_Labs/Philosophical_Arguments/README.md#subscription-fees-and-the-authority-to-reconsider) asks whether the maxim respects the customer's authority to reconsider and compares a truthful statement of remaining benefits.
