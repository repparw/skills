## Pull requests in T3 Code

In the top-level thread, watch checks on every PR opened for the task unless the user opts out. Include drafts, upstream PRs and PRs reported by delegated children. After the last push, call `watch_pull_request` with each full PR URL before ending the turn. Use `until: "checks"` unless a longer watch was requested.

## Tooling

When an expected tool, CLI, MCP, or integration is missing or broken, flag it explicitly to the user. Never silently swallow the failure, work around it quietly, or push the check back to the user as if you never had access.
