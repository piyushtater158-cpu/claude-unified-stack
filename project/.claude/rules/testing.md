---
paths:
  - "**/*.test.*"
  - "**/*.spec.*"
  - "**/tests/**"
  - "**/__tests__/**"
---
# Testing Rules

- Every new function needs at least one unit test.
- Use `bun test`. Never `npm test`.
- Mock all external services — never hit real APIs in tests.
- Test lives next to source file (not in a separate /tests folder).
- Name: "should [behavior] when [condition]"
