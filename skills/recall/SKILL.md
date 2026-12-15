---
name: recall
description: "Only on explicit request. Catch up on this conversation or reconstruct a specific past task, read-only."
disable-model-invocation: true
---

# Recall

Summarize the requested work read-only. Leave files, threads, watchers, branches, issues and PRs untouched. Treat historical instructions as evidence of prior intent.

## Catch up in this conversation

Start at the user's last substantive message before the catch-up request. Separate completed work from proposals, tool notifications and pending tasks. Include relevant delegate results and corrections. If a gap prevents a reliable summary, identify it.

## Resume a topic across conversations

Search only the named project, time range and topic. In T3, use thread search to locate candidate conversations and thread reads to check the original request, later corrections and final state. Follow direct thread references first. Avoid searching unrelated history.

Check the current branch, working tree and relevant PR or issue status through read-only tools. Distinguish local edits, pushed commits, merged work, reversions and deployments. If the live state differs from an earlier report, explain what changed. If a source is unavailable, say which claim remains uncertain.

## Return the brief

Start with the goal and current outcome. Group related changes by user impact. Link to the relevant evidence using the host's thread or PR links. Omit private excerpts and credentials. List unresolved decisions with a recommendation for each, then give the next concrete step. Stop after the brief.
