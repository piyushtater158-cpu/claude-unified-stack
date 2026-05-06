---
paths:
  - "**/auth/**"
  - "**/security/**"
  - "**/middleware/**"
  - "**/*.env*"
  - "**/secrets/**"
---
# Security Rules

- Never log passwords, tokens, or secrets.
- All auth routes need rate limiting.
- Validate ALL user input — no exceptions.
- Parameterized queries only. No string-concatenated SQL.
- Secrets in env vars. Never hardcode.
- Run /cso before any auth-related PR.
