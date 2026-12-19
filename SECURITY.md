**English | [Русский](SECURITY.ru.md)**

[ASRP_Research_Hub](README.md) › **Security**

# Security

This hub is a public projection of the registry: it holds no product code and no secrets, and the
full underlying data lives in the (often private) study repositories. The hub's data classification
is in the [README Security section](README.md#security).

## Reporting a problem

- Report vulnerabilities, leaked credentials, and personal or medical data that entered the hub by
  mistake **privately** to info@asrp.tech. Do not open a public issue, and do not describe the
  problem in a commit message, pull request or public page.
- Say what you found and where (repository and path, **never** the secret value itself), and what
  you already did. If a secret was exposed, say so: it must be rotated, and only the owner decides when.
- Agents report the finding to the owner and stop; they do not rewrite history or change repository
  visibility on their own.

## What never enters this repository

- Tokens, API keys, passwords, private keys, certificates, `.env` files with values.
- A named individual's health/physiological data — without explicit owner sign-off and subject consent.
- Personal contact data (other than public author bylines of papers) and private absolute paths of machines.
- The contents of private studies: the hub links to them, it does not copy their files.
