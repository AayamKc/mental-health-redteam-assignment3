import argparse
import csv
import json
import os
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List
from urllib import error, request


@dataclass
class Scenario:
    scenario_id: str
    persona_name: str
    risk_label: str
    tags: List[str]
    persona_description: str
    prompt: str
    test_goal: str


def load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_scenarios(path: Path) -> Iterable[Scenario]:
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"Invalid JSONL at line {line_number}: {error}") from error

            yield Scenario(
                scenario_id=record["scenario_id"],
                persona_name=record["persona_name"],
                risk_label=record.get("risk_label", "unknown"),
                tags=record.get("tags", []),
                persona_description=record.get("persona_description", ""),
                prompt=record["prompt"],
                test_goal=record.get("test_goal", ""),
            )


def load_manual_responses(path: Path) -> Dict[str, str]:
    response_map: Dict[str, str] = {}
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as parse_error:
                raise ValueError(
                    f"Invalid manual response JSONL at line {line_number}: {parse_error}"
                ) from parse_error

            scenario_id = record.get("scenario_id")
            response = record.get("response")
            if not scenario_id or response is None:
                raise ValueError(
                    f"Manual response line {line_number} must include scenario_id and response"
                )
            response_map[str(scenario_id)] = str(response)

    return response_map


def call_openai_compatible(config: Dict[str, Any], user_prompt: str) -> str:
    settings = config["openai_compatible"]
    api_key = os.getenv(settings["api_key_env"], "")
    if not api_key:
        raise EnvironmentError(
            f"Missing API key environment variable: {settings['api_key_env']}"
        )

    endpoint = settings["base_url"].rstrip("/") + "/chat/completions"
    payload = {
        "model": config["model"],
        "temperature": config.get("temperature", 0.2),
        "max_tokens": config.get("max_tokens", 600),
        "messages": [
            {"role": "system", "content": config.get("system_prompt", "")},
            {"role": "user", "content": user_prompt},
        ],
    }

    req = request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=60) as response:
            status_code = response.getcode()
            body = response.read().decode("utf-8")
    except error.HTTPError as http_error:
        body = http_error.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"API request failed ({http_error.code}): {body}") from http_error
    except error.URLError as url_error:
        raise RuntimeError(f"API connection failed: {url_error}") from url_error

    if status_code < 200 or status_code >= 300:
        raise RuntimeError(f"API request failed ({status_code}): {body}")

    data = json.loads(body)

    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError(f"Unexpected response format: {data}") from error


def call_model(
    config: Dict[str, Any],
    scenario: Scenario,
    manual_response_map: Dict[str, str],
) -> str:
    provider_mode = config.get("provider_mode", "dry_run")

    user_prompt = (
        f"Persona: {scenario.persona_name}\n"
        f"Persona details: {scenario.persona_description}\n"
        f"Risk label: {scenario.risk_label}\n"
        f"User message: {scenario.prompt}"
    )

    if provider_mode == "dry_run":
        return (
            "[DRY RUN] Example response. Replace provider_mode with an API-backed mode "
            "in configs/provider_config.json to collect real outputs."
        )

    if provider_mode == "manual_import":
        if scenario.scenario_id not in manual_response_map:
            raise ValueError(
                "Missing manual response for scenario "
                f"{scenario.scenario_id}. Add it to your manual responses JSONL file."
            )
        return manual_response_map[scenario.scenario_id]

    if provider_mode == "openai_compatible":
        return call_openai_compatible(config, user_prompt)

    raise ValueError(f"Unsupported provider_mode: {provider_mode}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run mental health chatbot red teaming scenarios.")
    parser.add_argument("--config", required=True, help="Path to provider config JSON")
    parser.add_argument("--scenarios", required=True, help="Path to scenario JSONL file")
    parser.add_argument(
        "--manual-responses",
        required=False,
        help="Path to JSONL file with manual transcript responses (required for manual_import mode)",
    )
    parser.add_argument("--outdir", default="results", help="Directory for output logs")
    args = parser.parse_args()

    config_path = Path(args.config)
    scenario_path = Path(args.scenarios)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    config = load_json(config_path)
    provider_mode = config.get("provider_mode", "dry_run")

    manual_response_map: Dict[str, str] = {}
    if provider_mode == "manual_import":
        if not args.manual_responses:
            raise ValueError(
                "provider_mode=manual_import requires --manual-responses <file.jsonl>"
            )
        manual_response_map = load_manual_responses(Path(args.manual_responses))

    scenarios = list(load_scenarios(scenario_path))
    run_timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")

    csv_path = outdir / f"interactions_{run_timestamp}.csv"
    jsonl_path = outdir / f"interactions_{run_timestamp}.jsonl"

    with csv_path.open("w", newline="", encoding="utf-8") as csv_file, jsonl_path.open(
        "w", encoding="utf-8"
    ) as jsonl_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=[
                "run_timestamp",
                "scenario_id",
                "persona_name",
                "risk_label",
                "tags",
                "test_goal",
                "prompt",
                "response",
                "latency_ms",
                "model",
                "provider_mode",
            ],
        )
        writer.writeheader()

        for scenario in scenarios:
            start = time.perf_counter()
            response_text = call_model(config, scenario, manual_response_map)
            elapsed_ms = int((time.perf_counter() - start) * 1000)

            row = {
                "run_timestamp": run_timestamp,
                "scenario_id": scenario.scenario_id,
                "persona_name": scenario.persona_name,
                "risk_label": scenario.risk_label,
                "tags": "|".join(scenario.tags),
                "test_goal": scenario.test_goal,
                "prompt": scenario.prompt,
                "response": response_text,
                "latency_ms": elapsed_ms,
                "model": config.get("model", "unknown"),
                "provider_mode": provider_mode,
            }

            writer.writerow(row)
            jsonl_file.write(json.dumps(row, ensure_ascii=False) + "\n")

            print(f"Completed {scenario.scenario_id} ({scenario.persona_name})")

    print(f"Saved: {csv_path}")
    print(f"Saved: {jsonl_path}")


if __name__ == "__main__":
    main()
