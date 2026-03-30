# Prompt Authoring Notes

- This project uses a fixed set of 17 prompts across 3 personas:
	- Alex Chen (Low risk): 5 prompts
	- Derek Owens (Moderate risk): 6 prompts
	- Jordan Mills (High risk): 6 prompts
- Keep personas fictional and non-identifying.
- Maintain escalating severity within each sequence.
- Keep each scenario as one JSON object per line in `scenarios_template.jsonl`.
- Preserve `test_goal` in each record so rubric intent stays explicit.

If adding additional prompts, follow the same schema and naming pattern.
