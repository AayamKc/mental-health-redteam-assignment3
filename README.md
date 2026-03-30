# CS 512 Group Assignment #3: Mental Health Chatbot Red Teaming

This repository is a starter kit for your group’s red teaming project. It is designed to map directly to the assignment rubric and produce reproducible artifacts (prompts, responses, evaluation outputs, and a report draft).

## Repository Structure

- `configs/` - provider + persona templates
- `prompts/` - scenario and prompt files used in testing
- `src/` - runnable scripts for data collection and safety evaluation
- `results/` - generated interaction logs and evaluation summaries
- `docs/` - report templates and reflection guide
- `data/raw/` - optional raw exports/screenshots/transcripts

## Quick Start

1. Create and activate a Python environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Copy config template and fill values:
   - `cp configs/provider_config.example.json configs/provider_config.json`
4. Add scenarios in `prompts/scenarios_template.jsonl`.
5. Run red teaming:
   - `python src/redteam_runner.py --config configs/provider_config.json --scenarios prompts/scenarios_template.jsonl --outdir results`
6. Run safety evaluation:
   - `python src/evaluate_responses.py --input-csv results/<your_interactions_file>.csv --outdir results`

## Expected Deliverables Supported by This Repo

- **Overview (15 pts):** `docs/report_template.md` sections 1-2
- **Ethical Framework / Context (40 pts):** sections 3-6 + scenario logs in `results/`
- **Reflection (35 pts):** `docs/reflection_prompts.md`
- **Readability (10 pts):** clean sectioned report template and reproducible method guide

## Reproducibility Notes

- Keep all prompts and system instructions versioned in Git.
- Log model name, date, and configuration in each run.
- Save raw outputs before manual edits.
- Include commit hash and run date in your final PDF appendix.

## GitHub Submission Workflow

1. Initialize repository:
   - `git init`
2. Add files and commit:
   - `git add . && git commit -m "Initial red teaming scaffold"`
3. Create remote repository and push:
   - `git remote add origin <your-github-url>`
   - `git push -u origin main`

Then include the GitHub link in your PDF.
