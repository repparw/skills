---
name: codify
description: "Turn a recurring failure or explicit invariant into an enforced constraint, or create or refresh a project's verification procedure."
---

# Make a failure harder to repeat

Start from a correction, incident, counterexample or accepted retrospective finding. State the invariant, a violating input and a legitimate case that must keep working. Confirm which component owns it. If the rule is still disputed, surface the decision before enforcing it.

Pick the cheapest enforcement point that covers every relevant writer.

- Eliminate the invalid state or the second source of truth. Use a type or boundary parser for malformed inputs.
- Enforce shared invariants at the database or transaction boundary. For example, two writers can both pass a pre-insert lookup. Exercise the unique constraint with both writers.
- Use a lint or build check for a structural rule, a behavior test for an observable regression, or a property test for many input combinations.
- When the check needs a running system or human observation, use the [project verification procedure](references/verification.md). Keep deterministic work in executable project checks.

Reproduce the old failure safely, then show that the guard catches it for the intended reason and accepts the valid case. Vary the fixture independently of the implementation. A test that repeats the same assumed group name as the service can pass while the service fails. If historical code is unavailable, report what the negative control actually proves.

Run the existing verification path. Report where enforcement lives, the evidence and any bypasses. Remove redundant guidance only when the new check covers it.

Consider formal verification only for a concrete concurrency or state-machine failure that ordinary tests and database constraints cannot cover. Name the still-unchecked invariant and the smallest useful model before proposing extra tooling.
