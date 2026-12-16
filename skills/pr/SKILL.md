---
name: pr
description: "Open a PR, including upstream or cross-repository pull requests, or draft or revise a PR description."
---

# Prepare or open a pull request

For a request to draft or revise text, return the body and stop. Publish only when asked to open or update a PR. Open a draft PR only when the user asks for one.

Read the original goal, the diff against the actual base, the verification results and the repository's PR template. Preserve required sections and existing human context. Keep the body short. Check examples, links and attachments for private data. Preserve literal commands and quotes. If there is no template, use the following three sections.

## Why

Open with the problem and who encounters it. Explain the change in terms a reviewer can verify. For a large diff, point to the best starting point and distinguish mechanical edits from behavior changes. If a diagram clarifies the change, pick one of the [summary examples](references/summary.md).

## Verification

Give the smallest convincing before and after. Use the reproducer and observed output, a failing then passing test, or screenshots for visible changes. Distinguish local testing, CI and live deployment. Report gaps honestly.

## Risk and rollback

Identify affected callers or systems, compatibility concerns and whether the change can be reversed. Give the recovery step when it matters. Skip empty sections if the repository allows it.

## After opening a PR

Return the full PR URL. In T3 Code, a delegated child reports the URL, head SHA and check and review state to its parent and stops.

In the top-level T3 thread, watch each new non-draft PR unless the user opts out. Include PRs opened by children and PRs from forks. After the last push, call `watch_pull_request` with the full URL and `until: "checks"` for each PR before ending the turn. Preserve any longer watch already requested. If T3 cannot start a watch, report which PR is unwatched.

Watching checks alone grants no permission to merge, address reviews or push further changes.
