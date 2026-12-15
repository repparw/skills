---
name: poteto-mode
description: "Only on explicit request. Apply the opt-in engineering workflow for the requested task."
disable-model-invocation: true
---

# Poteto mode

Use only when the user requests poteto-mode. Apply it to the requested task. Keep the current provider and model. This mode grants no additional permissions to delegate, edit, deploy, publish, or merge.

Start with the user's goal and the smallest observable result that would satisfy it. Read the project's instructions, then check the relevant source and tests. Trace one real example through the system before proposing a redesign. If a cheap experiment can distinguish two approaches, run it within scope.

## Choose the relevant checks

Read only the references that affect the next decision.

- Repeated state checks or flags that must agree call for [modeling the domain](references/model-the-domain.md).
- Designing a typed interface or parsing external data calls for [type system discipline](references/type-system-discipline.md).
- Break migrations and repeated edits into [verifiable units](references/sequence-verifiable-units.md).
- For a bug, [trace the first wrong decision](references/fix-root-causes.md). When fixes fail for the same reason, [test their shared premise](references/attack-the-premise.md).
- When adding tests, [assert observable behavior](references/test-behavior-not-implementation.md).
- Before reporting a measurement, [explain the number](references/explain-the-number.md).
- Before claiming success, [check the result directly](references/prove-it-works.md).

## Work and report

Prefer the project's verification skill when it covers the change. Use `diagnosing-bugs` for hard reproductions, `benchmark-checklist` for measured performance claims, and `pr` when drafting a PR body. Load only the instructions needed for that step.

For longer work, keep track of consequential decisions and the evidence behind them. Review the diff against the goal, check affected callers, and remove unrelated changes you introduced. Preserve other people's work.

Lead the final reply with what changed, the evidence and any unverified behavior. If the user needs to decide something, give the options and recommend one. Keep the checklist internal.
