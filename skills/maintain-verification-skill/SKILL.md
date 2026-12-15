---
name: maintain-verification-skill
description: "Only on explicit request. Audit and refresh an existing project verification skill."
disable-model-invocation: true
---

# Maintain a project verification skill

Use only on request. Load `writing-for-agents`. Locate the requested project-local verification skill, its references and any helpers. If several match, use the target named by the user or ask which one. If none exists, report the missing coverage.

1. Compare the procedure with current source, tests, command help and recent changes. Trace the path from setup to the actual user-visible result. Check links and optional scenario files if present.
2. List each distinct behavior and its prerequisites. Combine compatible checks to reuse setup. For a CLI, isolate each invocation. For a long-lived service, confirm readiness before starting and again after unexpected behavior.
3. Exercise the documented checks with disposable state where possible. Compare the observed outcome to the intended contract. Separate a stale instruction, a broken helper, a product regression and an unavailable prerequisite. Record exactly what was blocked.
4. Correct demonstrated drift within the skill's directory if edits were requested or implied. Preserve a failing check that exposes a real regression and report the product issue separately. Respect read-only reviews.
5. Rerun changed instructions and helpers from the specified starting point. Check that each handles the failure mode it claims to catch. Clean up only resources this run created and retain requested evidence safely.

Report what you verified, what you changed, and which checks still lack evidence. Source inspection alone cannot establish live behavior. Leave PRs, schedules and deployments to separate user instructions.
