# Agent Instructions

## Mission

Maintain an evidence-first local-business audit framework that produces reproducible, explainable scores and recommendations.

## Non-negotiable rules

1. Never invent evidence, metrics, URLs, reviews, rankings, or business facts.
2. Distinguish observed evidence from inference.
3. Preserve source/provenance fields.
4. Missing data must remain missing; do not silently convert it to a failing score.
5. Scoring changes require documentation and tests.
6. Do not add real client-confidential data to examples or fixtures.
7. Avoid claims that an audit action guarantees revenue, rankings, leads, or advertising outcomes.
8. Keep domain logic modular.
9. Prefer backward-compatible schema changes; version breaking changes.
10. Run tests before proposing completion.

## Architecture

- `audit/`: check definitions grouped by domain.
- `schemas/`: machine-readable data contracts.
- `src/local_business_growth_audit/`: scoring and CLI implementation.
- `examples/`: fictional/public-safe fixtures.
- `docs/`: methodology and human-readable specifications.
- `tests/`: regression tests.

## Definition of done

A change is complete when relevant tests pass, documentation is updated, no secrets/private client information are introduced, and generated scores remain explainable from input evidence.
