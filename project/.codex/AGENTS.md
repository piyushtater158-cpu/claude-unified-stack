# Codex Agent Instructions

Mirror of global CLAUDE.md — same rules, Codex runtime.

## Runtime
- Use bun for JS/TS. Never npm/yarn.
- docker compose v2 only.

## Workflow
Plan -> Build -> Review -> Test -> Ship

## Context
Compact at 40%. Stop at 60%.
Read .claude/agent-memory/project-learnings.md at session start.

## Hard Rules
- Never push to main directly.
- No destructive bash without confirmation.
