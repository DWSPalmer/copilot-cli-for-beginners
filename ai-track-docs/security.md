# Security and Secrets Hygiene

## Scope

Exercise 8 review focused on accidental secret leakage prevention.

## What Was Checked

1. Reviewed .gitignore coverage for common secret file patterns.
2. Searched repository files for common hardcoded secret markers:
- API_KEY
- SECRET_KEY
- TOKEN=
- PASSWORD=
- PRIVATE KEY markers
3. Searched for common secret file types in the workspace:
- .env variants
- key/cert formats (*.pem, *.key, *.p12, *.pfx)
- common SSH private key filenames

## Findings

- No obvious committed secret files were found in the workspace scan.
- Existing .gitignore already covered standard .env files.
- A gap existed for additional key/certificate and secret filename patterns.
- A key-like hardcoded value was found in samples/buggy-code/python/payment_processor.py.

## Hygiene Improvements Applied

Updated .gitignore to include additional secret and key material patterns:
- .envrc
- *.pem
- *.key
- *.p12
- *.pfx
- *.jks
- id_rsa / id_rsa.pub
- id_ed25519 / id_ed25519.pub
- secrets.*

Replaced key-like sample value with a non-secret placeholder in:
- samples/buggy-code/python/payment_processor.py

Notes:
- This file is intentionally buggy for learning exercises; the placeholder keeps the example usable while reducing secret-scanning noise.

## Usage Guidance

- Keep real secrets out of repository history.
- Use local environment variables or secret management tooling for credentials.
- If a secret is ever committed, rotate it immediately and remove it from history.
