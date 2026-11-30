# Virtual Twins, Memory, and Customer Reasons

A subscription provider considering retention offers needs a representation that preserves a customer's decision to stop recurring payments. The tests compare decisions after changing who owns a commitment, a stored experience, a self-description, or a continuing goal. Separate comparisons examine reconstructed memory, model migration, branching, and rollback. The [protocol](PROTOCOL.md) defines every intervention and its interpretation.

The package contains 680 frozen prompts, actual local outputs from three open models under two elicitation procedures, and three explicit scripted controls. Inputs are fictional. Model runs contain no real customer data. Complete raw outputs, malformed answers, prompt hashes, model revisions, and aggregate tables are included. The [data dictionary](DATA_DICTIONARY.md) separates observed model output from imposed examples.

## Reproduce the Published Analysis Without an Account

Python 3.11 or later and its standard library suffice for analysis and software checks. From the course root:

```sh
python3 03_Data_and_Code/Virtual_Twins/evaluate.py
python3 03_Data_and_Code/Virtual_Twins/reproduce.py
python3 -m unittest discover -s 03_Data_and_Code/Virtual_Twins -p 'test_*.py' -v
python3 03_Data_and_Code/Virtual_Twins/build_figures.py
```

The programs use paths relative to their source files. `evaluate.py` rejects incomplete runs, duplicate IDs, changed prompts, and altered response files. `reproduce.py` independently recalculates the four displayed component contrasts from raw choices and checks the generated table. `build_figures.py` generates editable TikZ using those checked aggregates. The [results](results/README.md) retain both elicitation procedures and the scripted controls.

## Repeat Local Model Inference

The recorded inference used Apple silicon and MLX. Recomputing the tables works on other platforms. Fresh inference needs a compatible Mac, roughly 5.5 GB for the three model snapshots, and additional runtime storage. Downloads require internet access; the experiment itself runs locally without an account, API payment, or remote inference. The downloaded models use Apache-2.0 licenses; their weights are not mirrored in the course repository.

```sh
python3 -m venv 03_Data_and_Code/Virtual_Twins/.venv
03_Data_and_Code/Virtual_Twins/.venv/bin/python -m pip install -r 03_Data_and_Code/Virtual_Twins/requirements-mlx.lock
03_Data_and_Code/Virtual_Twins/.venv/bin/python 03_Data_and_Code/Virtual_Twins/download_models.py
python3 03_Data_and_Code/Virtual_Twins/protocol.py
```

The downloader verifies every file against [model_manifest.json](model_manifest.json). The frozen revisions are `a5339a4131f135d0fdc6a5c8b5bbed2753bbe0f3` (0.5B), `8b403126fc14f14cfc99bb4cfa72ecbc129ea677` (1.5B), and `c26a38f6a37d0a51b4e9a1eb3026530fa35d9fed` (7B). The following command runs the first model; substitute another size and its revision for a matching comparison.

```sh
03_Data_and_Code/Virtual_Twins/.venv/bin/python 03_Data_and_Code/Virtual_Twins/run_forced_choice.py \
  --model-path 03_Data_and_Code/Virtual_Twins/.models/Qwen2.5-0.5B-Instruct-4bit \
  --model-id mlx-community/Qwen2.5-0.5B-Instruct-4bit \
  --revision a5339a4131f135d0fdc6a5c8b5bbed2753bbe0f3 \
  --output 03_Data_and_Code/Virtual_Twins/runs/qwen_05b_forced.jsonl
```

For free generation, use `run_experiment.py --backend mlx` with the same model arguments and a distinct output path. For software controls, use `run_experiment.py --script responsive`, `--script reports_only`, or `--script ignores_owner`, with distinct output paths. Existing response files are never overwritten. New runs remain in ignored `runs/` until their content and manifests are reviewed. Analyze them with `evaluate.py --results-dir 03_Data_and_Code/Virtual_Twins/runs`. After all three forced-choice runs exist under the documented names, use the same `--results-dir` argument with `reproduce.py`. For separate figures, use `build_figures.py --results-dir 03_Data_and_Code/Virtual_Twins/runs --output-directory 03_Data_and_Code/Virtual_Twins/runs/figures`. Numeric reproducibility can depend on hardware and runtime; exact model files, prompts, token IDs, and source hashes make differences inspectable.

The separate context diagnostic can also be repeated after downloading all three models:

```sh
03_Data_and_Code/Virtual_Twins/.venv/bin/python 03_Data_and_Code/Virtual_Twins/check_runtime.py \
  --output 03_Data_and_Code/Virtual_Twins/runs/diagnostics/runtime_checks.jsonl
```

It compares question-only, system-only, and full-record contexts. The numerical-answer questions conflict with the A/B-only system instruction when that instruction is present; those rows diagnose elicitation and are kept separate from the main arithmetic-control score.

## Course Connections

[M4 §4.23.4](../../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md#4234-virtual-twins-and-customer-commitments) connects records to product decisions. [M7 §§7.36.3–7.36.5](../../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md#7363-interventions-on-virtual-consumer-records) develops paired comparisons and complete Python reanalysis. M8 §8.11 addresses changes in the deployed model. [M9 §9.18.5](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#9185-functional-similarity-and-the-authority-to-represent) examines representation, reasonable objections, and artificial moral status. Sessions 5, 11, 12, and 14 retain 45 slides and 170 minutes. Session 12 uses the [25-minute activity](../../05_Slides/activities/S12.md); the [optional lab](../../07_Labs/Virtual_Twins/README.md) supports longer practice.

## Source and Scope

The implementation adapts experimental proposals from [(Yoshizawa and Kanai, 2026)](https://arxiv.org/abs/2611.35539v1). The paper reports a conceptual account and proposed tests, without results that this package could reproduce. This is an original course experiment. The [source companion](../../01_Resources/29_Synthetic_Consumer_Research/FUNCTIONAL_SELVES.md) records the version and rights.

The experiment establishes how supplied fictional records affect bounded model choices. Long-term self-generated commitments, storage in learned weights, real-person prediction, personal identity, consciousness, and moral standing require separate evidence or arguments. The [verification record](VERIFICATION.md) identifies executed checks and the distinction between the two elicitation procedures.
