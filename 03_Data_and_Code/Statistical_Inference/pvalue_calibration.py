"""Conditional p-value evidence bounds; hypothetical inputs, standard library."""
import csv
import json
from math import e, isfinite, log, sqrt
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "results"


def calibration(p, prior):
    """SBB bound under M6 Assumption m6-pvalue-calibration, for 0 < p < 1/e."""
    if not isfinite(p) or not 0 < p < 1 / e:
        raise ValueError("Require a finite p-value strictly between 0 and 1/e")
    if not isfinite(prior) or not 0 <= prior <= 1:
        raise ValueError("Require a finite prior probability in [0, 1]")
    b = -e * p * log(p)
    ceiling = prior / (prior + (1 - prior) * b)
    root = sqrt(b)
    return {
        "p_value": p, "prior_nonzero": prior, "bf10_upper": 1 / b,
        "posterior_nonzero_upper": ceiling,
        "increase_upper_pp": 100 * (ceiling - prior),
        "max_increase_pp": 100 * (1 - root) / (1 + root),
        "maximizing_prior": root / (1 + root),
    }


def main():
    p_values = [0.10, 0.05, 0.03, 0.01, 0.001]
    priors = [0.20, 0.50, 0.90]
    rows = [calibration(p, q) for p in p_values for q in priors]
    OUTPUT.mkdir(exist_ok=True)
    with (OUTPUT / "pvalue_calibration.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    setup = {
        "data_status": "Hypothetical p-values and priors; no fitted experiment",
        "p_values": p_values, "prior_nonzero_probabilities": priors,
        "null": "Effect exactly zero", "alternative": "Effect nonzero",
        "conditioning": "Observed p-value, not unrestricted full-data evidence",
        "requirements": [
            "Continuous P is uniform under the null",
            "Y=-log(P) has a nonincreasing hazard under the predictive alternative",
            "Model and prior are specified before observing the result",
        ],
        "interpretation": "Upper bounds, not posterior estimates or harm bounds",
        "reference": "Sellke, Bayarri, and Berger (2001), section 3.1.3",
    }
    (OUTPUT / "pvalue_calibration.json").write_text(
        json.dumps(setup, indent=2) + "\n"
    )
    print(f"Wrote {len(rows)} conditional calibration comparisons.")


if __name__ == "__main__":
    main()
