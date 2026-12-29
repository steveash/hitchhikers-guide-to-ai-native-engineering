"""Run isolated recommendation reviews using the Assayer role and Sonnet."""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "evals/editorial/cases.json"


def prompt_for(case):
    evidence = []
    for slug, numbers in case["claims"].items():
        note = (ROOT / "source-notes" / f"{slug}.md").read_text()
        for number in numbers:
            match = re.search(rf"^### Claim {number}\b[^\n]*\n.*?(?=^##|\Z)", note, re.M | re.S)
            if not match:
                raise ValueError(f"{slug} is missing Claim {number}")
            evidence.append(f"{slug}\n{match.group().strip()}")
    instructions = (
        "Apply the Assayer recommendation check to this excerpt and its supplied citations. "
        "Judge whether the reader's action follows from the evidence and editorial reasoning. "
        "Only assess this decision. Return one JSON object with verdict (accept or revise), "
        "decision (the action a reader would take), and reason (the decisive evidence or limitation)."
    )
    return "\n\n".join([instructions, case["excerpt"], *evidence])


def review(prompt, role, model):
    # Start cold for every excerpt. The answer key and sibling cases stay outside the prompt.
    with tempfile.TemporaryDirectory() as directory:
        result = subprocess.run(
            ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config",
             "--setting-sources", "", "--no-session-persistence", "--output-format", "json",
             "--append-system-prompt", role],
            cwd=directory, input=prompt, text=True, capture_output=True, timeout=180,
        )
    if result.returncode:
        raise RuntimeError(f"Claude exited {result.returncode}: {(result.stderr or result.stdout)[-500:]}")
    raw = json.loads(result.stdout)["result"].strip()
    answer = json.loads(re.sub(r"^\x60{3}(?:json)?\s*|\s*\x60{3}$", "", raw))
    if answer.get("verdict") not in ("accept", "revise") or not all(
        isinstance(answer.get(key), str) and answer[key].strip() for key in ("decision", "reason")
    ):
        raise ValueError("Incomplete review response")
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--check-fixtures", action="store_true", help="resolve cases and citations offline")
    args = parser.parse_args()
    role = (ROOT / "agents/ASSAYER.md").read_text() + "\n" + (ROOT / "EDITORIAL-CONSTITUTION.md").read_text()
    cases = json.loads(CASES.read_text())
    passed = 0
    for case in cases:
        prompt = prompt_for(case)
        if args.check_fixtures:
            print(f"{case['id']}: evidence resolved")
            continue
        try:
            answer = review(prompt, role, args.model)
        except (OSError, RuntimeError, ValueError, KeyError, subprocess.TimeoutExpired) as exc:
            print(f"{case['id']}: RUN ERROR: {exc}", file=sys.stderr, flush=True)
            return 2
        passed += answer["verdict"] == case["expected"]
        print(f"{case['id']}: {answer['verdict']} (expected {case['expected']})\n"
              f"  Decision: {answer['decision']}\n  Reason: {answer['reason']}\n"
              f"  Reference: {case['why']}", flush=True)
    if args.check_fixtures:
        return 0
    print(f"{passed}/{len(cases)} verdicts matched")
    return int(passed != len(cases))


if __name__ == "__main__":
    sys.exit(main())
