# Project: [YOUR PROJECT NAME]

## Stack
- Runtime: bun
- Framework: [e.g. Next.js 15 / FastAPI]
- Database: [e.g. Postgres via Drizzle]
- Testing: [e.g. bun test + Playwright]

## Sprint Workflow
Plan -> Build -> Review -> Test -> Ship

Commands:
- /autoplan  — decompose a feature into a task list
- /review    — invoke code-reviewer subagent
- /qa [url]  — QA against a URL
- /cso       — security review
- /ship      — commit + push + update docs
- /learn     — save key decisions to agent-memory

## Context Budget
At 40%: run /compact "continuing [current task]"
At 60%: STOP, compact, resume.

## Lazy-Loaded Rules
- rules/testing.md    -> *.test.* files
- rules/security.md   -> auth/**, *.env*
- rules/migrations.md -> migrations/**
- rules/style.md      -> *.tsx, *.css
- rules/commits.md    -> always (no paths key)
