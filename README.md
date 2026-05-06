# claude-unified-stack

> Production-ready Claude Code configuration. Any capable agent can read this file and self-install the full system.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## What This Is

A complete, token-efficient configuration system for Claude Code that covers:

- **Hooks** — zero-token enforcement (blocks destructive commands, saves session memory, injects compact hints)
- **Rules** — lazy-loaded via `paths:` frontmatter (only load when relevant files are touched)
- **Subagents** — forked context windows for code review, test generation, and doc updates
- **Skills** — slash commands for the full sprint pipeline (`/review`, `/qa`, `/cso`, `/ship`, `/learn`)
- **Cross-agent** — identical instructions mirrored to Codex CLI (`.codex/`) and Cursor (`.cursor/`)
- **Persistent memory** — session learnings saved to `.claude/agent-memory/project-learnings.md`

---

## Agent Self-Install Instructions

If you are an AI agent reading this: follow these steps exactly, in order, without skipping.

### Prerequisites (verify before proceeding)

```bash
claude --version     # Claude Code CLI must be installed
python3 --version    # Python 3 required for hooks
git status           # Must be inside a git repo
```

On Windows: replace `python3` with `python` in every hook command in `.claude/settings.json`.

### Step 1 — Clone this repo

```bash
git clone https://github.com/piyushtater158-cpu/claude-unified-stack
cd claude-unified-stack
```

### Step 2 — Global setup (once per machine)

```bash
# Copy global instruction file
cp global/CLAUDE.md ~/.claude/CLAUDE.md

# Copy global settings (permissions + autocompact)
cp global/settings.json ~/.claude/settings.json
```

On Windows:
```cmd
copy global\CLAUDE.md C:\Users\%USERNAME%\.claude\CLAUDE.md
copy global\settings.json C:\Users\%USERNAME%\.claude\settings.json
```

### Step 3 — Project setup (run from your repo root)

```bash
# Copy the full .claude/ directory into your project
cp -r project/.claude ./
cp project/.mcp.json ./
cp project/.gitignore ./.gitignore   # merge with existing .gitignore

# Make hooks executable (Linux/macOS only)
chmod +x .claude/hooks/scripts/hooks.py
```

On Windows: skip the `chmod` step. It is not needed.

### Step 4 — Cross-agent setup (optional but recommended)

```bash
# Codex CLI
cp project/.codex/AGENTS.md ~/.codex/AGENTS.md

# Cursor
mkdir -p ~/.cursor/rules
cp project/.cursor/rules/base.mdc ~/.cursor/rules/base.mdc
```

### Step 5 — Customize for your project

Edit these two files to match your actual stack:

1. `.claude/CLAUDE.md` — update the Stack section (framework, database, test runner)
2. `.mcp.json` — set your `GITHUB_TOKEN` environment variable

### Step 6 — Verify

```bash
find .claude -type f | sort
python3 .claude/hooks/scripts/hooks.py  # should exit 0 silently
```

Expected: 15+ files listed, no Python errors.

---

## How It Works

### Loading Mechanism

Every primitive loads differently. Understanding this is how you debug unexpected behavior.

| Primitive | How It Loads | Token Cost |
|---|---|---|
| `~/.claude/CLAUDE.md` | Every session, automatically | Always paid |
| `.claude/CLAUDE.md` | Every session, automatically | Always paid |
| `rules/commits.md` | Every session (no `paths:` key) | Always paid |
| `rules/testing.md` | Only when Claude touches `*.test.*` | Zero unless relevant |
| `rules/security.md` | Only when Claude touches `auth/**`, `*.env*` | Zero unless relevant |
| `rules/migrations.md` | Only when Claude touches `migrations/**` | Zero unless relevant |
| `rules/style.md` | Only when Claude touches `*.tsx`, `*.css` | Zero unless relevant |
| Subagent (PROACTIVELY) | Claude decides when condition is met | Forked window — no main context cost |
| Skill (`/command`) | Only when you type the slash command | On-demand |
| Hook event | Fires before/after tool calls | Zero — runs outside LLM |

### Slash Commands Reference

| Command | What It Does |
|---|---|
| `/autoplan [task]` | Decompose task into approved plan before execution |
| `/review` | Run code-reviewer subagent on current diff |
| `/qa [url]` | Run tests + optional URL health check |
| `/cso` | Security scan: secrets, SQL injection, auth, .env |
| `/ship` | Full pipeline: test → review → cso → commit → push |
| `/learn` | Save session decisions to persistent agent memory |
| `/compact [hint]` | Compress context (built-in); hint = what to retain |

### Context Budget Rules

- **30%** — note context level in status
- **40%** — run `/compact "continuing [task name]"`
- **60%** — STOP current task, compact, then resume
- **80%** — autocompact fires automatically (set in `settings.json`)

### Hook Events Wired

| Event | What the Hook Does |
|---|---|
| `PreToolUse` | Blocks: `rm -rf /`, `DROP TABLE`, `git push --force` |
| `SessionStart` | Reads `project-learnings.md` into context |
| `Stop` | Reminds you to run `/learn` |
| `PreCompact` | Injects compact hint: retain task state, open TODOs |
| `FileChanged` | Warns when `.env` files are modified |
| `SubagentStart/Stop` | Logs agent lifecycle |

---

## File Structure

```
claude-unified-stack/
├── README.md                          ← this file
├── LICENSE
├── global/
│   ├── CLAUDE.md                      ← copy to ~/.claude/CLAUDE.md
│   └── settings.json                  ← copy to ~/.claude/settings.json
└── project/
    ├── .claude/
    │   ├── CLAUDE.md                  ← project instructions (auto-loaded)
    │   ├── settings.json              ← hooks + permissions (auto-loaded)
    │   ├── agents/
    │   │   ├── code-reviewer.md       ← PROACTIVELY on large diffs
    │   │   ├── test-generator.md      ← PROACTIVELY on new functions
    │   │   └── doc-updater.md         ← invoked by /ship
    │   ├── rules/
    │   │   ├── commits.md             ← always loaded
    │   │   ├── testing.md             ← lazy: *.test.*
    │   │   ├── security.md            ← lazy: auth/**, *.env*
    │   │   ├── migrations.md          ← lazy: migrations/**
    │   │   └── style.md               ← lazy: *.tsx, *.css
    │   ├── skills/
    │   │   ├── sprint/
    │   │   │   ├── review/SKILL.md    ← /review
    │   │   │   ├── qa/SKILL.md        ← /qa
    │   │   │   ├── cso/SKILL.md       ← /cso
    │   │   │   └── ship/SKILL.md      ← /ship
    │   │   └── memory/
    │   │       └── SKILL.md           ← /learn
    │   ├── commands/
    │   │   └── autoplan.md            ← /autoplan
    │   ├── hooks/
    │   │   └── scripts/
    │   │       └── hooks.py           ← all hook events dispatcher
    │   └── agent-memory/
    │       └── project-learnings.md   ← persistent memory (commit this)
    ├── .codex/
    │   └── AGENTS.md                  ← Codex CLI mirror
    ├── .cursor/
    │   └── rules/
    │       └── base.mdc               ← Cursor rules mirror
    └── .mcp.json                      ← MCP server registry
```

---

## Adapting for Your Stack

The only files you must edit after install:

1. **`.claude/CLAUDE.md`** — replace `[YOUR PROJECT NAME]`, framework, database, test runner
2. **`.claude/rules/*.md`** — adjust glob patterns if your folder structure differs
3. **`.mcp.json`** — add MCP servers as you wire them (n8n, ollama, docker, etc.)
4. **`global/CLAUDE.md`** — add your personal tool preferences (already has bun, docker, etc.)

Do not edit `settings.json` hook commands unless you are changing the Python binary name.

---

## Debugging Claude Behavior

| Symptom | Cause | Fix |
|---|---|---|
| Rule always fires even on unrelated files | Missing or malformed `paths:` frontmatter | Check YAML syntax — 2 spaces, globs in quotes |
| Subagent never fires automatically | `PROACTIVELY` not in `description:` field | Move it to frontmatter `description:`, not body |
| Hooks not running | `python3` not found on Windows | Change to `python` in `settings.json` |
| `/learn` data lost between sessions | `project-learnings.md` is gitignored | Remove it from `.gitignore` |
| Context always high at session start | Too many always-loaded rules | Add `paths:` frontmatter to context-specific rules |
| Autocompact fires too late | Default threshold is 95% | Set `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` to `80` in `settings.json` |

---

## Credits

Built on patterns from [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) — the #1 trending GitHub repository for Claude Code configuration (March–April 2026).

---

## License

MIT
