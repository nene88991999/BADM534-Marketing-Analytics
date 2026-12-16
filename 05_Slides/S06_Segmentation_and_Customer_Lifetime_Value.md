# Segmentation and Customer Lifetime Value

By Nathan Yang

Session 06. M4. 170 minutes.

[PDF](S06_Segmentation_and_Customer_Lifetime_Value.pdf) | [LaTeX](S06_Segmentation_and_Customer_Lifetime_Value.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Define similarity, evaluate segment stability, and compare clustering cost and final labels.
- Calculate lifetime value with consistent timing and explicit retention events.
- Distinguish integrated response estimates, pooling, and evidence about consumer burdens.
- Compare current purchase value with pressure to justify an irrecoverable subscription fee.

## Related Materials

- [M4. Product Preferences, Customer Segments, and Lifetime Value](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)
- [Heterogeneity and Consumer Protection](../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md)
- [Subscription Fees and the Next Purchase](../03_Data_and_Code/Sunk_Cost_Salience/README.md)
- [Clustering Optimization and Customer Segments](../03_Data_and_Code/Clustering_Optimization/README.md)
- [Metrics, Statistical Rigor, and Consumer Harm](../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md)
- [Optional Metrics and Missed-Harm Exercise](../07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md)

[Midpoint activity: A Reminder About a Fee Already Paid](activities/S06.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Reminder About a Fee Already Paid |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Segmentation and Customer Lifetime Value

Marketing Analytics. By Nathan Yang.

## Slide 2: Useful Groups and Individual Differences

Useful segments can still contain important individual differences.

![A gardener observes several groves under different soil and sunlight.](assets/distinct_groves.png)

**Image description:** A gardener observes several groves under different soil and sunlight.

Grouping can inform a decision while leaving meaningful differences within each group. The groves suggest variation in circumstances as well as shared features. Customer segments depend on chosen variables and a purpose. Ask which individual differences the grouping conceals and how customers can express goals the classification misses.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Retention-Support Decision

- A service team can support only some customers.
- High baseline value and responsiveness to support are separate quantities.
- Segments should correspond to feasible service decisions.

A segment with high predicted value may have little incremental response to outreach. The support decision needs the change in future contribution caused by the action, net of its costs.

Source: M4, Section 4.9, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 4: Customer Features at a Common Date

- Recency is time since the last eligible event.
- Frequency counts events in a fixed window.
- Monetary value uses sales or contribution over that window.

Customers with unequal exposure histories can appear different because of observation time. The feature definition must specify eligibility and whether returns affect sales or transaction counts.

Source: M4, Section 4.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 5: K-Means and Similarity

Choose $K$ centers for transformed customer features $z_i$.

$$
\min_{\mu,c}\sum_i\left\|z_i-\mu_{c(i)}\right\|^2
$$

Scaling the features changes the distance and can change the segments.

K-means minimizes within-cluster squared Euclidean distance. A standardized feature receives a different implicit weight from the raw variable. The transformation is a substantive choice.

Source: M4, Section 4.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 6: Units Change the Nearest Customer

Synthetic customers have unchanged spending and frequency records.

**Figure description:** Changing spending from dollars to hundreds of dollars reverses which customer is nearest to A. Frequency then receives more relative weight.

[Editable TikZ](../06_Lecture_Notes/figures/M04_scaling.tex)

Compare A=(100,1), B=(110,9), and C=(200,1), then change only the unit used to express spending. The resulting change in distance shows why a numerical representation embeds a weighting of customer attributes. The appropriate weighting depends on the service decision.

Source: M4, Section 4.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 7: Evaluating a Segmentation

- Inspect segment size, profile, and actionable differences.
- Compare stability across seeds, samples, and periods.
- Evaluate outcomes that did not mechanically define the clusters.

Within-cluster dispersion declines as K rises. A high-spending cluster will have high spending by construction when spending is an input. Later outcomes provide a more informative descriptive check.

Source: M4, Section 4.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 8: Similarity of Positive Mechanisms

For each paper, collect the mechanisms coded as present in a set $A_i$.

$$
d_J(i,j)=1-\frac{|A_i\cap A_j|}{|A_i\cup A_j|}
$$

Jaccard distance ignores shared absences. Average linkage compares these distances.

Compare 48 retrieved papers with potential dual use or a reported choice concern using twelve binary codes, including social cues, emotion, disclosure, defaults, and exit friction. A zero means that a mechanism was not coded from reviewed evidence, so papers with missing reviews are excluded from the comparison. This distinction keeps unreviewed papers from appearing similar merely because evidence has not yet been assessed. M4 §4.17 provides the complete program.

Source: ../03_Data_and_Code/Consumer_Agency_Literature/README.md

## Slide 9: Social Influence is the Largest Cluster

Marketing journal review, 2023–2026: cluster coded mechanisms that could threaten consumer agency.

48 retrieved potential-risk reviews. Four clusters selected from K=2 through K=8.

**Figure description:** Social influence contains 19 papers, emotion and identity 15, disclosure/framing/defaults eight, and attention/search/control six. The horizontal scale runs from zero to the full sample of 48.

[Editable TikZ](../06_Lecture_Notes/figures/M04_agency_clusters.tex)

The largest cluster contains 39.6% of the sample. Emotion/identity is the most common overlapping feature at 21 of 48, so feature and cluster rankings differ. Almost all papers in this analysis are coded for inferred dual use. Counts do not measure market prevalence or author intent.

Source: ../03_Data_and_Code/Consumer_Agency_Literature/README.md

## Slide 10: The Coding Changes the Conclusion

- Median subsample agreement: adjusted Rand index 0.794.
- Changing one feature per paper lowers median agreement to 0.250.
- The broader abstract-based sample selects eight clusters.

Subsamples contain 80% of the primary papers and hold K=4 fixed across 200 repetitions. One-bit changes are an imposed sensitivity exercise, retaining a positive feature per paper. These are conditional stability results, not confidence intervals for population harm. The broader 84-paper risk sample is purposefully selected and chooses the upper K boundary.

Source: ../03_Data_and_Code/Consumer_Agency_Literature/README.md

## Slide 11: mHealth Segments Use Earlier Histories

Eligible users have at least 30 observed days before July 1.

**Figure description:** Earlier logging frequency and recorded breadth distinguish clusters. Later logging does not enter the clustering inputs.

[Editable TikZ](../06_Lecture_Notes/figures/M04_mhealth_segments.tex)

The representation uses first-half logging fraction, mean category breadth, and mean calorie-share variety. K=3 is imposed for the comparison. The scaler and centers use only the earlier window.

Source: M4, Section 4.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 12: Later Logging by Earlier Segment

| Segment | Users | Prior Fraction | Later Fraction |
| --- | --- | --- | --- |
| 1 | 126 | 0.426 | 0.338 |
| 2 | 90 | 0.759 | 0.594 |
| 3 | 115 | 0.870 | 0.654 |

mHealth denominators use 182 earlier and 184 later calendar days.

Later absence contributes zero observed days for eligible users. The figures describe persistence in recorded activity. They are not contractual retention rates or effects of a service intervention.

Source: M4, Section 4.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 13: A Gap and a Cancellation Have Different Meanings

Inactivity can precede either return or confirmed exit.

**Figure description:** A period without observed activity branches into later activity and confirmed cancellation. The two outcomes remain distinct.

[Editable TikZ](figures/S06_retention.tex)

Logging gaps in mHealth describe recorded participation. A contractual cancellation is an explicit event. Selecting one definition changes the retention curve, the forecast target, and the meaning of lifetime value.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 14: Cancellation and a Logging Gap

- A subscription may record cancellation directly.
- A 30-day logging gap is an operational activity event.
- Observation can end before a defined event occurs.

Right censoring preserves the distinction between no observed event by the end of follow-up and an event at the last observation. A logging gap is not proof of permanent departure or paid cancellation.

Source: M4, Section 4.13, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 15: The Event Definition Changes Survival

mHealth time-to-gap analysis uses a stated gap definition and observation horizon.

**Figure description:** Survival tracks time until a defined logging gap. The risk set and right censoring determine which histories contribute at each time.

[Editable TikZ](../06_Lecture_Notes/figures/M04_logging_survival.tex)

Changing the gap length changes the event being measured. Survival of recorded activity should remain separate from contractual renewal in financial calculations.

Source: M4, Section 4.13, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 16: Endpoint and Continuous Retention

- Endpoint retention allows customers to leave and return.
- Continuous retention requires uninterrupted presence.
- Acquisition can include first entry, return, or switching.

A starting-provider cohort is fixed at the initial period. The same-provider, other-provider-only, and no-paid-provider states distinguish platform retention from category participation. Multiple providers require explicit overlap handling.

Source: M4, Section 4.14, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 17: Lifetime Value and Payment Timing

Value future contribution conditional on remaining active.

$$
\operatorname{CLV}=\sum_{t=1}^{T}\frac{\Pr(\text{active at }t)m_t}{(1+d)^t}-a
$$

The period for margin $m_t$, discounting $d$, and retention must agree.

The acquisition cost a occurs at time zero. This convention excludes immediate contribution. If a current-period contribution is included, it must be added explicitly.

Source: M4, Section 4.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 18: A Stationary Subscription

Suppose monthly retention is $r$ and monthly contribution is $m$.

$$
\operatorname{CLV}=\frac{mr}{1+d-r}-a
$$

With $m=60$, $d=0.01$, $a=50$, and $r=0.80$, CLV is 178.57 dollars.

The formula assumes constant retention and conditional margin and an infinite horizon, with the first payment one month later. It follows from a convergent geometric series.

Source: M4, Section 4.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 19: Retention Has Nonlinear Value

Synthetic stationary model. Monthly margin, discounting, and acquisition cost stay fixed.

**Figure description:** CLV rises increasingly rapidly with retention. Increasing monthly retention from 0.80 to 0.90 raises value from about 178.57 to 440.91 dollars.

[Editable TikZ](../06_Lecture_Notes/figures/M04_clv.tex)

The high-retention region places more weight on distant contributions. Uncertainty about the persistence of retention and margins can dominate the valuation.

Source: M4, Section 4.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 20: The Fee is Paid Under Either Choice

A member deciding whether to buy again compares current benefits with the net price.

$$
\Delta u=(v-p-F)-(-F)=v-p
$$

The irrecoverable fee F cancels. Discounts and other prospective benefits remain relevant.

Here v is current purchase value, p is the price after membership benefits, and F is the past fee, all in dollars. Current value incorporates other benefits and burdens. A reminder can convey useful information about remaining benefits or instead encourage spending to justify the fee. Deliberately chosen commitment benefits would change current value and require a different comparison.

Source: M9 §§9.7.1–9.7.3; (Iyengar, Park, and Yu, 2022), p. 1116. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/00222437221080163.pdf

## Slide 21: More Spending Can Reduce Current Customer Value

| Outcome | Prospective Value | Fee Salience |
| --- | --- | --- |
| Buyers, out of 100 | 50 | 100 |
| Spending (USD) | 1,250 | 2,500 |
| Contribution (USD) | 250 | 500 |
| Customer surplus (USD) | 325 | 75 |
| Negative-surplus buyers | 0 | 50 |

Synthetic comparison: salience changes the choice score while current value stays fixed.

Four groups contain 25 customers each, with current values of USD 18, 22, 28, and 35. The price after benefits is USD 25 and marginal cost is USD 20. Each has paid an irrecoverable USD 40 fee. The salience rule adds an imposed USD 10 pressure term to the purchase score without adding value. The extra buyers lose USD 7 or USD 3 each. The arithmetic demonstrates the consequence of that assumption; it estimates no salience effect or welfare loss in the published study. Complete Python and independent group checks appear in M9 §9.7.2.

Source: M4 §4.15 and M9 §9.7.2. ../03_Data_and_Code/Sunk_Cost_Salience/README.md

## Slide 22: A Reminder About a Fee Already Paid

- A subscription retailer proposes reminding members of a prepaid fee to increase purchases. The reminder can make past expenditure salient even when the next purchase provides little current value.
- Ought the firm send this reminder? Compare it with a message about current benefits.
- Discuss in a small group and give one reason for your initial judgment.

A subscription retailer proposes reminding members of a prepaid fee to increase purchases. The reminder can make past expenditure salient even when the next purchase provides little current value.

Source: [Midpoint activity](activities/S06.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 23: Evidence for the Comparison

- The fee is already paid under either current choice.
- The next purchase has its own benefits and costs.
- Retained revenue does not identify the customer’s reason to buy.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S06.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 24: A Defensible Group Response

- State a principle permitting the proposed reminder.
- Describe the member’s strongest reasonable objection.
- Design a feasible alternative communication.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S06.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 25: The Strongest Challenge

- Would the message help evaluate prospective benefits?
- Could the same commercial gain arise through pressure to recover a sunk cost?
- Which evidence would distinguish those mechanisms?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S06.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 26: Reasons for the Revised Decision

- Separate prospective benefits from the sunk payment.
- Explain the purpose and wording of the communication.
- A useful alternative informs the present choice and preserves refusal.

The philosophical objection concerns the means used to influence a current choice. A reminder that clarifies available benefits differs from a message designed to make an irrecoverable payment dictate further spending. Evaluate the particular message and its evidence rather than inferring harm from every reminder.

Source: [Midpoint activity](activities/S06.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 27: A Payment Already Made

A payment already made does not increase the value of the next purchase.

![A traveler with a prepaid ferry token considers a boat and an open path to another destination.](assets/prepaid_ferry.png)

**Image description:** A traveler with a prepaid ferry token considers a boat and an open path to another destination.

A sunk payment is common to the current alternatives. Its salience can alter behavior without increasing the value of the next purchase.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Cluster Mass Changes the Update

Earlier count 10, mean 2; current count 2, mean 7. Weight each batch by one-half.

$$
\mu_{\mathrm{new}}=\frac{0.5(10)(2)+0.5(2)(7)}{0.5(10)+0.5(2)}=\frac{17}{6}
$$

Weighting the two means equally would give 4.5. e-means carries sums and counts.

In the synthetic scalar example, weighted mass determines how much each batch contributes to the updated cluster center. The complete e-means algorithm adds a cooling schedule and rules for unused clusters, so this calculation isolates one part of its operation. Batch order in shuffled static data also differs from calendar recency. Choosing a useful customer intervention requires a link from the resulting groups to customer outcomes beyond the fixed squared-distance objective.

Source: M4, Section 4.18. ../03_Data_and_Code/Clustering_Optimization/README.md https://arxiv.org/abs/2611.09501v1

## Slide 29: Final Centers Can Change Customer Labels

Recompute assignments before forming segment profiles.

**Figure description:** Four fixed scalar points are 0, 4, 5, and 10. Final centers 2 and 7.5 imply a boundary at 4.75. Point 5 changes from a blue circle in group A to an orange square in group B. With one of four labels changed, mean squared distance falls from 5.8125 to 5.125.

[Editable TikZ](../06_Lecture_Notes/figures/M04_centroid_assignments.tex)

Saved labels can reflect earlier center locations. The constructed comparison holds all points and final centers fixed. Faiss e-means returns training-pass labels; a new assignment is necessary for a profile consistent with final centers. The exact fractions and denominator are reproduced by centroid_checks.py.

Source: M4, Section 4.19. ../03_Data_and_Code/Clustering_Optimization/README.md

## Slide 30: Lower Error Has a Computational Cost

Common data, initial centers, and final scorer; method-specific budget caps.

**Figure description:** Median fitting milliseconds on the horizontal axis and held-out mean squared distance on the vertical axis compare Lloyd, MiniBatch, and CPU e-means. Points summarize three seeds for caps 2, 5, and 10. e-means attains lower error and takes longer than Lloyd at each corresponding cap. Shared final evaluation time is reported separately in the notes.

[Editable TikZ](../06_Lecture_Notes/figures/M04_clustering_cost.tex)

The reference run uses 50,000 training and 10,000 test vectors, 32 coordinates, 64 centers, one numerical thread, and training-only scaling. Caps denote different iterations or epochs and do not imply equal arithmetic work. Scikit-learn 1.6.1 and Faiss 1.16.0 supply the implementations. Times are short, machine-specific measurements. This is an original synthetic CPU comparison; no published GPU speedup is reproduced.

Source: M4, Section 4.20. ../03_Data_and_Code/Clustering_Optimization/README.md

## Slide 31: From Numerical Groups to Marketing Actions

- Check final labels, feature scale, and stability across initializations.
- Compare the time needed for fitting and final assignments.
- Justify the action using later outcomes, causal evidence, and customer choice.

At cap 2, the median e-means saved-label discrepancy is 9.408% of 50,000 valid training labels. The common evaluation costs more than fitting in the recorded runs. mHealth uses three earlier-window features and three centers, with later logging for descriptive interpretation. Faster fitting or smaller dispersion does not establish an effect of support. Jaccard mechanism clustering and affiliation communities use different objectives. o-means is optional large-K GPU reading and was not run.

Source: ../03_Data_and_Code/Clustering_Optimization/README.md

## Slide 32: Retention and Effective Cancellation

- High paid retention can reflect satisfaction or difficulty leaving.
- Measure cancellation completion and unwanted subsequent charges.
- Evaluate customer value alongside the seller's lifetime-value objective.

A customer who prefers cancellation can remain subscribed because of friction. The consumer-value comparison requires independent evidence about that preference and the available procedure.

Source: M8, Section 8.14, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M08_Current_Topics_and_Integrated_Decisions.md

## Slide 33: Geographic Usage Groups

Raw and standardized distances produce different geographic groups.

**Figure description:** Illinois groups contain 94, 347, and 812 areas. The adjusted Rand index comparing raw and standardized clustering is 0.805.

[Editable TikZ](../06_Lecture_Notes/figures/M04_digital_clusters.tex)

The three groups are a fixed descriptive example. Thirty random starts and four tested seeds yield the same standardized partition. Raw distances give more influence to the index with larger spread. Group names order mean MCI and carry no ranking of customer ability or value.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 34: Stable Groups Still Need Outcome Validation

- Raw versus standardized partitions: adjusted Rand index 0.805.
- Tested seed changes leave the standardized partition unchanged.
- Observe requested assistance and task completion before allocating service.

Adjusted Rand agreement compares co-membership and is not a percentage of identical labels. Seed stability checks a computation under chosen features. Scaling changes the meaning of similarity. The public data contain no individual assistance need or service outcome, so no cluster is validated as a customer capability category.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 35: Released Accounts and Integrated Heterogeneity

Retail cheese sales: reanalyze released weekly price, sales, and display records (Boatwright et al., 1999).

| Mixing Distribution | Log Likelihood | BIC |
| --- | --- | --- |
| One normal | −128.629 | 266.213 |
| Two normals | −124.520 | 271.427 |

5,555 observations; 88 accounts. Lower BIC favors the simpler model.

All released rows enter. Each account contributes one coefficient and working-model standard error to the second-stage likelihood. Two-stage empirical Bayes fixes the fitted hyperparameters and omits temporal dependence. The public package differs from the 77-account preprint, so this is a dataset reanalysis, not a published-table reproduction. The coefficients are conditional price-sales associations. Preserve the contrary BIC finding (Boatwright et al., 1999; bayesm, 2025).

Source: M4 §4.31. ../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md

## Slide 36: A Fitted Response Leaves Its Mechanism Open

Retail cheese sales: a constructed decomposition separates latent tastes from possible restrictions on choice.

An imposed restriction shift is offset by the latent taste distribution.

**Figure description:** Two decompositions preserve the mean observed response and every likelihood contribution. Both have log likelihood −124.520; neither supplies a measured restriction.

[Editable TikZ](../06_Lecture_Notes/figures/M04_heterogeneity_equivalence.tex)

The account data establish the fitted distribution. The taste-versus-restriction shifts are constructed. They show non-identification under this observation equation. Contracts, alternatives, or new variation could distinguish the mechanisms. A hypothetical harmful and harmless state with the same data distribution also have the same flagging probability under any data-only rule. No misconduct is measured in these accounts.

Source: M4 §4.31.2. ../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md

## Slide 37: The Hierarchical Update Pools Coefficients

Conditional on the group mean, covariance, and error variance:

$$
\begin{aligned}C_j&=(X_j^{\prime}X_j/v_j+V^{-1})^{-1},\\m_j&=C_j(X_j^{\prime}y_j/v_j+V^{-1}\mu_j).\end{aligned}
$$

Data precision and prior precision jointly determine each group’s estimate.

This is the normal coefficient update in the hierarchical regression documented in bayesm (Rossi, 2025). The loop constructs Vbeta inverse and Z Delta, then calls runiregG. The scalar case X transpose X=1, X transpose y=2, error variance=1, prior mean=0, and prior variance=.4 gives mean 4/7 and variance 2/7. Those are exactly the conditional moments in the known-harm example in M6 §6.46. The full sampler also updates the hyperparameters; the conditional illustration does not reproduce that full uncertainty.

Source: M4 §4.31.4. ../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md

## Slide 38: Better Average Accuracy, Fewer Detected Harms

| Synthetic Quantity | Unpooled | Pooled |
| --- | --- | --- |
| Average MSE | 1.000 | 0.286 |
| Harmed-group MSE | 1.000 | 2.122 |
| Detection among harmed | 63.88% | 14.07% |
| False flags among unharmed | 5.00% | 0.1045% |

Same exposure; nominal posterior rule. Matched false flags restore equal detection.

The synthetic population has equally sized groups: 90% unharmed and 10% with effect two. One effect unit is $10 per consumer per month. Signals have normal error SD one. The working normal prior is centered at zero and misspecified for this population. The pooled weight is 2/7 with fixed hyperparameters; the flag requires a one-sided 95% posterior lower bound above zero. The conditional update corresponds to bayesm documentation (Rossi, 2025), as shown in the previous slide. Actual false flags differ. At matched actual 5% false flags, both rules detect 63.88%: positive rescaling preserves information. Treating fewer flags as proof of safer pricing would be an unsupported institutional use. Muller (2018, pp. 23–25) motivates the metric critique; no empirical retailer harm or intentional manipulation is established.

Source: M4 §4.31.5; M6 §6.46.7. ../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md

## Slide 39: Making a Prepaid Fee Salient

- A membership study recommends emphasizing the up-front fee to encourage purchases.
- The recommendation follows evidence consistent with sunk costs.
- The annual program also supplied real benefits and restricted early termination.
- Membership effects were studied; the salience message was not separately randomized.

The managerial recommendation appears on p. 1116 (Iyengar, Park, and Yu, 2022). The observational analysis combines difference-in-differences and generalized random forests. Roughly two-thirds of spending growth is assigned to a residual noneconomic component, which does not directly measure irrationality. Mechanism analyses examine sunk costs and positive affect. The paper also recognizes possible switching frictions and concentration. The ethical assessment targets the specific recommendation to cultivate sunk-cost pressure.

Source: M9 §§9.7.1–9.7.3; (Iyengar, Park, and Yu, 2022), p. 1116. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/00222437221080163.pdf

## Slide 40: Support Judgment or Intensify Sunk-Cost Pressure?

The past fee cancels from prospective value. Making it salient can still change the decision.

**Figure description:** An irrecoverable fee branches into two comparisons. The upper path assesses present benefits and price; the lower path makes past expenditure a reason to spend again. The moral question concerns the means by which the firm obtains another sale.

[Editable TikZ](../06_Lecture_Notes/figures/M09_sunk_cost_salience.tex)

The synthetic example in Session 6 raises contribution by USD 250 and lowers customer surplus by USD 250 under its imposed rule. The Kantian concern attaches to making difficulty in reconsidering commercially useful (Kant, 1785, 4:428–430). A truthful reminder can create that pressure without lying. Universalization requires an argument about a specified maxim; an undesirable response alone establishes no contradiction.

Source: M9 §§9.7.1–9.7.3; (Iyengar, Park, and Yu, 2022), p. 1116. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/00222437221080163.pdf

## Slide 41: A Principle the Member Can Challenge

- Maxim: emphasize an irrecoverable payment to obtain further spending through pressure to justify it.
- Objection: the member bears unwanted expenditure for additional margin.
- Alternative: show current prices, remaining benefits, spending totals, and a clear option to decline.
- Chosen commitment benefits require evidence of the member’s purpose.

Compare the individual reasons for rejecting each principle (Scanlon, 1998, chapter 5). The firm’s foregone margin must be connected to actual human burdens; it does not automatically outweigh the member’s complaint. Deliberately requested reminders or useful information can support a different maxim. The firm ought to support prospective judgment and avoid cultivating sunk-cost pressure. M9 §9.7.3 develops the premise and strongest reply.

Source: M9 §§9.7.1–9.7.3; (Iyengar, Park, and Yu, 2022), p. 1116. ../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/00222437221080163.pdf

## Slide 42: Lifetime Value and Limited Support

- Expected contribution can inform resource allocation.
- Customer need supplies a separate reason for assistance.
- State how the proposed rule handles low-value customers.

A profit prediction is one reason relevant to a service decision. Withholding necessary assistance from a low-value account requires a justification addressed to the person affected. Define a service floor before optimizing discretionary spending.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 43: A Stable Segment Can Be Substantively Wrong

- Stability shows persistence under a specified perturbation.
- It does not establish the meaning of a cluster.
- Evaluate the action chosen for the group.

A stable partition can reflect scaling choices, access patterns, or recording artifacts. A useful segment should help answer a decision question under a common information set. Validate its consequences beyond the clustering objective.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 44: The Customer’s Reasons to Continue

- Distinguish satisfaction, habit, and difficulty leaving.
- Preserve an effective cancellation route.
- Evaluate current benefit alongside retained payments.

The same retained revenue can arise from different mechanisms. A renewal intervention needs evidence about the person’s present reasons and practical ability to leave, especially when it makes past expenditure salient.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 45: Retention Discussion

- What action differs across the proposed segments?
- Does a customer's absence represent churn or censoring?
- Which retention assumption changes the support decision?

A useful recommendation identifies the response to intervention as well as baseline value. Cluster membership alone does not establish the effectiveness of differentiated support.

Source: M4, Section 4.9, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md
