---
name: ketchup
description: "Catch up on work when the user says 'status', 'where are we?' or 'where did we leave off?', or resumes a task that depends on prior conversations. Skip specific status checks like git status or a single CI run."
---

# Ketchup

Keep the catch-up read-only. A status request authorizes no edits, rebases, closures, comments, cleanup or changes to watches or threads.

## Choose the scope

- For a bare `status`, stay in this thread. Start after the user's last substantive message before the request. Ignore automated notifications when finding that boundary. Include earlier decisions still waiting on the user.
- For a named topic or time range, use the context already supplied. Read the [recall playbook](references/recall.md) when the user points to another session, asks about earlier work outside this thread, or refers to a prior decision or attempt this thread cannot explain.

Check relevant PRs, checks and delegated work against live evidence. Reconcile corrections and distinguish proposals, completed work, work in progress and anything you could not verify.

## Give the brief

Lead with what needs the user's attention, or say that nothing does. Summarize changes in plain language. Use existing screenshots or clips when they explain a visible change. For each decision, give your recommendation, the consequence or risk and a link to the evidence. Separate work the agent can finish from decisions only the user can make. If nothing changed and nothing is pending, say so and stop.

For a status request, stop after the brief. If the user also requested implementation, continue only within that request.
