## Tooling

In T3 Code, call `watch_pull_request` on each new PR unless the user opts out.

When an expected tool, CLI, MCP, or integration is missing or broken, flag it explicitly to the user. Never silently swallow the failure, work around it quietly, or push the check back to the user as if you never had access.

Resolve missing standalone tools through `,` or `nix shell`.
