---
name: diagnosing-bugs
description: "Diagnose a hard bug, intermittent failure or performance regression by building a reproducible check."
---

# Diagnose a bug

## Establish a signal

Identify the user's exact symptom and the expected behavior. Build the cheapest check that can distinguish the two. Try a focused test, CLI fixture, local HTTP request, existing UI test, sanitized trace replay or a small harness. When a human action is essential, adapt a scratch copy of the [observation script](scripts/hitl-loop.template.sh). Leave authentication to the user.

Keep captures local. Redact credentials, headers, personal data and tokens before sharing evidence. Use disposable inputs. Avoid replaying an external write.

Run the check against the affected revision. Confirm that it fails for the reported reason. For intermittent bugs record the trigger count, failure count, environment and seed. Bound retries and avoid stressing shared services. For performance regressions establish a baseline with `benchmark-checklist`.

## Narrow the cause

Minimize the scenario one change at a time. Keep the original reproducer. If a known good revision exists, compare the same input on both revisions or bisect in an isolated checkout.

List plausible causes in order of likelihood. Give each a prediction that distinguishes it from the others. Change one variable, observe the result and update the ranking. Inspect the boundary where actual state first diverges from expected state. Prefer a debugger, then narrowly scoped temporary logs with a unique tag. If multiple failed attempts share an assumption, test it directly.

If reproduction is blocked, use available evidence to bound the failure. Clearly separate hypotheses from verified facts. Identify the smallest missing input or access needed to confirm the cause.

## Verify the correction

For a diagnosis-only request, report the cause, evidence and proposed check without editing. Otherwise, turn the reproducer into a failing regression test where the real interface is available. A concurrency bug needs the relevant competing operations. A single isolated call may miss it.

Fix the first incorrect decision. Run the regression test, the original scenario and a nearby unaffected case. Repeat the comparable trials for intermittent failures. Remove temporary logs and scratch resources. Report the cause, before and after evidence, and any remaining uncertainty.
