# Security Policy

## Supported versions

Security fixes are applied to the latest development version until stable releases are published.

## Reporting a vulnerability

Please do **not** disclose a suspected vulnerability in a public GitHub issue.

Use GitHub's private vulnerability reporting feature if enabled for this repository. If private reporting is unavailable, contact the repository maintainer through a private channel listed on the maintainer's GitHub profile.

Include:

- affected version or commit
- reproduction steps
- potential impact
- suggested mitigation, if known

## Secrets and sensitive data

Never commit:

- API keys, tokens, passwords, cookies, or private keys
- `.env` files containing secrets
- client credentials
- non-public client analytics
- CRM exports containing personal information
- confidential contracts or financial data

Use environment variables for secrets and keep `.env` ignored.

If a secret is committed, treat it as compromised: revoke/rotate it immediately and remove it from Git history where appropriate.

## Data safety

Example audit records must use fictional, synthetic, or explicitly public non-sensitive information.
