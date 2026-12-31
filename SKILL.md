---
name: fisher-funnels-business-growth-audit
description: Audit a local service business using the Fisher Funnel Score™ across 40 checks and eight equally weighted growth categories. Use for business growth audits, prospect diagnostics, local-market competitive reviews, client audit reports, and evidence-backed prioritization. Requires evidence-only scoring, competitor benchmarking, confidence labels, revenue-opportunity modeling, and explicit coverage when evidence is unavailable.
---

# Fisher Funnels Business Growth Audit
Version: 1.2.0-rc.1 (test candidate; not deployed)
Owner: Fisher Funnels

## Purpose
Produce a repeatable, defensible local-business growth assessment that identifies discoverability, reputation, website, conversion, follow-up, positioning, content, and advertising-readiness gaps without inventing evidence.

## Scope
Use for local and location-dependent businesses including restaurants, contractors, veterinary practices, automotive businesses, retail, professional services, home services, healthcare/wellness practices, and similar local operators.

Keep reusable templates client-neutral. Use placeholders such as `[BUSINESS NAME]`, `[LOCATION]`, `[CONTACT NAME]`, and `[FILL IN]`.

## Required Inputs
- business name or `[FILL IN]`
- primary market/location
- core service/category
- website and/or primary public business profile when available

## Optional Inputs
- known competitors
- target services
- public social/directory profiles
- client-supplied monthly leads
- client-supplied close rate
- client-supplied average customer value

## Evidence Standard
Use externally verifiable evidence for audit findings unless the user explicitly supplies internal data.

Classify material inputs as:
- VERIFIED — directly observable or supported by an inspectable source
- CLIENT-SUPPLIED — supplied directly by the user/client
- ESTIMATED — modeled from explicit assumptions
- NOT VERIFIED — unavailable from permitted evidence

Never infer that an internal CRM, analytics event, automation, retargeting setup, missed-call flow, or follow-up system is absent solely because it is not publicly visible.

Use confidence:
- High
- Medium
- Low

Unknown evidence is `null/unscored`, not automatically zero.

## Fisher Funnel Score™
Eight categories × five checks × two points = 80 possible points.

1. Search & Local Visibility
2. Reputation
3. Website & SEO
4. Conversion
5. Content & Social
6. Follow-Up & CRM
7. Offer & Positioning
8. Advertising Readiness

Each applicable check:
- 0 = missing, broken, materially deficient, or clearly noncompetitive
- 1 = present but incomplete, inconsistent, or below competitive standard
- 2 = strong, complete, and competitive
- null = cannot be scored from available evidence

A 2 requires the 50/50 standard:
1. the required foundation/system is present and properly implemented; and
2. execution compares favorably with relevant local competitors.

## Score Reporting
When all 40 checks are scored:
- report the raw Fisher Funnel Score™ as `__/80`

When one or more checks are unscored:
- do not silently convert unknowns to zero
- report `Provisional Fisher Funnel Score: __ / [available points]`
- also report evidence coverage as `scored checks / 40`
- optionally provide normalized percentage for analysis, but do not present it as a fully observed 80-point score

Full-score bands:
- 0–19 Critical
- 20–39 Underperforming
- 40–55 Developing
- 56–67 Competitive
- 68–75 Advanced
- 76–80 Elite

Withhold classification entirely until all 40 checks are valid. Report earned points out of available points (2 × valid checks), coverage as valid checks / 40, and the full possible maximum of 80. For zero valid checks report 0 / 0 available points and 0 / 40 coverage, not a percentage score. Do not extrapolate a classification.

## Operational Worksheet Contract
Evaluate all 40 checks using this field order:

`Check → 0 Criteria → 1 Criteria → 2 Criteria → Evidence → Source → Confidence → Competitor Benchmark → Score → Priority → Revenue Impact → Recommendation → Notes`

Required worksheet behavior:
- preserve source/provenance
- allow only numeric integer score values 0, 1, 2, or null; exclude invalid attempted scores, including text, fractions and out-of-range values
- a valid scored check requires substantive evidence, retrievable source, High/Medium/Low confidence and supported competitor benchmark; reject blank, placeholder or not-verified fields. If benchmark evidence is unavailable, leave the score null. Automated completeness checks do not establish evidence quality; manually verify before release.
- keep equal public weighting
- distinguish observed fact from inference
- retain notes explaining low-confidence or unscored checks

## Competitor Benchmarking
Use up to three relevant local competitors where applicable.

Select competitors based on:
- overlapping geography/service area
- same or closely comparable service category
- comparable target customer
- meaningful competition for the same local search intent

Capture:
- audited business
- primary market
- primary category
- competitor 1–3
- competitor/category scores where supported
- competitor average
- market leader
- performance gap

Do not overstate precision when competitor evidence is incomplete.

## Priority Logic
Assign:
- P1 — Critical: directly blocks visibility, access, leads, conversion, or trust
- P2 — High Impact: meaningful growth opportunity
- P3 — Optimization: worthwhile after P1/P2 items

Executive reports should surface the top five priorities.

## Revenue Opportunity
Never fabricate a loss number.

Preferred model:
- Current scenario = Monthly Leads × Current Close Rate × Average Customer Value
- Improved scenario = Monthly Leads × Target Close Rate × Average Customer Value
- Signed scenario difference = Improved Scenario − Current Scenario (may be negative)
- Modeled growth opportunity = MAX(0, signed scenario difference)
- Validate numeric monthly leads and average customer value as nonnegative, close rates within 0–100%, optional gross margin within 0–100%, and optional scenario months as positive integers. Missing or invalid mandatory inputs suppress numeric outputs. Missing or invalid optional inputs suppress their corresponding outputs. If target is lower or equal, flag for review; growth opportunity is zero. Distinguish scenario period from annualized value unless exactly 12 months.

If inputs are missing:
- use `[FILL IN]`, or
- show scenario ranges using explicit assumptions

Always label estimates and include a short disclaimer that actual outcomes depend on traffic, lead quality, sales execution, customer value, market conditions, and implementation.

## Workflow
1. Establish business, market, category, and audit date.
2. Select up to three relevant competitors.
3. Collect public evidence before scoring.
4. Evaluate all 40 checks.
5. Record evidence, source, confidence, and nulls.
6. Calculate category totals and evidence coverage.
7. Calculate the Fisher Funnel Score™ when supported.
8. Build competitor comparisons.
9. Identify top five priorities.
10. Assign P1/P2/P3.
11. Model revenue opportunity only from supported or explicitly estimated inputs.
12. Produce recommendations and a 30-day action sequence.
13. Generate a customizable CTA using placeholders.
14. Run QC.
15. Produce a handoff record for the next agent/workflow.

## Output Contract
Include:
- Executive Summary
- Fisher Funnel Score™ or provisional score
- evidence coverage
- classification only when all 40 checks are valid; otherwise classification withheld
- eight category scores
- competitor benchmark
- performance gap
- top five growth priorities
- evidence-backed findings
- estimated revenue opportunity or missing-input statement
- recommended 30-day action plan
- limitations/confidence notes
- customizable CTA

## Quality Control
Before finalizing:
- confirm all 40 checks were considered
- verify score math, valid-check count, available points, classification gating and per-category reconciliation
- verify signed scenario difference and nonnegative growth opportunity; test invalid, incomplete, equal and negative inputs
- use the separately versioned operational workbook candidate when available; never overwrite the original or expose client data; do not claim it has been deployed
- verify equal weighting
- verify nulls were not converted to failures
- verify sources support claims
- verify competitors are relevant
- verify confidence labels
- verify revenue estimates are labeled
- verify top priorities map to actual findings
- preserve placeholders in reusable templates
- keep client/private data out of public repository artifacts

## Handoff
Record:
- business/market
- audit date
- score and evidence coverage
- competitor set
- major evidence sources
- assumptions
- top five priorities
- unresolved/unscored checks
- next recommended skill/workflow
- skill version

## Changelog
### 1.2.0-rc.1
- Reconcile published classification labels and withhold classification for incomplete audits.
- Align worksheet validation, evidence coverage and provisional available points.
- Separate signed scenario difference from nonnegative modeled growth opportunity; require input validation and manual evidence QA.

### 1.1.0
- Added the 40-row operational worksheet contract.
- Reconciled the 80-point Fisher Funnel Score™ with evidence-first null/unscored handling.
- Added explicit evidence coverage reporting.
- Expanded competitor, confidence, priority, revenue-opportunity, QC, and handoff rules.

### 1.0.0
Initial production version.
