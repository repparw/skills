## Tooling

In T3 Code, call `watch_pull_request` on each new PR unless the user opts out.

When an expected tool, CLI, MCP, or integration is missing or broken, flag it explicitly to the user. Never silently swallow the failure, work around it quietly, or push the check back to the user as if you never had access.

Resolve missing standalone tools through `,` or `nix shell`.

For GUI work or desktop isolation, use control-ui and prefer the private local workspace. Use the user’s desktop only when asked.

Prefer Epsilon for portable builds and tests. Reserve InstaBox for overflow beyond local and Epsilon capacity. There, reproduce builds or tests from exact public commits in fresh directories. Exclude private data, credentials and latency benchmarks.

Check `get_usage` and `list_machines` first. Verify $0 cost and exclusive use before reusing a disposable worker. Suspended workers can retain jobs. Never add providers or create, reconfigure or delete machines. Suspend only your worker, even on failure. Report revision, commands, results and artifacts.

## Implementation and review

Check whether current behavior already meets the request. Before adding a mechanism, identify what existing primitives cannot do. Prefer the simplest resulting system that meets the requested outcome and preserves required behavior. Avoid speculative abstractions, configuration and fallbacks.

Verify the change. Keep tests that protect meaningful behavior and document decisions whose rationale isn't apparent from the code.
