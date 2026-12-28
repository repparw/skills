---
name: control-ui
description: "Operate a desktop app in a private Linux workspace, verify a UI interaction, or turn a stable browser flow into a Playwright test."
---

# Verify a user interface

Respect the user's browser and recording preferences. Avoid starting a browser for unrelated work.

## Choose the target

- For shared browser work in T3, follow the current host's preview instructions. Check `preview_status` first. Use `preview_open` when no tab can be automated. Prefer `preview_snapshot` and fresh element references. Leave user-owned tabs alone.
- For local automated verification, prefer the project's own verification skill or existing browser tests when the host allows them. Check the app's actual launch command, build and readiness signal.
- For Electron, use a supported test launch or a disposable profile. If debugging is required, bind to loopback and isolate the test instance. Avoid attaching to a personal profile.

Select the page by its URL and a stable landmark, role, or app-specific attribute. If several pages match, resolve the ambiguity before interacting. Use disposable data. A request to test a form does not authorize sending it to a real recipient.

## Private Linux desktop

For new desktop tasks, prefer the `agent-workspace-linux` CLI when available. Apps still run as the user and can access their files and network. If the task needs an existing host window, confirm the user asked for desktop control before touching it.

1. Run `agent-workspace-linux doctor` and `agent-workspace-linux workspace list`. Choose an unused ID for this task. Keep the same ID across commands.
2. Start and inspect the workspace. Replace `PROGRAM` and its arguments with the app command. The Nix package defaults to KWin. Use `--session x11` on start when X11 is needed.

   ```sh
   id="ui-$(date +%s)-$$"
   agent-workspace-linux workspace start --id "$id" --ack-hidden-workspace
   agent-workspace-linux workspace launch --id "$id" --wait-window -- PROGRAM
   agent-workspace-linux workspace windows --id "$id"
   ```

3. Match the app and window title in that list. A single-instance app can redirect to the host. If the window is missing, stop before sending input. Use a disposable profile if supported.
4. Set `win` to the returned window ID. Inspect the screenshot before choosing an action. Use window-relative coordinates for `click-window` and `type-window` for text. Refresh the screenshot after changes and reacquire the ID if the window changes.

   ```sh
   path="$(mktemp -d)/window.png"
   agent-workspace-linux workspace screenshot-window --id "$id" --window "$win" --output "$path"
   ```

5. Unless asked to keep the app running, stop only the workspace you created with `agent-workspace-linux workspace stop --id "$id"`. This closes its apps. Preserve requested artifacts first.

## Run the interaction

1. Record the starting state and the observable result that would establish success. Reproduce the bug before editing when feasible.
2. Use a fresh accessibility snapshot to choose the target. Prefer role and label over coordinates. After each navigation or structural change, refresh the snapshot and reacquire the element.
3. Exercise the real interaction, including focus, keyboard, viewport or scrolling conditions that matter. Wait for the expected state change. Check the resulting UI and any relevant effect after reload.
4. On failure, inspect the narrowest useful signal. Check console errors, failed requests or layout bounds. Capture traces only when they are necessary and safe to retain.
5. Repeat under the same conditions after the change. Report the observed difference and any untested cases.

Avoid exposing personal data in screenshots, traces or output. Close only tabs and processes created for this check, subject to the host's instructions. Preserve requested evidence.

## Graduate a stable flow to a regression test

When the expected behavior is settled and tests are in scope, turn the smallest useful interaction into a test in the project's existing browser suite. Prefer Playwright where the project uses it. During exploration, keep a short reproduction and defer unstable assertions.

Start with an isolated fixture and the suite's normal authentication setup. Replace recorded coordinates and delays with roles, accessible names and assertions that wait for visible state. For a saved preference, change it, reload the page, and assert that the control retained its value. Discard incidental clicks, session tokens and personal test data.

Run the focused test against the broken and fixed behavior when feasible. Confirm the failure is the missing outcome, then repeat from clean state. Use the existing test command for future regression checks. Report the test path, command and any remaining manual observations. A verification-only request gets the reproducer without repository edits.
