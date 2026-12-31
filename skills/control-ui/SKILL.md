---
name: control-ui
description: "Operate a desktop app in a private Linux workspace, hand off a browser tab, verify a UI interaction, or write a Playwright regression test."
---

# Operate or test a user interface

Respect host and model restrictions and the user's browser and recording preferences. For a benchmark, report each runner's result separately. Distinguish a model refusal from a tool denial, a timeout or a site verification error.

## Choose the target

- For shared work in T3 Preview, check `preview_status` first. Reuse the matching tab. Use `preview_open` when no tab can be automated.
- For local automated verification, prefer the project's own verification skill or existing browser tests when the host allows them. Check the app's actual launch command, build and readiness signal.
- For new Linux desktop tasks, prefer `agent-workspace-linux` when available. Apps retain access to the user's files and network. Use a dedicated workspace ID and verify the target window appeared there before sending input. Single-instance apps can redirect to the host.
- For Electron, use a supported test launch or a disposable profile. If debugging is required, bind to loopback and isolate the test instance. Avoid attaching to a personal profile.

Select the page by its URL and a stable landmark, role, or app-specific attribute. If several pages match, resolve the ambiguity before interacting. For tests, use disposable data. A request to test a form does not authorize sending it to a real recipient.

## Hand control to the user

For human verification, offer takeover in the same tab when available. In T3, use a native input request with the owning thread link, tab name and exact action. Keep the tab open across turns while the handoff is pending. A timeout leaves the task unresolved.

If the runner offers no takeover, report where it stopped. Check for a resumable draft before recreating a form. If switching browsers needs authorization, explain what must be repeated and ask through native input.

Verification can submit automatically. Check for confirmation before rebuilding or retrying after a submission attempt. If delivery remains uncertain, report it as unconfirmed and leave Submit alone.

## Test an interaction

1. Record the starting state and the observable result that would establish success. Reproduce the bug before editing when feasible.
2. Use a fresh accessibility snapshot to choose the target. Prefer role and label over coordinates. After each navigation or structural change, refresh the snapshot and reacquire the element.
3. Exercise the real interaction, including focus, keyboard, viewport or scrolling conditions that matter. Wait for the expected state change. Check the resulting UI and any relevant effect after reload.
4. On failure, inspect the narrowest useful signal. Check console errors, failed requests or layout bounds. Capture traces only when they are necessary and safe to retain.
5. Repeat under the same conditions after the change. Report the observed difference and any untested cases.

Avoid exposing personal data in screenshots, traces or output. Preserve requested evidence first. Close only tabs, processes and workspaces you created and the user no longer needs.

## Graduate a stable flow to a regression test

When the expected behavior is settled and tests are in scope, turn the smallest useful interaction into a test in the project's existing browser suite. Prefer Playwright where the project uses it. During exploration, keep a short reproduction and defer unstable assertions.

Start with an isolated fixture and the suite's normal authentication setup. Replace recorded coordinates and delays with roles, accessible names and assertions that wait for visible state. For a saved preference, change it, reload the page, and assert that the control retained its value. Discard incidental clicks, session tokens and personal test data.

Run the focused test against the broken and fixed behavior when feasible. Confirm the failure is the missing outcome, then repeat from clean state. Use the existing test command for future regression checks. Report the test path, command and any remaining manual observations. A verification-only request gets the reproducer without repository edits.
