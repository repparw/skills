---
name: control-ui
description: "Reproduce or verify a requested UI interaction with the available browser or project test tools."
---

# Verify a user interface

Use when asked to reproduce, inspect, or verify a UI interaction. Respect the user's browser and recording preferences. Avoid starting a browser for unrelated work.

## Choose the target

- For shared browser work in T3, follow the current host's preview instructions. Check `preview_status` first. Open a tab only when needed. Leave user-owned tabs alone.
- For local automated verification, prefer the project's own verification skill or existing browser tests when the host allows them. Check the app's actual launch command, build and readiness signal.
- For Electron, use a supported test launch or a disposable profile. If debugging is required, bind to loopback and isolate the test instance. Avoid attaching to a personal profile.

Select the page by its URL and a stable landmark, role, or app-specific attribute. If several pages match, resolve the ambiguity before interacting. Use disposable data. A request to test a form does not authorize sending it to a real recipient.

## Run the interaction

1. Record the starting state and the observable result that would establish success. Reproduce the bug before editing when feasible.
2. Use a fresh accessibility snapshot to choose the target. Prefer role and label over coordinates. After each navigation or structural change, refresh the snapshot and reacquire the element.
3. Exercise the real interaction, including focus, keyboard, viewport or scrolling conditions that matter. Wait for the expected state change. Check the resulting UI and any relevant effect after reload.
4. On failure, inspect the narrowest useful signal. Check console errors, failed requests or layout bounds. Capture traces only when they are necessary and safe to retain.
5. Repeat under the same conditions after the change. Report the observed difference and any untested cases.

Avoid exposing personal data in screenshots, traces or output. Close only tabs and processes created for this check, subject to the host's instructions. Preserve requested evidence.
