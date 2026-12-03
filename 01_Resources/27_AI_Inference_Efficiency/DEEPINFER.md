# Benchmark Assumptions and Reproducible AI Evaluation

A retailer choosing a service assistant needs evidence about response time, correct answers, and completed customer requests. A token-throughput comparison informs the capacity decision only when its workload and accounting match the proposed service. Repeated answers and changes in grading create further choices about the meaning of a reported quality score.

## Measured Steps and Assumed Acceptance

The published decode curves convert measured decoding steps into estimated tokens using an assumed 75% draft-token acceptance rate. The plotting rule is `steps_per_second * (1 + draft_length * acceptance_fraction)`. With draft length three, its conversion factor is 3.25. The documentation explicitly identifies acceptance as an assumption (DeepSeek-AI, 2026, [sweep instructions](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/examples/README.md#sweeps-and-pareto-curves), [plotting code](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/examples/sweep/plot_pareto.py)).

That accounting rule provides a conditional capacity comparison. A deployment evaluation additionally measures emitted tokens, queueing, response completion, and correct resolution on the intended requests. Hold hardware, concurrency, context length, cache conditions, and timing boundaries explicit. The plotting code restricts this conversion to fixed-length drafting. Its acceptance fraction should not be substituted for a conditional probability of accepting each successive position in a different speculative-decoding model.

## Questions, Repetitions, and Coverage

The documented AIME protocol uses 30 tasks and 32 samples per task. Pass@1 averages correctness across samples within each task and then across tasks. Repetition estimates variation in responses to those questions. The number of distinct questions remains 30. Success in at least one of several attempts measures a different outcome and requires a rule for selecting or verifying an answer before deployment (DeepSeek-AI, 2026, [evaluation protocol](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/eval/README.md), [metric implementation](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/eval/common/passk.py)).

The implementation separately reports the mean across tasks and the mean across all rollouts. Those means can differ with unequal sample counts. It also retains coverage information. The course example strengthens the roster assessment by requiring exactly one output for every planned configuration, task, and sample index. A single total row count cannot establish that coverage. For statistical uncertainty, preserve dependence among repeated answers to the same task and specify how tasks represent the intended customer population.

## Fixed Outputs and Alternative Scoring Rules

Generation and scoring are separate stages. Saved raw answers can be rescored, and the output retains individual verdicts and configuration metadata. For several benchmarks, the default scoring procedure uses an LLM judge. A reported score consequently depends on the judge and its extraction procedure as well as the generator (DeepSeek-AI, 2026, [scoring code](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/eval/score.py)).

A retailer can apply an eligibility rubric and a resolution rubric to identical saved answers. The second rubric also checks the refund amount and a separate record of the action. This comparison changes the outcome definition. Its appropriate use is to expose which decision each score supports. A revised rubric should be reported and applied consistently to both configurations. Subsequent model selection requires fresh evaluation cases when the disclosed cases have guided revisions.

## Runtime Conditions and Structured Outputs

The documented deterministic recipe combines a fixed sequence seed, batch-invariant inference, and disabled variable-length draft verification. Reproduction therefore includes runtime settings alongside model and prompt versions. The inspected batch-invariance test compares a batch with single-sequence replays supplied with the batch's token sequence. That test has a narrower scope than independently rerunning every production request under arbitrary hardware and scheduling conditions (DeepSeek-AI, 2026, [configuration](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/README.md), [test](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/tests/models/test_batch_invariant.py)).

Structured-output examples constrain generation to a regular expression, JSON schema, or grammar. Their assertions check properties such as required fields, permitted values, and output termination. A refund amount can satisfy an integer field while misstating the customer's entitlement. Format validity, policy correctness, and completion of the authorized action require distinct evidence (DeepSeek-AI, 2026, [structured-output example](https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/examples/_structured_output.py)).

## Course Application

[M7 §§7.31.4 and 7.32.3–7.32.5](../../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md) connect the source to an [original executed comparison](../../03_Data_and_Code/Inference_Efficiency/README.md#fixed-responses-and-evaluation-rules) and [optional practice](../../07_Labs/Inference_Efficiency/EVALUATION_PROTOCOL.md). Four authored return requests have three responses per configuration. The case preserves invalid and incomplete attempts, compares two rubrics on fixed answers, and varies an assumed acceptance fraction under an imposed step rate. These calculations estimate no actual model performance.

M1 §1.13 connects runtime conditions and schema validity to coding workflows. M5 §5.18 connects stored responses to generator–judge comparisons. M8 §8.5 connects output validity to service completion. M9 §9.60.6 connects benchmark comparability to the conditions needed for evidence synthesis. Sessions 1, 7, and 11 use these distinctions within their existing allocations.

## Source and Inspection Record

Source: DeepSeek-AI (2026), *DeepInfer: High-performance, large-scale inference framework for DeepSeek models*. Inspected commit `68f0edbe7f273b2465303b014a5b763b0d3643df`, dated December 2, 2026. Catalog record **IE05** uses the `inference-efficiency` namespace in [catalog.json](catalog.json). Ten unchanged text files, including the Apache 2.0 license, are retained in `local_sources/DeepInfer/`; their Git blob hashes were verified. Documentation and selected code were inspected. Source tests, model inference, and reported benchmarks were not executed.

The open release provides offline inference and identifies additional infrastructure required for a complete service. Its listed hardware targets are NVIDIA SM100 and Huawei Ascend 950. Course programs use Python's standard library and synthetic inputs. They require no DeepInfer installation, model weights, accelerator, or external AI service. This guide covers evaluation and measurement choices; the complete engine, kernels, deployment architecture, and numerical benchmark charts are outside its inspection scope.
