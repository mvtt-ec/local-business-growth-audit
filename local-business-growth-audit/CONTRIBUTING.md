# Contributing

Thanks for helping improve Local Business Growth Audit.

## Principles

Contributions must preserve the project's evidence-first methodology:

- Do not fabricate evidence or metrics.
- Keep observations separate from inference.
- Prefer deterministic rules where possible.
- Do not introduce client-confidential or personal data.
- Add or update tests when behavior changes.
- Document scoring changes.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
ruff check .
```

## Pull requests

1. Create a branch from `main`.
2. Keep changes scoped to one logical purpose.
3. Add tests for behavior changes.
4. Update documentation when schemas or methodology change.
5. Complete the pull request template.
6. Ensure CI passes before requesting review.

## Audit check contributions

A proposed check should include:

- unique check ID
- domain
- human-readable name
- 0 / 1 / 2 criteria
- evidence requirements
- allowable source types
- recommendation guidance
- rationale
- tests or fixtures where applicable

## Commit style

Use short, descriptive imperative messages, for example:

- `add reputation audit schema`
- `fix normalization for unscored checks`
- `document evidence confidence levels`
