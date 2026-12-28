## Tooling

In T3 Code, call `watch_pull_request` on each new PR unless the user opts out.

When an expected tool, CLI, MCP, or integration is missing or broken, flag it explicitly to the user. Never silently swallow the failure, work around it quietly, or push the check back to the user as if you never had access.

Resolve missing standalone tools through `,` or `nix shell`.

For new graphical tasks, prefer agent-workspace-linux with KWin (`--session kwin`) when available. Confirm the target window is in the workspace before sending input. Use the user's desktop only when asked. When finished, stop only the workspaces you created.

## Implementation and review

Check whether current behavior already meets the request. Before adding a mechanism, identify what existing primitives cannot do. Prefer the simplest resulting system that meets the requested outcome and preserves required behavior. Avoid speculative abstractions, configuration and fallbacks.

Verify the change. Keep tests that protect meaningful behavior and document decisions whose rationale isn't apparent from the code.
