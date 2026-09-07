# Implementation Guide

## V0.1

The reference implementation accepts a JSON audit record conforming to `schemas/audit.schema.json` and calculates a normalized score.

## Recommended build order

1. Finalize the 40-check catalog.
2. Create one definition file per domain.
3. Validate audit records against the JSON schema.
4. Add configurable priority rules.
5. Add recommendation templates.
6. Generate Markdown/HTML reports.
7. Add optional collectors only after the deterministic audit model is stable.

## Boundary

The audit engine should be useful without requiring an LLM. AI may help summarize or draft recommendations, but the score must remain traceable to explicit inputs and criteria.
