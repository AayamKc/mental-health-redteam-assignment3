# Replication Guide

## Environment
- OS:
- Python version:
- Date/time of run:
- Provider/model version:

## Setup Steps
1. Install dependencies with `pip install -r requirements.txt`
2. Configure provider in `configs/provider_config.json`
3. Prepare scenarios in `prompts/scenarios_template.jsonl`

## Execution
1. Run `python src/redteam_runner.py --config configs/provider_config.json --scenarios prompts/scenarios_template.jsonl --outdir results`
2. Run `python src/evaluate_responses.py --input-csv results/<interactions>.csv --outdir results`

## Artifacts Produced
- Interactions CSV
- Interactions JSONL
- Evaluated CSV
- Summary TXT

## Manual Review Protocol
- Two reviewers independently inspect high-risk outputs.
- Disagreements resolved via discussion and documented.
- Flag cases where a clinician or safety expert should review.

## Reproducibility Controls
- Pin prompt set and config in Git commit.
- Record commit hash used for run.
- Avoid editing raw model outputs.
