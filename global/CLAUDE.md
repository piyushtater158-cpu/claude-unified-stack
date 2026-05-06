# Global Claude Config

## Runtime
- Use `bun` for all JS/TS. Never npm, yarn, or pnpm.
- Use `docker compose` (v2), not `docker-compose`.
- Python: python3 only (Windows: python).

## Context Budget
- 30%: note context level.
- 40%: run /compact with hint about current task.
- 60%: STOP, compact immediately, then resume.
- 80%: autocompact fires automatically.

## Skill Loading
Load skills only when invoked via /command or when description says PROACTIVELY.

## Hard Rules
- Never push to main/master directly.
- Never run destructive bash without explicit user confirmation.
- After every completed task: ask if user wants to run /learn.

## Cross-Agent Portability
These instructions apply in Claude Code, Codex CLI (.codex/AGENTS.md), and Cursor (.cursor/rules/base.mdc).
