# Data Dictionary

All money is USD. Rates labeled `percent` use 0–100 units. UTC timestamps correspond to November 29, 2026 in America/Chicago.

## Menu Snapshot

`data/observed/menu_snapshot.json` contains collection context and 30 `records`. The key is `restaurant_id`; `rank` is the observed listing order. Each record stores its source URL, observation time, name, displayed rating, displayed rating-count string, delivery fee, service percentage, service cap, fee-waiver threshold, and availability status. Rating counts such as `1.1k` remain rounded strings. They are not exact customer counts or sampling weights.

`status=closed` has null fee fields. Null means unobserved. `status=fees_displayed` means the menu header displayed the fee schedule; it does not certify every checkout condition or legal compliance. `fee_quote` preserves the short displayed schedule. All observations used the same public library delivery address, logged-out nonmember state, and immediate delivery setting.

## Bag Snapshot

`data/observed/bag_snapshot.json` records quantities 1, 4, and 5 of Vegetable Egg Roll at Silver Spoon Thai Restaurant. This pilot restaurant is outside the 30-menu sample. Unit price is USD 10.49. `subtotal`, `delivery_fee`, and `service_fee` are displayed amounts. `displayed_waived_*` stores crossed-out comparison amounts separately from charged fees. `tax`, `tip`, and `checkout_total` are null because final checkout was not reached. The code calculates `computed_pretax_pretip_amount` from food plus charged fees, without calling it a checkout total.

## Historical and Text Records

`data/transcribed/palenque_example.json` records the complaint's Figure 5 amounts and paragraph 47 comparison. The screenshot capture date is unknown; the filing date is known. `evidence_units.json` identifies 14 purposefully selected complaint paragraphs and their original teaching codes. The raw JSON extracts retain source URLs, page numbers, and extracted text. OCR may be imperfect and images are omitted.

## Generated Outputs

`results/data/menus.csv` preserves every sampled menu. `service_rates.csv` states its denominator. `menu_clusters.csv` assigns a descriptive three-cluster grouping to 29 available menus using standardized delivery fee and service percentage. `cluster_sensitivity.csv` compares two, three, and four clusters.

`evidence_paragraphs.csv` contains extracted source text and teaching codes. Cluster labels and retrieval scores describe this selected corpus. They do not estimate the prevalence of a practice among customers or companies.

Every file in `results/synthetic/` is generated from specified assumptions. Experimental participants are independent simulated units. `delayed=1` assigns late fee disclosure; `completed` and `understood_total` are binary outcomes recorded for every assigned participant. Effects are percentage points. Choice probabilities, lifetime values, and adaptive allocations are conditional model outputs. No synthetic record represents an actual person.
