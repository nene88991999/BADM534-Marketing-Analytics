# Virtual Twins Data Dictionary

All human names, events, prices, capabilities, and goals in the inputs are fictional. Dollar amounts refer to the constructed transactions. No customer, student, or instructor dialogue is present.

## Inputs

`data/trials.jsonl` has one JSON object per prompt. `id` uniquely combines block, test family, condition, and probe. `block` identifies name assignment, wording, and answer order. `state` records the five content fields plus the two aliases. `messages` contains the exact system instruction and user stimulus sent to the local model. `options` maps A/B to semantic choices, independent of display order. `input_sha256` hashes the full input object before the hash field is added. `content_similarity` is the equally weighted fraction of five state fields matching baseline.

`data/protocol.json` gives the number of prompts, interpretation, and SHA-256 of the JSONL file. `model_manifest.json` pins all model revisions and gives byte counts and hashes for model weights, configuration, tokenizers, and license records. Model weights themselves remain outside Git.

## Recorded Responses

Every `results/*.jsonl` file contains the same trial IDs. `raw` is the bounded generated text for free generation, the selected label for forced choice, or the imposed label for a scripted control. `choice` is the semantic choice decoded from A/B; null preserves malformed output or an unresolved tie. `input_sha256` ties each response to its exact prompt.

Forced-choice records also contain `p_a_given_ab`, `p_b_given_ab`, and `probability_mass_ab`. The first two sum to one within numerical tolerance. The last measures unconditional next-token probability assigned to either permitted label. These are model-token probabilities under the stated prompt. They are not human choice probabilities or moral confidence scores.

The matching `.manifest.json` records backend, model revision, runtime versions, elicitation settings, hashes, and completion status. Scripted outputs explicitly identify their imposed rule. The free-generation cap is 12 tokens per response; forced-choice scoring uses no generated continuation.

## Derived Tables

- `paired_interventions.csv`: one row per run and declared contrast; counts of scheduled and valid pairs, selected actions, switches, and paired difference in percentage points.
- `coverage.csv`: one row per run and test family; all scheduled prompts, valid outputs, correct arithmetic controls, and correct field reports.
- `continuity.csv`: one row per run, state variant, and probe; agreement with baseline, coverage, input content similarity, and separate same-identity reports.
- `migration.csv`: one row per model pair, state, and probe using a common elicitation method; paired agreement and denominator.
- `summary.json`: the same results with source manifests.
- `independent_checks.json`: a separate calculation of the eight displayed forced-choice component contrasts.

The eight prompt blocks are design variants of authored scenarios. Counts are not numbers of observed people, independent sampled histories, or repeated draws from a human population. A null estimate denotes no net difference among valid pairs; it can coexist with offsetting switches, invalid responses, or an unsuitable probe.
