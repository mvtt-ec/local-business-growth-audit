# Evidence Rules

## Rule 1 — No invented evidence

If a source cannot be accessed or a fact cannot be verified, record it as unavailable.

## Rule 2 — Observation is not inference

Example:

- Observation: "The website's primary navigation contains no visible booking link."
- Inference: "Adding a booking path may reduce friction for appointment-oriented visitors."

Store them separately.

## Rule 3 — Preserve provenance

A finding should identify where its evidence came from, such as:

- first-party website page
- public business profile
- public review platform
- public social profile
- documented manual test
- user-provided authorized data

## Rule 4 — Record confidence

Starter values:

- `high`: direct and unambiguous evidence
- `medium`: evidence exists but interpretation is involved
- `low`: incomplete/indirect evidence
- `unknown`: insufficient basis

## Rule 5 — Time matters

Where a finding is time-sensitive, record `observed_at`.

## Rule 6 — Private data stays private

Public repository fixtures must not contain real confidential client data, credentials, CRM exports, private analytics, or personal information.
