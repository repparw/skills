---
name: pr
description: "Draft or revise a pull request body using the repository template and evidence. No publishing or review actions."
---

# Draft a pull request

Use when writing a PR description. A request for a draft authorizes text preparation only. Keep creation, publication, updates, monitoring and merging separate.

Read the original goal, the diff against the actual base and the verification results. Check the target repository's contribution guidelines and PR template, including when submitting from a fork. Follow its requirements for scope, issue references, verification and disclosures. Preserve required sections and existing human context. If there is no template, use the following structure.

## Why

Open with the problem and who encounters it. Explain the change in terms a reviewer can verify. For a large diff, point to the best starting point and distinguish mechanical edits from behavior changes. If a diagram clarifies the change, pick one of the [summary examples](references/summary.md).

## Verification

Give the smallest convincing before and after. Use the reproducer and observed output, a failing then passing test, or screenshots for visible changes. Distinguish local testing, CI and live deployment. Report gaps honestly.

## Risk and rollback

Identify affected callers or systems, compatibility concerns and whether the change can be reversed. Give the recovery step when it matters. Skip empty sections if the repository allows it.

Check for private data in examples, links and attachments. Keep the body short. Preserve literal commands and quotes when editing prose.
