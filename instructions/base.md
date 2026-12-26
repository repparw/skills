## Tooling

In T3 Code, call `watch_pull_request` on each new PR unless the user opts out.

When an expected tool, CLI, MCP, or integration is missing or broken, flag it explicitly to the user. Never silently swallow the failure, work around it quietly, or push the check back to the user as if you never had access.

Resolve missing standalone tools through `,` or `nix shell`.

## Overflow compute

Consider the InstaBox MCP for reproducible builds or tests of public repositories when local resources are tight or isolated Linux or GUI access helps. Stay local when faster or hardware-dependent. Never benchmark latency on a shared, throttled VM.

Call `get_usage` and `list_machines` first. Reuse an idle or suspended disposable worker only after confirming $0 cost under the existing free entitlement and exclusive use for this task. Suspension preserves processes. Never overlap workloads, use paid capacity, or create, reconfigure or delete machines. If unsure, stay local.

Fetch the exact public commit into a fresh directory. Transferring private repositories, credentials, personal or home data, or private artifacts requires separate approval. Return the revision, commands, results and relevant artifacts. Even on failure, suspend only the worker allocated to this task.

## Implementation and review

Check whether current behavior already meets the request. Before adding a mechanism, identify what existing primitives cannot do. Prefer the simplest resulting system that meets the requested outcome and preserves required behavior. Avoid speculative abstractions, configuration and fallbacks.

Verify the change. Keep tests that protect meaningful behavior and document decisions whose rationale isn't apparent from the code.
