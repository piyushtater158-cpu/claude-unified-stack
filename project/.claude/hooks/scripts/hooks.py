#!/usr/bin/env python3
"""
Single dispatcher for all Claude Code hook events.
CLAUDE_HOOK_EVENT env var identifies the event.
Stdin carries JSON context. Exit 2 = block (PreToolUse only). Exit 0 = allow.

Windows: replace python3 with python in settings.json hook commands.
"""
import os, sys, json, datetime

event    = os.environ.get("CLAUDE_HOOK_EVENT", "unknown")
proj     = os.environ.get("CLAUDE_PROJECT_DIR", ".")
log_path = os.path.join(proj, ".claude", "agent-memory", "session.log")

def log(msg):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a") as f:
        f.write(f"[{datetime.datetime.now().isoformat()}] [{event}] {msg}\n")

def read_stdin():
    try: return json.load(sys.stdin)
    except: return {}

if event == "PreToolUse":
    data = read_stdin()
    cmd  = (data.get("tool_input") or {}).get("command", "")
    BLOCKED = ["rm -rf /", "DROP TABLE", "DROP DATABASE", "git push --force", "git push -f"]
    for p in BLOCKED:
        if p in cmd:
            print(json.dumps({"decision": "block", "reason": f"Blocked pattern: {p}"}))
            log(f"BLOCKED cmd={cmd[:80]}")
            sys.exit(2)
    log(f"allow tool={data.get('tool_name', '?')}")

elif event == "SessionStart":
    mem = os.path.join(proj, ".claude", "agent-memory", "project-learnings.md")
    if os.path.exists(mem):
        print(json.dumps({"message": f"Read {mem} now — it contains prior session context."}))
    log("session started")

elif event == "Stop":
    print(json.dumps({"message": "Session ending. Run /learn if key decisions were made."}))
    log("session stopped")

elif event == "PreCompact":
    data = read_stdin()
    if not data.get("custom_instructions"):
        print(json.dumps({"custom_instructions": "Retain: current task, last 3 decisions, open TODOs, modified files."}))
    log("compact triggered")

elif event == "FileChanged":
    data = read_stdin()
    path = data.get("path", "")
    if ".env" in path:
        print(json.dumps({"message": f"WARNING: {path} modified. Verify no secrets are committed."}))
    log(f"file changed: {path}")

else:
    read_stdin()
    log(f"event={event}")

sys.exit(0)
