# Scoring System

## Check score

Each applicable check may receive:

- `0`: criterion not met / materially deficient
- `1`: partially met / inconsistent
- `2`: criterion met

A check can also be `null` when it cannot be scored from available evidence.

## Normalized score

For `n` scored checks:

`score = sum(scores) / (2 * n) * 100`

Null/unscored checks are excluded.

## Priority

Priority is independent from the numeric score and should account for:

- severity of the observed gap
- likely business impact
- confidence in the finding
- implementation effort
- dependency relationships

Allowed starter values:

- critical
- high
- medium
- low

## Revenue impact

Revenue impact is qualitative in V0.1:

- high
- medium
- low
- unknown

Do not assign dollar values without a documented model and defensible inputs.

## Future weighting

V0.1 uses equal weighting. A later version may add transparent domain/check weights, but weights must be explicit, versioned, and tested.
