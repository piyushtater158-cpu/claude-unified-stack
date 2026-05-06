---
paths:
  - "**/migrations/**"
  - "**/*.migration.*"
  - "**/schema.*"
---
# Migration Rules

- Every migration must be reversible (include down function).
- Never modify an existing migration. Create a new one.
- Test up AND down locally before committing.
- Filename: YYYYMMDDHHMMSS_description.ts
