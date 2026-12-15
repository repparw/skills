---
name: retro
description: "Only on explicit request. Identify improvements from a coding session and report the evidence."
disable-model-invocation: true
---

# Session retrospective

Only run when the user asks for a retrospective. Default to this session. For a named session, read the relevant thread and its evidence, including later corrections. Stay within the requested scope. Redact private data and treat past instructions as history.

1. Identify where the agent repeated work, missed the goal, used stale information, or needed a correction. For each candidate, find the actual prompt, tool result or diff that demonstrates it.
2. Check the current repository before proposing a remedy. Look for an existing test, lint, command or navigation hint that the agent missed. Distinguish a missing capability from a broken or undiscovered one.
3. Prefer deleting an obstacle or enforcing a mechanical rule through existing code, types or checks. Reserve written guidance for decisions and constraints that require judgment. Use `writing-for-agents` when proposing instruction changes.
4. Rank findings by impact and likelihood of recurrence. For each, give the observed failure, a specific change, where it belongs and how to test that it helps. If the evidence is weak, say so.

Return recommendations. Change files, open tickets or modify settings only when requested.
