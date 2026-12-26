## Tooling

In T3 Code, call `watch_pull_request` on each new PR unless the user opts out.

When an expected tool, CLI, MCP, or integration is missing or broken, flag it explicitly to the user. Never silently swallow the failure, work around it quietly, or push the check back to the user as if you never had access.

Resolve missing standalone tools through `,` or `nix shell`.

For GUI work or desktop isolation, prefer the existing private local workspace via the control-ui skill. Use the user’s desktop only when asked. For portable builds and tests, prefer Epsilon when it has suitable capacity.

Use InstaBox only for overflow when local and Epsilon capacity is insufficient. Limit it to reproducible builds or tests of exact public commits in fresh directories. Never transfer private data or credentials, run latency benchmarks, share a worker, or add providers.

Check `get_usage` and `list_machines` first. Reuse an existing disposable worker only after verifying $0 cost and exclusive use. Suspended workers can retain jobs. If unsure, skip InstaBox. Never create, reconfigure or delete machines. Report the revision, commands, results and relevant artifacts. Suspend only your allocated worker, even on failure.

## Implementation and review

Check whether current behavior already meets the request. Before adding a mechanism, identify what existing primitives cannot do. Prefer the simplest resulting system that meets the requested outcome and preserves required behavior. Avoid speculative abstractions, configuration and fallbacks.

Verify the change. Keep tests that protect meaningful behavior and document decisions whose rationale isn't apparent from the code.
