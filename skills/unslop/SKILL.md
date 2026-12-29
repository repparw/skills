---
name: unslop
description: "Write, edit or review product UI text, technical docs, operator procedures, PR descriptions and issue reports. Use writing-for-agents for agent instructions."
---

# Write for the reader

For product UI text such as button labels, dialogs and error messages, follow [Better Microcopy](references/microcopy.md). The guidance below applies to prose.

Identify who will read this and what they need to do or decide. Follow the repository's documentation policy and required templates. Preserve the author's meaning, voice and degree of certainty. Leave code, commands, identifiers and direct quotations intact when editing prose.

## Choose the structure

- For a procedure, put prerequisites and warnings before the affected action. Give commands in execution order, the expected result and a recovery path for meaningful failures.
- For a tutorial, give the learner a concrete goal and a visible checkpoint after each stage.
- For reference, mirror the interface readers look up. Check defaults and examples against current source or command help.
- For a decision or explanation, lead with the choice, the constraint that drove it and the tradeoff. Link to evidence and give a condition for revisiting it.
- For a PR or issue, state the user-visible problem, the smallest reproducer or before-and-after evidence, and what remains unverified.

## Edit the prose

Apply ASD-STE100 principles by default for English, keeping the tone natural rather than strictly compliant. If asked to explain vocabulary, put the word-choice note in chat, outside the deliverable.

Name the actor, action and observable result. Replace claims like "improves reliability" with what failed and how the change prevents it. Keep uncertainties visible and distinguish observations from predictions.

Cut generic introductions, praise, repeated summaries, filler, invented jargon and unsupported comparisons. Use one name for each thing. Split sentences that hide conditions or make the reader backtrack. Keep the qualification beside the claim it limits.

Read the result once as someone unfamiliar with the change. Check that links resolve, a procedure names the correct starting state, and every consequential claim has support. Flag stale commands separately when only prose edits were requested.
