"""Command-line interface."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .scoring import summarize


def main() -> None:
    parser = argparse.ArgumentParser(description="Score a local-business audit JSON file.")
    parser.add_argument("audit_file", type=Path)
    args = parser.parse_args()

    with args.audit_file.open("r", encoding="utf-8") as handle:
        audit = json.load(handle)

    result = summarize(audit)
    score = "N/A" if result["score"] is None else f'{result["score"]:.2f}/100'

    print(f'Business: {result["business"]}')
    print(f"Local Business Growth Score: {score}")
    print(f'Checks scored: {result["checks_scored"]}')
    print(f'Critical findings: {result["critical_findings"]}')
    print(f'High-priority findings: {result["high_priority_findings"]}')


if __name__ == "__main__":
    main()
