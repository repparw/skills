---
name: t3-workflows
description: "Author, run or debug a T3 Code workflow when the user requests one. Includes per-step model selection, hot reload and recovery."
---

# Work with a T3 Code workflow

Use only for requested T3 workflow work. Check the target server, its installed version, and whether Workflows is enabled. Check existing definitions and runs before creating a duplicate. Match the requested scope. A request for a definition alone leaves it unstarted and without automatic triggers unless requested.

Read the relevant section of the [upstream API reference](references/api.md) for exact schemas and examples. Check the installed CLI help when versions differ. Examples contain triggers and sample projects. Adapt them before use.

## Iterate locally

Write erasable TypeScript to the target server's workflow directory, normally `~/.t3/workflows/` or `T3CODE_WORKFLOWS`. T3 reloads top-level definitions on save. Verify the new version loaded. A failed edit can leave the old definition active. Editing imported helpers requires a server restart.

Use a manual trigger for a one-off. Put deterministic work in code steps and reserve agent steps for judgment. The body replays. Keep I/O inside steps, give each step a stable unique name, and make retries safe. Preserve versions with unfinished runs.

## Select a model for a new agent step

Omit `model` to inherit the effective project default, which normally comes from the environment. Check the target server's available providers and the user's cost constraints before overriding it. Pass a current selection as input when different steps need different models. For example, inside a workflow body with a validated input and two task briefs, use the following calls.

```ts
const { agent } = T3
yield* agent("inspect", { project, brief: inspectBrief })
yield* agent("review", { project, brief: reviewBrief, model: payload.reviewModel })
```

Here `payload.reviewModel` contains `instanceId`, `model`, and optionally `options` as an array of `{ id, value }` pairs. A continuation uses its existing thread. Use a new thread for a different selection. Report unavailable choices and respect explicit cost limits.

## Verify and recover

For an authorized test, start with disposable input and a unique run key. Inspect the run and resulting thread selections. Check the observable output and retry behavior before enabling any requested schedule. On failure, inspect the failed step and existing side effects before resuming. Report the server, definition version, run state and any unresolved failure.
