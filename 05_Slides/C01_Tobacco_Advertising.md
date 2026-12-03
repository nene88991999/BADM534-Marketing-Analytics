# Tobacco Advertising and Consumer Agency

By Nathan Yang

Historical case. M1–M9. 170 minutes. Alternative class sequence; no additional scheduled meeting.

[PDF](C01_Tobacco_Advertising.pdf) | [LaTeX](C01_Tobacco_Advertising.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Reproduce the historical media association and assess its causal interpretation.
- Connect advertising appeals and institutional records to lung-cancer mortality.
- Defend a Kantian and Scanlonian judgment through explicit premises and alternatives.

## Related Materials

- [Detailed notes](../06_Lecture_Notes/cases/Tobacco_Advertising.md)
- [Notes PDF](../06_Lecture_Notes/Tobacco_Advertising_Case.pdf)
- [Data, images, and complete Python](../03_Data_and_Code/Tobacco_Advertising/README.md)

[Midpoint activity: Independence, Exposure, and Justification](../07_Labs/Tobacco_Advertising/README.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–35 | 1–10 | Decision, history, and close reading |
| 35–75 | 11–21 | Maxims, measurement, company analysis, and design |
| 75–100 | 22–26 | Group activity and cross-examination |
| 100–110 | 26–26 | Break |
| 110–145 | 27–35 | Mortality, prediction, and interpretation |
| 145–170 | 36–45 | Synthetic decisions and moral judgment |

## Slide 1: Tobacco Advertising and Consumer Agency

Marketing Analytics. By Nathan Yang.

## Slide 2: Independence and Dependence

An appeal to independence can promote dependence.

![Cigarette smoke partly obscures the needle of an open compass beside a loose orange ribbon.](assets/tobacco_autonomy.png)

**Image description:** Cigarette smoke partly obscures the needle of an open compass beside a loose orange ribbon.

Advertising can attach a commercial product to the language of independence while dependence narrows later choices. The obscured compass makes that tension visible. Evaluate the historical messages with the archived advertisements and distinguish the appeal from the health consequences. Ask how an attractive presentation can encourage an action whose consequences undermine the value it invokes.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: The Commercial Decision

- Associate a cigarette with independence.
- Predict response and allocate media.
- Ask whether the appeal can be justified to the customer.

The seller can understand a valued ideal accurately and still choose an objectionable means of selling. Commercial response and moral justification answer different questions.

## Slide 4: Three Sources, Three Questions

Campaign attribution requires an additional empirical design.

**Figure description:** Three boxes connect advertising appeals, company objectives, and mortality outcomes, with a separate requirement for exposure and counterfactual evidence.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_evidence.tex)

Images establish the communication, internal records establish commercial measurement, and mortality records establish a population health outcome. None supplies an individual campaign exposure history on its own.

## Slide 5: Equality Before the Campaign

1929 publicity followed the 1920 constitutional change.

**Figure description:** An ordered timeline separates suffrage ratification, emancipation publicity, the 1968 brand launch, and 1981 market analysis.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_history.tex)

Political equality supplies a valuable ideal that advertising can appropriate. Avoid presenting the 1929 publicity as a campaign that secured voting rights. Many women continued to face institutional exclusion after ratification. Sources: (National Archives, 2021; Long, 2022; Office on Smoking and Health, 2001).

## Slide 6: From Companionship to Consumption

![A couple sits together while the woman asks for smoke.](../03_Data_and_Code/Tobacco_Advertising/data/ads/img0516/ad.jpg)

Chesterfield, 1928. Source: SRITA img0516.

The ad makes smoking part of a desired social interaction. Identify what the composition implies without turning that interpretation into a measured effect on viewers.

Source: [SRITA catalog](https://tobacco.stanford.edu/cigarette/img0516/)

## Slide 7: Appearance and Reassurance

![A female portrait appears beside an invitation to substitute smoking for sweets and a throat-reassurance claim.](../03_Data_and_Code/Tobacco_Advertising/data/ads/img0530/ad.jpg)

Lucky Strike, 1929. Source: SRITA img0530.

The appeal combines appearance and bodily reassurance. The question is how those claims shape the reasons a prospective customer considers, given the product’s risks.

Source: [SRITA catalog](https://tobacco.stanford.edu/cigarette/img0530/)

## Slide 8: A Real Injustice, a Product Association

![An earlier scene of women excluded from a male workplace contrasts with a modern woman holding a cigarette.](../03_Data_and_Code/Tobacco_Advertising/data/ads/img10494/ad.jpg)

Virginia Slims, 1974. Source: SRITA img10494.

Opposition to occupational exclusion is justified independently of cigarette consumption. Locate the inferential step by which that opposition becomes a reason to buy the brand.

Source: [SRITA catalog](https://tobacco.stanford.edu/cigarette/img10494/)

## Slide 9: Who Benefits from the Appeal?

![A fictional suppressant of female ambition contrasts with a contemporary woman and the cigarette product.](../03_Data_and_Code/Tobacco_Advertising/data/ads/img0906/ad.jpg)

Virginia Slims, 1982. Source: SRITA img0906.

The historical parody makes the suppression of ambition objectionable. The product is associated with overcoming it. A viewer’s recognition of injustice does not establish that the advertised response promotes her agency.

Source: [SRITA catalog](https://tobacco.stanford.edu/cigarette/img0906/)

## Slide 10: Political Standing and Brand Choice

![A woman joining a town council appears in a contrast between earlier exclusion and modern public participation.](../03_Data_and_Code/Tobacco_Advertising/data/ads/img10470/ad.jpg)

Virginia Slims, 1990. Source: SRITA img10470.

Political authority is presented as part of the brand’s symbolic world. Ask what evidence would show that consumption advances the practical freedom being invoked.

Source: [SRITA catalog](https://tobacco.stanford.edu/cigarette/img10470/)

## Slide 11: Reconstruct the Maxim

- Circumstance: independence is a valued ideal.
- Action: attach that ideal to an addictive product.
- Purpose: expand profitable demand.

This maxim is an analytical reconstruction of the practice, not a quotation of an executive’s private intention. Its justification requires attention to self-direction and foreseeable burdens (Kant, 1785, 4:421, 4:429).

## Slide 12: Keep the Denominators Visible

Brand switching, exposure, and mortality are distinct outcomes.

**Figure description:** Separate boxes define brand sales share, person-level advertising exposure, and standardized mortality.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_denominators.tex)

A gain in cigarette-brand share can reflect switching among existing smokers. Planned pages do not measure unique reach. An age-adjusted death rate is not an observed death count.

## Slide 13: What the Archive Contains

- 36 systematically selected ads; three galleries.
- Ten publication years are unrecorded.
- International examples; no exposure denominator.

Twelve equally spaced gallery positions were selected within each frozen page. Gallery order reflects curation. The sample is suitable for close reading and transparent coding, not an estimate of historical advertising prevalence. Every image remains beside its catalog record.

## Slide 14: Data Reflect Institutional Purposes

The recording process determines what becomes visible.

**Figure description:** Firm records, an ad archive, and death registration each pass through a different institutional selection process.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_artifacts.tex)

The company tracks commercial outcomes; an archive preserves surviving material; health institutions classify causes of death. Reliable computation does not undo those prior choices or exhaust the people’s relevant reasons.

## Slide 15: Preserve the Unresolved Total

| Planned Women’s-Magazine Pages | Pages |
| --- | --- |
| Sum of 18 listed rows | 292 |
| Printed subtotal | 308 |
| Unallocated difference | 16 |

April 1981 plan. Source: (Princiotta, 1981), Table 11.

The all-magazine total is 620. Do not proportionately allocate the missing 16 pages or rewrite the printed subtotal. The gap is an unresolved reconciliation, not evidence of intentional falsification.

## Slide 16: Segmenting Magazine Audiences

![A scatterplot shows magazine profiles and three clusters using aggregate readership characteristics.](../03_Data_and_Code/Tobacco_Advertising/results/figures/readership_segments.png)

20 magazine profiles; standardized age, sex composition, and education.

The unit is the magazine profile. Mean cluster characteristics do not reveal the joint characteristics of an individual reader. The code reports two-, three-, and four-cluster solutions and scaling sensitivity.

Source: [Code and results](../03_Data_and_Code/Tobacco_Advertising/README.md)

## Slide 17: Relative Media Intensity

Compare an area’s allocation with its population share.

$$
I_i=100\frac{\text{media-spending share}_i}{\text{population share}_i}
$$

100 is the national per-person benchmark.

The printed index is used for exact replication because its inputs are rounded. Table 16 concerns the 50 most populated trading areas; spending shares concern 1980, while the outcome date is unspecified.

## Slide 18: The Company’s Association Reproduces

Correlation 0.429; reported value 0.43.

**Figure description:** Fifty trading areas show a positive relationship between media index and brand share, with a fitted descriptive line.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_market.tex)

The estimated slope is 0.008009 and intercept 1.4013, matching the source’s rounded 0.008 and 1.40. This verifies transcription and computation (Princiotta, 1981, Graph 3).

## Slide 19: A Precise Calculation Leaves a Causal Question

- 100 index points correspond to 0.801 share points.
- HC3 slope standard error: 0.00209.
- Existing brand share helped determine spending.

The report explicitly acknowledges endogenous allocation on printed page 20. Leaving out each area gives slopes between 0.00743 and 0.00883. Stability under this check does not identify advertising lift (Princiotta, 1981).

## Slide 20: Demand Helps Determine Exposure

Allocation responds to demand and expected commercial returns.

**Figure description:** Prior demand affects advertising and use; advertising may influence exposure and continued use; brand share feeds later allocation.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_dag.tex)

The graph distinguishes switching, product use, and delayed disease. Conditioning on subsequent use can remove part of the advertising pathway. Existing market share can drive spending even without a causal advertising effect.

## Slide 21: Define the Counterfactual

- Which campaign exposure changes?
- Which people and outcome are compared?
- What alternative advertising regime and horizon apply?

Removing one brand’s campaign while competitors continue differs from removing all cigarette advertising. Geographic placements, readership, cohort histories, and suitable comparison units would be needed. A city-name match is not a trading-area crosswalk.

## Slide 22: Activity: Identify the Inference

![The 1974 workplace contrast is revisited for close reading.](../03_Data_and_Code/Tobacco_Advertising/data/ads/img10494/ad.jpg)

Minutes 75–80: identify the claim, implication, and missing premise.

Groups represent a prospective customer, family member, analyst, or public-health decision maker. Write one sentence describing visible content and another stating the interpretation. Distinguish both from a claim that the ad changed behavior.

Source: [SRITA catalog](https://tobacco.stanford.edu/cigarette/img10494/)

## Slide 23: Activity: Build the Argument

- State one empirical premise.
- State one normative premise.
- Connect them to what the seller ought to do.

Minutes 80–85. Explain why the premise bears on the proposed action. An image can support a reading of the appeal; a duty concerning agency requires a normative argument. Use the worksheet to identify the strongest personal burden.

## Slide 24: Activity: Design the Comparison

- Define exposure and the population at risk.
- Name a credible comparison and time horizon.
- Identify one control that could remove the pathway.

Minutes 85–90. Reject a female–male DiD unless its counterfactual trend is defended. Distinguish an advertising effect on brand share from a mortality effect. Mark missing exposure data explicitly.

## Slide 25: Activity: Give the Strongest Reply

- Adults value freedom of choice.
- Some customers value the product.
- Which feasible alternative preserves their legitimate interests?

Minutes 90–95. Do not answer the strongest reply with a caricature. Consider truthful information, comprehension, and an alternative that avoids making a cigarette a symbol of equality. State whose burden changes under each principle.

## Slide 26: Activity: Deliver a Judgment

- What is established?
- What is reasonably objectionable?
- What evidence would change your conclusion?

Minutes 95–100. Give a concise empirical claim and a separate justified recommendation. The ten-minute break follows this slide. Preserve uncertainty about campaign-attributable deaths without treating it as a complete moral defense.

## Slide 27: The Health Outcome is Lung-Cancer Mortality

U.S. all-race population; age-adjusted deaths per 100,000.

**Figure description:** Female and male mortality curves share a 0–100 scale. Female mortality peaks in 2002 and male mortality in 1990 within the observed series.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_mortality.tex)

The source is national mortality in NCI Table 15.9, not SEER registry incidence. The female series rises and then falls. Both phases remain visible. Rates are standardized to the 2000 U.S. population (National Cancer Institute, 2020).

## Slide 28: A Delayed and Substantial Burden

| Female Mortality | Deaths per 100,000 |
| --- | --- |
| 1980 | 24.13 |
| 2002 peak | 41.60 |
| 2017 | 30.64 |

72.4% increase from 1980 to the observed peak; decline afterward.

The percentages describe changes in an age-adjusted rate. They are not changes in a campaign-attributable death count. Lung cancer has multiple causes; broader health research establishes smoking as a cause (National Cancer Institute, 2020; Office on Smoking and Health, 2001).

## Slide 29: Commercial and Health Horizons Differ

A death-year rate combines many birth cohorts and exposure histories.

**Figure description:** Campaign contact precedes accumulated exposure and later disease. The diagram labels an unspecified latency L rather than estimating one.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_latency.tex)

Selecting the lag with the largest correlation would tune the narrative to the outcome. Age adjustment holds an age standard fixed but does not align lifetime exposures or identify a campaign’s contribution.

## Slide 30: Connect the Evidence Without Inventing Deaths

- Ads document the persuasive appeal.
- Established research connects tobacco use to disease.
- Campaign-specific mortality requires a further design.

The broader evidence links advertising and promotion to increased tobacco use (National Cancer Institute, 2008). The case documents a serious health burden and an objectionable mechanism while leaving a particular campaign’s death count unestimated.

## Slide 31: Predicting Brand Share

| Held-Out Model | MAE, Share Points |
| --- | --- |
| Training-mean baseline | 0.508 |
| Ridge: media index and population | 0.475 |

Hold out each trading-area code-prefix group.

Standardization occurs inside each training fold. A modest improvement concerns prediction of historical brand share. It supplies no finding about informed consent, moral worth, or transport to a later market.

## Slide 32: An Interval Has Conditions

- 30 training, 10 calibration, 10 test areas.
- Calibration radius: 0.971 share points.
- Nominal coverage requires exchangeability.

The ninth of ten sorted residual scores calibrates the nominal 80% interval. Nine of ten held-out outcomes are covered in this split. The purposive historical sample does not establish a future-market coverage guarantee.

## Slide 33: What the Selected Images Emphasize

![Counts of six visible appeal categories are shown on a common 0–36 scale.](../03_Data_and_Code/Tobacco_Advertising/results/figures/ad_appeals.png)

Nonexclusive codes; denominator = 36 selected ads.

The initial coding is AI-assisted and lacks an independent second coder. Autonomy appeal appears in 13 ads; appearance in 23; health warnings in 15. These are codebook-dependent corpus summaries, not exposure or persuasion estimates.

Source: [Code and results](../03_Data_and_Code/Tobacco_Advertising/README.md)

## Slide 34: Boilerplate Can Determine the Cluster

- TF–IDF uses short headline excerpts.
- Removing the progress slogan leaves nine empty excerpts.
- Three-cluster agreement falls to ARI = 0.222.

The sensitivity checks whether clusters represent repeated copy. Visual descriptions and interpretive course labels are excluded from the features. A lexical partition is not a psychological mechanism.

## Slide 35: A Qualitative Claim Needs a Traceable Basis

- Point to the visible feature.
- Give an alternative interpretation.
- Preserve disagreement and inspect company context.

Independent coding and transparent interpretation strengthen research. An image is evidence of communication, while effects on viewers require another observation. Documentary and content methods complement behavioral evidence (National Cancer Institute, 2008, ch. 1).

## Slide 36: A Synthetic Choice Task

Cessation-support profiles vary fee, human support, and ease of exit.

$$
V=-0.08p+0.7h+1.0e,\qquad P=\frac{e^V}{1+e^V}
$$

Eight profiles; specified utilities, no historical estimates.

The outside option has utility zero. Fees are monthly dollars; h and e are binary attributes. A real conjoint would need randomized profiles and respondent data. The synthetic task evaluates a protective service.

## Slide 37: Retention Can Reward Dependence

![Firm present value increases with the conditional annual continuation probability.](../03_Data_and_Code/Tobacco_Advertising/results/figures/synthetic_retention.png)

Synthetic: USD 100 annual contribution, 5% discount, ten years.

Values rise from USD 132.84 at continuation 0.60 to USD 600.81 at 0.95. Continuation can reflect satisfaction, dependence, or barriers. The financial calculation does not distinguish these mechanisms or justify them.

Source: [Code and results](../03_Data_and_Code/Tobacco_Advertising/README.md)

## Slide 38: Nonrejection Can Accompany a Real Effect

- Synthetic comprehension effect: 10 percentage points.
- Realized estimate: 6.25 points.
- 95% interval: −0.53 to 13.03 points.

Eight hundred simulated people are randomized equally between probabilities 0.55 and 0.65. The fixed-seed draw does not reject zero conventionally even though the generating effect is positive. This is a synthetic protective-message experiment.

## Slide 39: Plan for a Meaningful Effect

| People per Arm | Approximate Power |
| --- | --- |
| 100 | 0.111 |
| 400 | 0.299 |
| 1,600 | 0.817 |

Synthetic: 55% versus 60%; two-sided 5% threshold.

Prospective power is computed for a prespecified five-point effect. It is not observed power calculated from the realized estimate. These assumptions concern comprehension of protective information.

## Slide 40: Parallel Trends is Substantive

Synthetic change in comprehension:

$$
(0.59-0.50)-(0.42-0.40)=0.07=0.04+0.03
$$

Four-point treatment effect plus three-point untreated trend difference.

More precision would not remove the three-point bias. A female–male mortality comparison requires an equally substantive counterfactual justification. The synthetic example identifies the imposed source of bias.

## Slide 41: Choose Who Receives Protection

| Synthetic Allocation | Expected Additional People |
| --- | --- |
| Maximize comprehension total | 385 |
| Add underserved-access minimum | 376 |

USD 20,000 budget; explicit capacities and hypothetical responses.

The access minimum is USD 16,000 in clinics and libraries. Constant returns and nonoverlap are imposed. A lower total does not settle whether the access requirement is unreasonable; people have reasons concerning exclusion that the total omits.

## Slide 42: From Evidence to a Justified Principle

State the premise, personal objection, strongest reply, and alternative.

**Figure description:** A reasoning diagram connects empirical and normative premises to objections, replies, and a revisable judgment.

[Editable TikZ](../06_Lecture_Notes/figures/M09_tobacco_reasons.tex)

A Scanlonian comparison evaluates principles through personal reasons (Scanlon, 1998, ch. 5). Serious health and agency burdens are not answered by the fact that a model accurately predicts purchases.

## Slide 43: Take the Freedom Objection Seriously

- Respect a person’s authority to choose.
- Examine how the appeal shapes her reasons.
- Compare truthful information with identity-based pressure.

The case criticizes a commercial appropriation of equality. It does not blame women’s emancipation or deny women’s capacity for judgment. The strongest objection concerns a seller using that valued ideal to promote a harmful, dependence-producing product.

## Slide 44: Costs Beyond the Sale

Health consequences unfold over decades and extend to families.

![Smoke drifts from a spent cigarette toward paired branching forms above two empty cups.](assets/tobacco_delayed_harm.png)

**Image description:** Smoke drifts from a spent cigarette toward paired branching forms above two empty cups.

Lung-cancer mortality concerns deaths occurring long after exposure and burdens borne by families as well as purchasers. The empty cups suggest relationships affected by illness, while the branching forms evoke lungs. Interpret the historical mortality series with its population, latency, and competing explanations. The painting supplies no quantitative attribution or anatomical account.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 45: What the Firm Ought to Do

- Avoid presenting cigarette consumption as a route to equality.
- Offer truthful, comprehensible information about consequences.
- Evaluate the practice through the reasons of affected people.

The recommendation follows the argument about appropriation, dependence, and serious health burdens. Campaign-specific mortality remains an empirical question. That uncertainty does not make commercial effectiveness a sufficient moral defense.
