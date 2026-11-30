# Advertising Annotation Codebook

The unit is one selected advertisement. Binary codes are nonexclusive. A zero records absence of the specified visible feature under this codebook, not proof that a viewer could never interpret it that way. Text and imagery are considered together. Codes describe the communication, not its measured effect on a viewer.

| Field | Code 1 When | Boundary |
| --- | --- | --- |
| `autonomy_appeal` | Copy or composition explicitly invokes independence, progress, self-direction, or authority over one's choices | A fashionable woman alone is insufficient |
| `historical_subordination_contrast` | A depicted earlier constraint on women contrasts with a modern woman's position | Historical-looking clothes alone are insufficient |
| `appearance_appeal` | Beauty, fashion, weight, or glamour is central to the product association | Presence of a woman alone is insufficient |
| `social_belonging` | Romance, companionship, group membership, or solidarity helps sell the cigarette | A lone portrait without a social claim is insufficient |
| `health_reassurance` | Copy reassures about safety, irritation, mildness, lips, throat, or physical comfort | This broad code includes symptom reassurance; it does not mean every claim explicitly promises disease prevention |
| `visible_warning` | A health warning is legible somewhere in the saved image, including a pictured pack | Visibility does not establish prominence, comprehension, or informed consent |

`headline_excerpt` contains a short selected phrase. It is not complete OCR. `visual_description` is an analyst description, not original ad text. `language` records the main visible language, not the country of exposure. Unrecorded years remain missing in the derived data.

Review `img0541` for the difference between an instruction to compare brands and a substantive expansion of a person's options. Review `img10494`, `img0906`, and `img10470` for historical subordination contrasts. Review `img45413` for a warning on the pack that is easy to miss in a thumbnail. Review `img0554` before deciding whether bodily-comfort claims belong in a narrower health-reassurance definition.

For a second coding pass, copy `data/ad_annotations.csv`, hide the initial code columns, write a rationale for disputed images, and preserve disagreements before reconciliation. Report both raw agreement and an appropriate chance-adjusted measure only after collecting independent codes. Agreement between two prompts from one model is not independent human validation.

The text-clustering pipeline uses only headline excerpts. It excludes visual descriptions and course labels to avoid placing the analyst's conclusions into the features. The repeated progress slogan is removed in a declared sensitivity analysis. Cluster membership describes lexical similarity; it does not identify persuasion, consumer consent, or moral permissibility.
