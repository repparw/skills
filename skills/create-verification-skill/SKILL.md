---
name: create-verification-skill
description: "Only on explicit request. Create a project-local verification skill from a real executable check."
disable-model-invocation: true
---

# Create a project verification skill

Use only on request. Load `writing-for-agents` and follow the repository's guidance for agent instructions. Look for an existing verification skill first. If it covers the same behavior, update it within the requested scope instead of creating a duplicate.

## Discover a real check

1. Read the relevant source, tests, CI entry points and documented commands. Identify the interface a user or downstream program relies on.
2. Choose a concrete input and the observable result that would prove the claim. Identify a plausible wrong result the check must catch.
3. Find the cheapest faithful way to exercise that interface. Prefer a project command, fixture, or existing test. For declarative configuration, evaluate the effective value or inspect the built artifact. A live rollout is a separate operation.
4. Try the check in isolation. Record prerequisites, readiness signals and any need for credentials or a specific platform. Use disposable data and leave external systems unchanged unless the user authorized changes.

## Write the procedure

Use the project's skill directory, defaulting to `.agents/skills/verify-<target>/SKILL.md`. Match the frontmatter name to the directory. Give the description a narrow trigger that names the target and the changes it verifies.

Include working commands with their starting directory, how to tell the intended instance is ready, the action to take, the expected observation and the failure signal. State what the check cannot prove. For an interactive UI use stable roles or labels. For a CLI check the exit status and resulting state. For a service check the visible response and relevant side effects.

Link to existing test code. Add a helper only for work that needs scripting, show its invocation and verify it runs. Put optional scenarios in plain Markdown references when their prerequisites differ. Avoid copying source inventories.

## Validate the instructions

Follow the new procedure from a clean starting state. Show that the check distinguishes success from a wrong result using a safe negative control where practical. Confirm that cleanup removes only resources created by this run. Keep requested evidence outside the checkout and redact secrets.

Report the path, observed results and anything blocked. Keep product fixes, deployment, scheduling and PR creation outside this task unless requested.
