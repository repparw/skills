---
name: review
description: "Review a diff, PR or design, stress-test a proposed change, synthesize a council review, or clean up a diff on explicit request."
---

# Review a change

For an explicit cleanup request, use the [deslop playbook](references/deslop.md). Otherwise default to read-only findings. Separate requested edits from review, and keep publication, approval and merging within the user's instructions.

Read the original request, project constraints and acceptance criteria before the author's explanation. Compare the actual base and head, including tests, changed callers and generated artifacts. Name the observable promise most likely to break.

## Choose one mode

- **Standard** is the default. Make one independent pass. Trace a changed path to its consumer. Check the expected result, the failure path and whether the tests could pass with the bug present. Flag complexity when it hides a concrete maintenance risk.
- **Adversarial** applies to a requested stress test or a risky invariant. Try to falsify the central assumption. Exercise a counterexample such as a duplicate delivery, reordered response or old client. Follow effects beyond the diff. Use a safe reproducer or a precise code trace. Separate unresolved hypotheses from demonstrated defects.
- **Council** is for an explicit request for independent perspectives on a contested decision. Give authorized reviewers the same requirements and evidence without sharing verdicts. Use distinct model families when requested and available. Ask each for the strongest objection and a test that could change their view. Resolve disagreement with evidence. Report dissent and any missing perspective. Never present one model's simulated opinions as independent reviews.

Follow the host's delegation rules. A mode alone grants no permission to start agents. If working alone, state that limit when independence was requested.

## Return actionable findings

Lead with the highest-impact defect. For each blocker, compare the trigger on base and head. Say whether the patch introduces the defect, exposes it in a new case or leaves it unchanged. Flag uncertainty. Explain how an existing defect blocks the requested behavior.

Give the location, trigger, user-visible consequence, evidence and smallest fix or discriminating test. Combine duplicates and omit taste preferences. If nothing material surfaced, say so and name the residual verification gaps.
