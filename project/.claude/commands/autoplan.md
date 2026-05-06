# Command: /autoplan [task description]

1. Restate task in one sentence to confirm understanding
2. List files to create or modify
3. List dependencies or blockers
4. Break into steps with token cost (small/medium/large)
5. Flag steps that should use a subagent (context: fork)
6. Ask: "Approve this plan, or adjust?"

Do not execute until user approves.
