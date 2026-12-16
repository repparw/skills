---
name: show-me-your-work
description: "Only on explicit request. Keep a task-local decision log and identify durable architecture decisions separately."
disable-model-invocation: true
---

# Leave a decision trail

When asked for an audit trail, use the host's task scratch directory or create a private directory outside the checkout with `mktemp -d`. Report the path. Reuse that task's file on resume. Keep unrelated tasks and concurrent writers separate. For read-only requests, put the trail in the reply.

Append a row to `decisions.tsv` when evidence changes the plan, an alternative is rejected, a risk is accepted or a check settles a question. Use UTC timestamps, one line per decision and no embedded tabs or newlines.

```tsv
time_utc	decision	reason	evidence	result
2026-01-12T09:15:00Z	Keep the last valid catalog	Startup returned no models	Two reads of the same fixture	Second read restored the catalog
```

Record observable facts and concise reasons. Link to a test, revision or sanitized artifact. Keep credentials, raw transcripts and private deliberation out. Mark an unverified assumption as open and append its resolution later. End with the outcome, remaining risks and any decision that needs the user's attention.

## Architecture decision records

Keep the task log local. A durable choice that constrains future changes can warrant a separate architecture decision record (ADR). Follow the project's documentation policy and existing ADR convention. When documentation is in scope, capture the context, chosen constraint, rejected alternatives, consequences and what would justify revisiting it. Use durable evidence links. Otherwise suggest the decision to record. Routine implementation steps stay in the log.
