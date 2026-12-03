# Evaluate a Customer-Service Assistant

A retailer compares two proposed assistants under a return policy: unused goods qualify through day 30, inclusive. Eligible refunds equal the purchase price. The manager needs correct policy decisions and completed actions. This optional, public, ungraded exercise uses four authored requests, three constructed responses per request, and two configurations. The records contain no customer data or observed model behavior.

## Preserve the Inputs

Read `data/evaluation_config.json` in the [example folder](../../03_Data_and_Code/Inference_Efficiency/). Inspect the request roster, saved raw responses, and the separate action-completion field. Run:

```bash
python3 03_Data_and_Code/Inference_Efficiency/evaluation_protocol.py
python3 -m unittest discover -s 03_Data_and_Code/Inference_Efficiency -p 'test_*.py' -v
```

The program writes scored copies and a SHA-256 fingerprint of the raw responses. Confirm that both rubric comparisons use that same input fingerprint. Identify the information that a real run would need to retain about the model, prompts, tokenizer, hardware, batch conditions, sampling settings, and scorer. In the supplied synthetic fixture those runtime fields are explicitly absent.

## Questions and Repeated Answers

Reconstruct the full set of configuration, task, and sample keys. Explain why twelve responses per configuration cover four distinct questions. Compare mean task accuracy with mean rollout accuracy. Then, in a separate copy, remove an answer from one task and add an unexpected sample index to another. Explain why an unchanged total row count leaves a coverage problem. The program should reject this roster.

Both configurations answer each task correctly on at least one attempt. Compare that outcome with single-answer accuracy. Specify what information a deployed system would need to select the correct answer among its attempts. Describe how an uncertainty calculation would preserve task dependence and what task-sampling design would support generalization to customers. The four disclosed tasks supply descriptive practice results.

## Rescore Identical Responses

For each configuration, reconstruct valid-format counts, correct eligibility decisions, and correct resolutions from `results/protocol_scored.jsonl`. Locate one valid JSON response with an incorrect amount and one correct answer with an incomplete action. Keep the timeout in the attempted-response denominator.

Explain why configuration B ranks higher on eligibility while A ranks higher on resolution. Identify the managerial objective that makes each rubric relevant. A change in outcome definition needs an explicit justification and symmetric application to the alternatives. It supplies no evidence that the generator improved between the two scoring passes.

## Assess a Throughput Claim

The [source guide](../../01_Resources/27_AI_Inference_Efficiency/DEEPINFER.md) documents a plot that converts decoding steps into estimated tokens using an assumed acceptance fraction. The course calculation imposes 20 steps per second and draft length three. Reconstruct the estimates at acceptance fractions 0.50 and 0.75. Identify the measured quantity that would be needed in a real benchmark and the additional observations needed for cost per correct customer resolution.

Use this as a fixed-step sensitivity calculation. A change in acceptance can also change runtime behavior in an actual system. Record the hardware, concurrency, request lengths, cache conditions, and included processing stages before comparing reported rates across implementations.

## Decision and Revision

Write a recommendation that states the outcome, denominator, source of action evidence, and the uncertainty that matters for deployment. Specify a fresh request population and a result that would change the recommendation. An AI assistant may help inspect code or propose additional cases. Verify its proposed roster and rubric changes, and describe its contribution accurately.
