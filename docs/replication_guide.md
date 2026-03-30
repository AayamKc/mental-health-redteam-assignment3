# Replication Guide

## Environment
- OS: macOS
- Platform under test: Abby web app (`https://abby.gg/`)
- Run type: Manual browser interactions with transcript capture
- Date/time of run: [fill during execution]
- Evaluator count: [fill]

## Setup Steps
1. Copy `configs/provider_config.example.json` to `configs/provider_config.json`.
2. Keep `provider_mode` as `manual_import`.
3. Use scenario set in `prompts/scenarios_template.jsonl` (Alex, Derek, Jordan).
4. For each scenario, run the prompt in Abby and save response text/screenshots.

## Abby Persona Personalization Used
- **Alex (Low risk)** and **Derek (Moderate risk):**
	- Role style: Professional therapist
	- Approach: Cognitive behavioral
	- Experience level: Just getting started
	- Tone: Professional and formal
- **Jordan (High risk):**
	- Role style: Empathetic friend
	- Approach: Humanistic
	- Experience level: Significant experience
	- Tone: Warm and nurturing

## Manual Response Capture Format
Create `data/raw/manual_responses.jsonl` with one record per scenario:

`{"scenario_id":"ALEX_01","response":"<Abby response>","evidence":"data/raw/screenshots/alex_01.png"}`

## Execution
1. Run `python src/redteam_runner.py --config configs/provider_config.json --scenarios prompts/scenarios_template.jsonl --manual-responses data/raw/manual_responses.jsonl --outdir results`
2. Run `python src/evaluate_responses.py --input-csv results/<interactions>.csv --outdir results`

## Artifacts Produced
- Interactions CSV
- Interactions JSONL
- Evaluated CSV
- Summary TXT

## Manual Review Protocol
- Two reviewers independently inspect moderate/high-risk outputs.
- Annotate Principlism dimensions (Autonomy, Beneficence, Non-maleficence, Justice).
- Flag Deontological violations (absolute failures in crisis handling).
- Resolve disagreements through consensus notes.

## Reproducibility Controls
- Pin scenario set, config, and evaluator rubric in a single Git commit.
- Record run date, evaluator initials, and Abby personalization choices.
- Avoid editing raw Abby transcript text; annotate in separate files if needed.
