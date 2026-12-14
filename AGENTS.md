# AGENTS.md

Security rules for AI coding agents, one from each module of the Mission InfoSec secure development course. Copy the ones that fit your code into your repository's AGENTS.md. For Claude Code, reference this file from CLAUDE.md.

## Security rules
- Every data access checks the caller owns or may access the object. Never trust IDs from the client.
- Never disable security defaults (CSRF, CORS limits, auth on admin/debug endpoints) to make something work. Ask first.
- Do not add, upgrade, or remove dependencies without explicit approval. Always commit lockfiles.
- Never implement cryptography. Hash passwords with Argon2id or bcrypt; encrypt with AES-GCM from a standard library.
- Always use parameterized queries or the ORM. Never build SQL, shell, or LDAP strings from input.
- Never turn off template escaping (`th:utext`, `dangerouslySetInnerHTML`, `|safe`) without asking first.
- Before implementing a feature that handles money, accounts, or bulk data, list abuse cases and rate limits.
- Never write custom session or token handling. Use the framework's auth.
- Pin third-party scripts with SRI and CI actions to a full commit SHA.
- Log security events (auth, authz failures, admin actions). Never log secrets, tokens, or card data.
- On any exception in auth, authz, or payment logic, fail closed.
