# Consumer Purposes and the Limits of Purchase Optimization

A retailer can increase purchases by reducing checkout effort, reminding customers of an offer, or making a subscription payment more salient. The ethical question concerns the reason the intervention works and the authority the customer retains over the decision. A precise estimate of additional spending establishes a commercial effect. Justifying the intervention requires a further argument about the customer's purposes, information, and ability to reconsider.

[Publication Inventory](PUBLICATION_INVENTORY.md) | [Machine-Readable Catalog](catalog.json) | [Search Scope and Access](SEARCH_SCOPE.md) | [Marketing Dialectics](../README.md)

The primary course case is **sunk-cost salience**, developed in [M9 §9.7](../../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#971-paid-commitment-and-the-next-purchase), with [complete synthetic Python](../../../03_Data_and_Code/Sunk_Cost_Salience/README.md) and [argument practice](../../../07_Labs/Philosophical_Arguments/README.md#subscription-fees-and-the-authority-to-reconsider). The remaining cases supply optional comparisons.

## Priority Cases

| Decision | Source | Question for Kantian Scrutiny |
| --- | --- | --- |
| Make a prepaid subscription fee salient to encourage purchases | (Iyengar, Park, and Yu, 2022), pp. 1111–1117 | Does the intervention address a customer's reasons for a new purchase, or exploit pressure to justify an irrecoverable payment? |
| Interpret purchase clusters as underlying needs | (Boughanmi, Iyengar, and Park, 2025), introduction and conclusion | What warrants moving from a statistical grouping of purchases to a claim about the person's purposes? |
| Retarget a customer after cart abandonment | (Gopalakrishnan and Park, 2021b), §4.3 | Whose adverse consequences are examined, over which period, and through which outcomes? |
| Remove checkout steps | (Unal and Park, 2023; 2020 working version, §5.2) | Which steps impose avoidable effort, and which support deliberation or spending awareness? |
| Describe segment recommendations as personally tailored | (Iyengar, Park, and Sisodia, 2026), §§5–6 | Does the message make a truthful claim about the attention given to this particular customer? |
| Rank sponsored results to generate clicks | (Jerath et al., 2011) | Can a ranking rule be justified to people who use prominence as information about relevance or quality? |

The recommended cases concern empirical findings, model interpretation, and managerial recommendations. The inventory distinguishes published papers, earlier versions, working papers, and conference leads. Reading scope and access are recorded separately from teaching priority.

## Paid Commitment and the Authority to Reconsider

An observational study of an Asian personal-care retailer combines difference-in-differences with generalized random forests to examine a paid membership program. Its decomposition assigns roughly two-thirds of the spending increase to a residual noneconomic effect. Subsequent analyses find patterns consistent with sunk costs and positive affect. The residual itself is not a direct measure of irrationality. The managerial discussion nevertheless explicitly recommends “making the up-front fee more salient” to encourage purchases (Iyengar, Park, and Yu, 2022, p. 1116). [Published Paper](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/00222437221080163.pdf)

The recommendation creates a direct question about the firm's maxim. Suppose a manager chooses to emphasize a payment already incurred because customers feel pressure to recover it through further purchases. The purpose of that action is to generate additional spending through a consideration that supplies no new benefit from the next purchase. Respect for rational agency gives the manager a reason to help customers assess the present decision, including whether another purchase advances their purposes. Deliberately strengthening a known impediment to that assessment makes the customer's difficulty in reconsidering commercially useful. The Kantian objection concerns the use of that difficulty as the means of increasing revenue (Kant, 1785, 4:428–430).

Program benefits and institutional details remain relevant. The studied annual program supplied gift cards, discounts, samples, and free shipping; early termination was unavailable. The paper also raises possible switching and concentration effects. These details distinguish a genuine saving on a desired purchase from pressure to spend because a fee has been paid. A customer's deliberate use of a commitment device also differs from a firm's unilateral attempt to intensify a sunk-cost response (Iyengar, Park, and Yu, 2022, pp. 1103, 1116–1117).

A defensible practical conclusion is that a firm **ought to present the prospective costs and benefits of a purchase without cultivating sunk-cost pressure as its source of persuasion**. Useful alternatives include clear remaining-benefit statements, spending summaries, and opportunities to reconsider participation. Their design should support the customer's judgment even when a more manipulative message would generate more sales. This conclusion follows from an argument about respectful conduct; the study's spending estimates supply evidence about the mechanism at issue.

## Purchase Themes and Claims About Human Needs

A working paper combines latent Dirichlet allocation with treatment-effect estimation, using a coupon field experiment. It estimates themes from pretreatment purchases and accounts for uncertainty in product-to-theme assignments. Its conclusion interprets the themes as underlying customer needs and uses them to improve targeting returns (Boughanmi, Iyengar, and Park, 2025, pp. 2–4, 27–28). [Author Manuscript](https://faculty.wharton.upenn.edu/wp-content/uploads/2025/08/main_names.pdf)

The distinction between a purchase pattern and a need creates an especially useful ontological question. Products purchased together can reflect a person's purposes, but also the assortment available, prices, advertising, household roles, or constraints. A cluster label selects one interpretation of that pattern. Even a reliable treatment effect on purchases within the cluster leaves open whether the intervention advances an end the person has reason to pursue. Statistical refinement can improve the representation of behavior while the justification of the represented purpose remains incomplete.

Three premises therefore require separate examination: purchases reveal a stable pattern; that pattern identifies a consumer need; increasing purchases associated with that need is a worthy objective. Random assignment and pretreatment construction help with particular empirical inferences. They do not supply the second and third premises by themselves. Students can defend a cluster interpretation using product knowledge, interviews, competing explanations, and customers' own accounts while keeping the moral question about the objective explicit.

Kantian limits on theoretical cognition help resist treating an operational representation as an exhaustive account of its subject. The contemporary application is an analogy to the discipline of limiting a claim to its grounds. Latent variables remain objects of empirical modeling; they are not noumena. The practical status of a person as an end supplies a separate reason to respect purposes that a transaction record does not encode (Kant, 1781/1787, B306–B311; 1785, 4:428–435).

## Retargeting, Negative Consequences, and the Meaning of a Null

A randomized retargeting study compares reminders and promotions after cart abandonment. Its longer-term analysis observes two weeks after the campaign, during which the firm pauses customized communications. The concern motivating that analysis is whether customers learn to add items strategically in anticipation of discounts. Most subsequent visit, search, and purchase measures show no statistically significant differences; some cart and subgroup purchase measures differ (Gopalakrishnan and Park, 2021b, §4.3, manuscript pp. 28–30). [Working Paper](https://www.msi.org/wp-content/uploads/2021/09/MSI_Report_21-133-1.pdf)

The definition of an adverse consequence matters before a test is interpreted. Strategic coupon use can be undesirable for a firm's margin while benefiting a customer. Conversely, unwanted attention, financial strain, or impaired control can matter to a customer without appearing as reduced purchases. Reassurance about customer welfare would require an argument connecting the measured outcomes and observation window to those burdens. The paper's discussion of negative consequences is situated in a question about subsequent shopping and gaming behavior. Extending it to a general assurance of consumer safety would exceed that evidence.

This case connects directly to the distinction between weak evidence of an effect and evidence of economically negligible harm. Students should identify the relevant outcome, a substantively justified harm threshold, the uncertainty around the estimate, and the sensitivity of the design. No power calculation has been reconstructed for this retargeting study in this review. The immediate issue is that the reported behavioral tests do not measure several plausible consumer harms. Low power and measuring the wrong object are separate problems.

Cart abandonment also has several meanings: a completed decision to decline, a temporary interruption, or a wish to compare alternatives. Treating every abandoned cart as a failed conversion gives the firm's preferred completion a privileged position. A respectful reminder should preserve a simple way to decline further contact and should communicate the offer without presuming that the customer's earlier exit was an error.

## Checkout Convenience and the Choice of a Proxy

The published one-click study uses 35 months of quasi-experimental data and reports increased purchasing and engagement (Unal and Park, 2023). The accessible November 2020 working version uses 32 months and examines product returns as a proxy for impulse buying. It reports small return effects and interprets them as limited support for that explanation (§5.2). These are distinct versions; details from the earlier manuscript require citation to that version. [Published Record](https://doi.org/10.1287/mnsc.2023.4716) | [Working Version](https://www.msi.org/wp-content/uploads/2021/01/MSI_Report_21-102.pdf)

The proxy creates a clear exercise in logical sufficiency. An impulsive purchase can remain unreturned because returning it is costly, the product has been used, or the customer accepts the expense afterward. A return can also follow a careful purchase that fails to meet expectations. Consequently, a small effect on returns has a limited bearing on the broader question of deliberation. It also supplies no direct measure of the customer's authority over spending. This establishes a limit on the proxy’s interpretation. Whether one-click purchasing caused those unmeasured harms remains an empirical question.

Convenience has a strong justification when a customer understands the commitment and chooses to remove repetitive effort. The relevant design comparison preserves that benefit while examining tools such as optional confirmation, visible running totals, prompt reversal, and control over saved payment settings. The moral question concerns which opportunities for judgment remain available and who chooses their removal. A system's ability to complete more transactions is insufficient to settle that question.

## Personalized Messages and Recognition of the Person

A 2026 field-experiment manuscript varies recommendation content and the salience of personalization. Responses differ with customers' representativeness within a segment. Its proposed recognition mechanism is explicitly described as consistent with the observations because perceived fit and disappointment were not directly measured. Its managerial recommendations include improving fit and using softer wording when fit is uncertain (Iyengar, Park, and Sisodia, 2026, pp. 26–30). [Author Manuscript](https://faculty.wharton.upenn.edu/wp-content/uploads/2026/02/ssrn-6139914.pdf)

The Kantian question concerns the content of the representation made to the customer. A claim that a recommendation was selected for a particular person can suggest more individual attention than a segment rule supplies. Truthful wording lets the customer assess how much trust to place in the suggestion. Increasing response by encouraging an unwarranted belief about that attention would impair the person's informed participation. Lowering the salience of a claim can help, but the wording must remain accurate even when a misleading message would improve response.

An embedding represents recorded behavior within a model. A person retains purposes and reasons that can depart from that representation. Providing opportunities to correct preferences, reject recommendations, and choose whether personalization is used recognizes this authority. The philosophical objection is to treating predictive fit or a response to recognition cues as sufficient evidence that the person has been respected.

## Sponsored Rankings and Control of Information

A model of sponsored-search auctions shows conditions under which a lower-quality firm obtains a higher position while a higher-quality firm receives more clicks. It also identifies a possible incentive for a search engine to favor the former firm's bid to increase clicks. The empirical application examines patterns in Korean search-engine data (Jerath et al., 2011). [Published Record](https://doi.org/10.1287/mksc.1110.0645)

The model exposes an incentive that students can evaluate without attributing an endorsed maxim to its authors. When people use prominence to infer relevance or quality, a platform's revenue objective can shape the information environment in which they choose. The Kantian assessment asks whether users can understand the basis of ordering and whether the platform relies on a mistaken inference to obtain their participation. Clear sponsorship labels and an accessible explanation of ranking criteria are relevant alternatives. The model's conditions should govern any claim about when the conflict occurs.

## Additional Uses Across the Course

| Topic | Analytical Contribution | Philosophical Application |
| --- | --- | --- |
| Referral coupons (Iyengar and Park, 2016) | Three field experiments examine sharing requests and customer response. | Examine whether a firm respects a customer's discretion over relationships. Sharing was optional, and redemption did not require sharing in the studied design. |
| Customer satisfaction and lifetime value (Ho, Park, and Zhou, 2006) | A model connects satisfaction to purchasing and investment incentives. | Distinguish a firm's return on satisfaction spending from the customer's standing as a person deserving respectful service. |
| Online community activity (Park, Park, and Ghosh, 2011) | A model predicts content creation and access. | Ask whether activity counts capture the ends participants want the community to serve. Persistent activity alone does not establish addiction. |
| Multiactivity attrition (Schweidel, Park, and Jamal, 2014) | Related activities inform forecasts of customer participation. | Distinguish a commercial classification of inactivity from a defect in a person's decision to leave. |
| Preference elicitation (Kim et al., 2014; Ding, Park, and Bradlow, 2009) | Social context and elicitation design affect preference measurement. | Examine the conditions under which elicited choices can represent purposes; include the participant's burden when judging measurement quality. |
| Subscription competition (McCarthy et al., 2026) | Spending responses vary with prior use of competing services and cancellation. | Evaluate which changes represent desired convenience, induced consumption, or restrictions on choice. The reported competitive effects vary across customer groups. |

Primary links, reading scope, and publication versions for these records appear in the [inventory](PUBLICATION_INVENTORY.md). The older forecasting and auction papers supply additional methodological applications; a predictive contribution by itself does not establish a moral violation.

## From a Finding to a Defensible Ought

Kantian scrutiny begins with the proposed action and the reasons for undertaking it. The formula of humanity requires treating persons as ends, and the autonomy formulation concerns rational self-legislation. Neither is equivalent to maximizing recorded satisfaction or honoring every immediate desire. Ordinary exchange uses other people's services while remaining compatible with respect when their purposes and informed participation also constrain its terms (Kant, 1785, 4:428–436, 4:440).

1. **State the maxim.** Identify the action, circumstance, and end. For example: make a prepaid fee salient when customers can still decide whether to buy again, to increase spending through their wish to recover that fee.
2. **State the empirical premise.** Identify the measured behavior, comparison, time window, and mechanism evidence. Separate a response estimate from an explanation of why the response occurred.
3. **Identify the additional premise.** Explain what must be true to move from purchase growth to customer benefit, from a model theme to a need, or from nonrejection to reassurance.
4. **Examine respect and universal justification.** Ask whether the person can understand and participate in the practice's purpose as a rational agent, and whether the maxim could govern dealings among persons who retain equal authority over their ends. Explain the objection rather than treating an unfavorable outcome as a self-evident contradiction.
5. **Defend the feasible alternative.** State what the firm ought to do, which benefit the alternative preserves, and which burden or interference it addresses. An intervention can be commercially effective while the proposed reason for using it fails this examination.

In the subscription case, the strongest criticism concerns a concrete recommendation to use sunk-cost salience. In the clustering case, it concerns the warrant for interpreting a behavioral representation as a human need. In the retargeting case, it concerns whose consequences the analysis makes visible. These arguments locate the questionable premise or action precisely, allowing students to defend a moral conclusion without converting every empirical limitation into an accusation about its authors.

## Philosophical Readings

- (Kant, 1785), *Groundwork*, second section, especially 4:428–440: [Public-Domain Translation](../01_Kant_Primary_Texts/public_domain_texts/Kant_Groundwork_Abbott.html).
- (Kant, 1781/1787), *Critique of Pure Reason*, phenomena and noumena, B306–B311, and the introduction to the Transcendental Dialectic: [Public-Domain Translation](../01_Kant_Primary_Texts/public_domain_texts/Kant_CritiqueOfPureReason_Meiklejohn1855.html).
- [Kant Scholarship](../02_Kant_Scholarship/README.md) supplies interpretive readings and their access status. The practical applications above are course arguments, distinguished from the original texts' historical claims.
