---
name: architect
description: "Design a module boundary, API or state model, compare competing designs, or scope an exploratory prototype."
---

# Design a boundary

Trace one real caller through the current implementation. Identify who owns the data, which transitions are legal, and the costliest decision to reverse. State the observable behavior every design must preserve. Resolve questions from existing code and tests first. Ask only when a missing product decision changes the design.

For a familiar change, follow local precedent and show the smallest useful interface with a caller and a failure case. Skip the comparison if the tradeoff is clear.

## Compare competing constraints

When there is a real choice, derive opposing priorities from the problem. Give each proposal the same required behavior and a different priority. For a reconnecting device, one design could minimize stale reads while another minimizes round trips. Require each to explain what happens when a command succeeds but its acknowledgement is lost.

Sketch the contract, state owner and example call for each independently. If separate designers are authorized, give each only the shared requirements and its own priority. Reject options that violate a requirement or differ only in naming.

Compare the surviving options against the same observed failure, migration cost and likely next change. Recommend one and name the evidence that would reverse the choice. If a requested prototype or an unresolved runtime question calls for runnable evidence, use the [prototype playbook](references/prototype.md).

For design alone, stop at the recommendation. Keep implementation and committed design records within the requested scope.
