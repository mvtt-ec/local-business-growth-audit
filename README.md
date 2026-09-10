# Local Business Growth Audit

An evidence-first, open-source framework for evaluating a local business across eight growth domains: local search, reputation, website/SEO, conversion, content/social, CRM/follow-up, positioning, and advertising readiness.

## Public open-source scope

This repository intentionally contains only the reusable public framework:

- **Audit framework** — eight audit domains and a consistent check model
- **Schemas** — machine-readable audit data contracts
- **Evidence standards** — provenance, confidence, observation vs. inference, and missing-data rules
- **Scoring engine** — deterministic 0/1/2 scoring with unscored checks excluded from the denominator
- **Generic recommendations** — non-client-specific remediation guidance

It does **not** contain client names, credentials, private reports, proprietary pricing, sales logic, internal Fisher Funnels implementation SOPs, private analytics, CRM exports, or confidential business data.

## Audit model

Each check follows:

`Check → 0/1/2 Criteria → Evidence → Source → Confidence → Competitor Benchmark → Score → Priority → Revenue Impact → Recommendation → Notes`

## Audit domains

1. Local Search & Business Listings
2. Reputation & Reviews
3. Website & SEO
4. Conversion Readiness
5. Content & Social Presence
6. CRM & Follow-Up
7. Offer & Positioning
8. Advertising Readiness

## Scoring

Each applicable check may receive:

- `0` — missing, materially deficient, or fails the defined criterion
- `1` — partially implemented or inconsistent
- `2` — meets the defined criterion
- `null` — cannot be scored from available evidence

Normalized score:

`sum(scored checks) / (2 × number of scored checks) × 100`

Missing or inaccessible evidence is not silently converted into a failure.

## Repository structure

```text
local-business-growth-audit/
├── audit/                  # Audit-domain framework
├── docs/
│   ├── methodology.md
│   ├── evidence-rules.md
│   └── generic-recommendations.md
├── schemas/
│   └── audit.schema.json
├── src/
│   └── local_business_growth_audit/
│       ├── __init__.py
│       └── scoring.py
├── pyproject.toml
├── LICENSE
└── README.md
```

## Evidence-first rules

1. Never invent evidence.
2. Separate direct observation from inference.
3. Preserve source/provenance for findings.
4. Record confidence when interpretation is involved.
5. Keep unavailable data explicitly unavailable.
6. Do not place confidential client data in public fixtures or documentation.

## License

Apache License 2.0. See `LICENSE`.

## Disclaimer

This framework is informational. Audit scores and recommendations do not guarantee search rankings, leads, revenue, advertising performance, or business outcomes.
