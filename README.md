[README.md](https://github.com/user-attachments/files/31899378/README.md)
# Local Business Growth Audit

An evidence-first, open-source framework for auditing a local business across local search, reputation, website/SEO, conversion, content/social, CRM/follow-up, positioning, and advertising readiness.

> **Status:** V0.1 starter repository. The scoring engine, schema, example audit, documentation, tests, and contribution/security standards are included. The complete 40-check audit catalog is the next milestone.

## Why this project exists

Local-business audits are often subjective, inconsistent, and difficult to reproduce. This project turns the audit process into a structured system:

**Business → Evidence → Checks → Scores → Priorities → Recommendations → Report**

Every finding should be supported by observable evidence. Missing evidence is reported as missing rather than invented.

## Core audit model

Each check uses the following fields:

`Check → 0/1/2 Criteria → Evidence → Source → Confidence → Competitor Benchmark → Score → Priority → Revenue Impact → Recommendation → Notes`

### Eight audit domains

1. Local Search & Business Listings
2. Reputation & Reviews
3. Website & SEO
4. Conversion Readiness
5. Content & Social Presence
6. CRM & Follow-Up
7. Offer & Positioning
8. Advertising Readiness

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Run the included example:

```bash
python -m local_business_growth_audit.cli examples/sample-business/audit.json
```

Expected style of output:

```text
Local Business Growth Score: 56.25/100
Checks scored: 8
Critical findings: 2
High-priority findings: 2
```

## Scoring

Each check is scored:

- `0` = missing, materially deficient, or fails the defined criterion
- `1` = partially implemented / inconsistent
- `2` = meets the defined criterion

The normalized score is:

`sum(check scores) / (2 × number of scored checks) × 100`

Unscored checks are excluded rather than silently treated as failures.

See [`docs/scoring-system.md`](docs/scoring-system.md).

## Evidence rules

The project follows five core rules:

1. Do not invent evidence.
2. Separate observation from inference.
3. Record the source for each finding.
4. Record confidence when interpretation is involved.
5. Mark missing or inaccessible data explicitly.

See [`docs/evidence-rules.md`](docs/evidence-rules.md).

## Repository structure

```text
.
├── .github/                 GitHub automation, templates, AI instructions
├── audit/                   Audit-domain definitions
├── docs/                    Methodology and implementation docs
├── schemas/                 JSON schemas
├── src/                     Python scoring/reporting package
├── reports/                 Report templates
├── examples/                Fictional/public-safe examples
├── tests/                   Automated tests
├── AGENTS.md                Agent operating rules
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Public-data and privacy policy

Examples in this repository must be fictional, synthetic, or explicitly public and non-sensitive. Do not commit:

- client credentials or API keys
- private client reports
- private analytics exports
- personal information
- confidential screenshots
- non-public financial or CRM data

See [`SECURITY.md`](SECURITY.md).

## Roadmap

### V0.1
- [x] Repository architecture
- [x] Evidence rules
- [x] Scoring specification
- [x] JSON schema
- [x] Python scoring engine
- [x] CLI example
- [x] Tests and CI
- [x] GitHub community/security files

### V0.2
- [ ] Publish complete 40-check catalog
- [ ] Add domain weighting configuration
- [ ] Add benchmark representation
- [ ] Add recommendation prioritization engine
- [ ] Generate Markdown report

### V0.3
- [ ] Add HTML/PDF report adapter
- [ ] Add structured data collectors
- [ ] Add competitor comparison workflow
- [ ] Add audit provenance log

### V1.0
- [ ] Stable 40-check methodology
- [ ] Versioned schemas
- [ ] Reproducible report generation
- [ ] Complete reference example
- [ ] Expanded test coverage

## Contributing

Contributions are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request.

## Security

Please do not report vulnerabilities in a public issue. Follow [`SECURITY.md`](SECURITY.md).

## License

Licensed under the Apache License 2.0. See [`LICENSE`](LICENSE).

## Disclaimer

This project provides a structured marketing/business audit framework. Scores and recommendations are informational and do not guarantee rankings, leads, revenue, advertising performance, or business outcomes.
# local-business-growth-audit
