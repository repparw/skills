---
name: ketchup
description: "Catch up on work when the user says 'status', 'where are we?' or 'where did we leave off?', or resumes a task that depends on prior conversations. Skip specific status checks like git status or a single CI run."
---

# Ketchup

A status or recall request alone is read-only, including watches and threads. If the user also requested action, continue within that scope after catching up.

## Choose the scope

- For a bare `status`, stay in this thread. Start after the user's last substantive message before the request. Ignore automated notifications when finding that boundary. Include earlier decisions still waiting on the user.
- For a named topic or time range, use the supplied context. Read the [recall playbook](references/recall.md) for handoffs, other sessions or earlier decisions this thread cannot explain.

Verify relevant PRs, checks and delegated work against live evidence. Distinguish proposals, progress, completed work and anything you could not verify.

## Give the brief

Lead with what needs the user's attention, or say that nothing does. Summarize changes in plain language. Use existing screenshots or clips when they explain a visible change. For each decision, give your recommendation, the consequence or risk and a link to the evidence. Separate work the agent can finish from decisions only the user can make. If nothing changed and nothing is pending, say so.
