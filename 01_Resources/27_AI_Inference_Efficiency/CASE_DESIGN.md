# Choosing a Configuration for a Customer-Service Assistant

A retailer compares response quality, waiting time, operating cost, and correct resolution when selecting an assistant. The implemented case connects [M7 §§7.31–7.32](../../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md), [Session 11](../../05_Slides/S11_Prediction_Validation_and_Marketing_Actions.md), [three complete Python programs](../../03_Data_and_Code/Inference_Efficiency/README.md), and [optional ungraded practice](../../07_Labs/Inference_Efficiency/README.md).

## Classroom Comparison

Session 11 uses slide 34 for a fixed-step acceptance sensitivity and slide 45 for the customer-service comparison, within the existing application and closing-discussion blocks. Hold 20 imposed steps per second and draft length three fixed while varying the assumed acceptance fraction from 0.50 to 0.75. Then compare format validity, eligibility, and resolution on identical saved responses under two explicit rubrics. Distinguish four tasks from twelve responses per configuration and preserve the timeout.

The earlier G-MTP drafting-length and teacher-forced accuracy comparisons remain in M7 §§7.31–7.32 and the optional lab. The feature-interpretation points formerly on slide 34 remain beside the existing reconstruction example on slide 33 and in the full notes. Sessions 1 and 7 connect configuration records and generator–judge comparisons. Each meeting retains 45 slides, 170 minutes, and its existing midpoint activity.

## Original Synthetic Programs

The decoding program compares twelve development and twelve evaluation requests, common target sequences and random draws, three imposed compatibility probabilities, and draft lengths one through twelve. It records every pass, rejected suffix work, final partial drafts, EOS, prefill, and frozen configuration choices. Its time model estimates no actual hardware performance.

The service program constructs twelve return requests for two different hypothetical targets. Separate teacher-forced word predictions and free responses expose distinct information sets and denominators. Two timeouts and two incomplete actions across configurations remain visible. Compute and triage costs are imposed; subsequent human resolution is unobserved.

Two editable TikZ diagrams separate token verification from task evaluation and compare draft length with progress and throughput. Complete Python is printed in the notes. Nine independent checks verify boundary cases, denominators, costs, and saved aggregates. No upstream model, benchmark, training program, or test was executed.

## Customer Outcomes

Cheaper inference can expand access to assistance or increase automated persuasion. Evaluate correct resolution, unwanted contacts, routes to human review, and the ability to correct an answer. These marketing implications are application questions, separate from the source paper's decoding evidence.

## Preserved Responses and Alternative Rubrics

The third program reads four additional authored requests and 24 fixed responses, checks every configuration–task–sample key, and scores eligibility and resolution separately. Configuration B has eleven correct eligibility decisions to A's nine, while A has eight correct resolutions to B's seven. Both have at least one correct eligibility answer on every task. The source guide documents the published procedure separately from these synthetic values. The example and all sixteen package checks execute without model calls or upstream software.
