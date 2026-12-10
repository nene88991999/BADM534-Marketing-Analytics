# Human Calibration at a Fixed Research Budget

A manager wants the population mean of a continuous product rating. The original four-profile example estimates three response coefficients under a specified bias dictionary. This separate example estimates one mean using paired human outcomes and model predictions. All inputs are invented, and all results are exact moments under an imposed normal model.

## Population, Samples, and Costs

Let $X$ and $\varepsilon$ be independent standard normal variables. A customer's rating is $Y=\mu+\rho X+\sqrt{1-\rho^2}\varepsilon$, and its fixed prediction is $F=\mu+b+X$. The target is $\mu=E[Y]$ in rating points. Both variances equal one, their correlation is $\rho$, and the prediction mean has shift $b=0.5$. The estimator does not know the true mean or shift. The normal rating is unbounded and represents a stylized continuous outcome.

Three mutually independent samples supply an inference sample of $n$ paired observations, an optional pilot of $m$ paired observations, and $N$ additional predictions. Predictors are fixed independently of all three samples. A human response with its prediction costs one normalized unit. An additional prediction costs 0.01 units. The budget is 300. The comparison charges all pairs and predictions used, with zero setup cost imposed. Human-only estimation uses 300 outcomes. Naive pooling and unit correction use 290 human pairs and 1,000 additional predictions. Pilot weighting uses 20 pilot pairs, 270 inference pairs, and 1,000 additional predictions. This is a comparison of specified allocations, not an optimized budget split.

## Estimators and Exact Error

Human-only estimation averages human outcomes. Naive pooling averages the $n$ human outcomes and $N$ additional predictions as if they measured the same quantity. Its bias is $Nb/(n+N)$ and variance is $1/(n+N)$.

For a correction weight $a$ fixed independently of the inference samples, define

$$
\widehat\mu(a)=\overline Y_n+a(\overline F_N-\overline F_n).
$$

The two prediction means have the same expectation, so the prediction shift cancels. Unit correction uses $a=1$. Its variance is $2(1-\rho)/n+1/N$. The optimal weight if the population correlation were known would be $a^*=k\rho$, where $k=N/(n+N)$.

The pilot-weighted construction estimates the regression slope of $Y$ on $F$, with an intercept, using the independent $m$ pairs. It sets $\widehat a=k\widehat\rho$. There is no clipping or predictor training. Under the stipulated normal model, the slope is unbiased and has variance $(1-\rho^2)/(m-3)$ for $m>3$. Independence gives the exact unconditional estimator variance

$$
\operatorname{Var}(\widehat\mu(\widehat a))=
\frac{1-2\rho E[\widehat a]+E[\widehat a^2]}{n}
+\frac{E[\widehat a^2]}{N},\qquad
E[\widehat a^2]=k^2\rho^2+\frac{k^2(1-\rho^2)}{m-3}.
$$

The second term in the weight's second moment measures pilot-estimation uncertainty. Pricing the pilot also reduces the inference sample. These are distinct costs of learning the correction weight. The construction illustrates the finite-sample issue discussed by [Mani et al. (2026)](https://proceedings.mlr.press/v306/mani26b.html); it does not reproduce their estimator or theorem.

## Results

| Estimator | MSE at Correlation 0.1 | MSE at Correlation 0.8 | Cost |
|---|---:|---:|---:|
| Human Only | 0.003333 | 0.003333 | 300 |
| Naive Pool | 0.151007 | 0.151007 | 300 |
| Unit Correction | 0.007207 | 0.002379 | 300 |
| Pilot-Weighted Correction | 0.003844 | 0.001899 | 300 |

MSE is in squared rating points. At low correlation, correcting the mean removes prediction bias but both correction procedures have higher MSE than the human-only comparison. At high correlation, prediction errors are sufficiently stable for correction to improve accuracy. The gain depends on the residual variance and the cost of estimating the weight.

A separate sensitivity shifts the mean of human outcomes in both paired samples by 0.2 while preserving the prediction distribution. This is an imposed selective-observation model, not an estimated response mechanism. Human-only and both corrected estimates then have bias 0.2 for the original population mean. Their MSE increases by 0.04. Correction from an unrepresentative human sample can retain the sample's error.

## Reproduction and Interpretation

Run `python3 03_Data_and_Code/Auxiliary_Data/calibration_budget.py` from the repository root. The standard-library script writes `results/calibration_budget.csv` and `results/calibration_scope.json`, resolving outputs relative to its own path. It needs no input dataset, random seed, model account, or downloaded code. The module notes reproduce the full program in M7 §7.37.5. Four additional boundary and invariance checks are in `test_calibration.py`.

These calculations evaluate exact bias, variance, and MSE. They do not compute confidence-interval coverage, train a predictor, or reproduce empirical savings. Conditional normal intervals for a fixed weight and inference with an estimated weight require different treatments. A product-launch decision would additionally require an explicit link between the rating target and the consequences of launching.
