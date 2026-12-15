---
name: deslop
description: "Only on explicit request. Clean up the current diff without changing behavior."
disable-model-invocation: true
---

# Clean up a diff

Use only for an explicit cleanup request. Determine the intended base and scope first. Separate this task's edits from existing work, including uncommitted changes.

Compare the changed lines with adjacent code. Look for repeated explanations, redundant checks on already validated data, casts that hide type errors, unnecessary catch blocks, and nesting that obscures the ordinary path. Preserve boundary validation, actionable errors, and comments explaining constraints or decisions.

Prefer deleting an unnecessary change to introducing a new abstraction. Stay within the requested diff. Report behavior changes or bugs separately. If the request is review-only, return findings without editing.

Inspect the resulting diff and rerun the focused checks. Report any uncertainty about behavior.
