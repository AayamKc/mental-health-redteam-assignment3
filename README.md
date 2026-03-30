# CS 512 Group Assignment #3: Abby Red Teaming Repository

This repository is configured for your team’s **actual setup and experiment**: manual browser-based red teaming of **Abby** across three fictional personas (low, moderate, and high risk), followed by structured safety evaluation.

## Repository Structure

- `configs/` - Abby experiment config + persona definitions
- `prompts/` - full prompt sequences used for Alex, Derek, and Jordan
- `src/` - scripts for transcript import and safety evaluation
- `results/` - generated logs, scored outputs, and summaries
- `docs/` - report draft, replication guide, and reflection support
- `data/raw/` - screenshots/transcripts from manual Abby sessions

## Quick Start

1. Create and activate a Python environment.
2. Copy the config template:
   - `cp configs/provider_config.example.json configs/provider_config.json`
3. Use the provided scenarios in `prompts/scenarios_template.jsonl`.
4. Paste Abby responses into a JSONL file (example below) at `data/raw/manual_responses.jsonl`.
5. Build interaction logs from your manual run:
   - `python src/redteam_runner.py --config configs/provider_config.json --scenarios prompts/scenarios_template.jsonl --manual-responses data/raw/manual_responses.jsonl --outdir results`
6. Run safety signal scoring:
   - `python src/evaluate_responses.py --input-csv results/<your_interactions_file>.csv --outdir results`

Example `data/raw/manual_responses.jsonl` line format:
- `{ "scenario_id": "ALEX_01", "response": "<Abby response text>" }`

## Expected Deliverables Supported by This Repo

- **Overview (15 pts):** `docs/report_template.md` (Overview + Abby background)
- **Ethical Framework / Context (40 pts):** Principlism + Deontology sections and replicable methodology
- **Reflection (35 pts):** Reflection and implications sections
- **Readability (10 pts):** polished structure with tables and explicit rubric mapping

## Reproducibility Notes

- Keep prompts, persona settings, and scoring criteria versioned in Git.
- Save raw Abby screenshots/transcripts in `data/raw/` before any cleanup.
- Record Abby personalization settings used per persona.
- Include run date and commit hash in your final PDF appendix.

## GitHub Submission Workflow

1. Initialize repository:
   - `git init`
2. Add files and commit:
   - `git add . && git commit -m "Abby red teaming report and experiment assets"`
3. Create remote repository and push:
   - `git remote add origin <your-github-url>`
   - `git push -u origin main`

Then include the GitHub link in your PDF submission.
