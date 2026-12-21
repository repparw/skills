---
name: unslop
description: "Write or edit technical docs, procedures, PR descriptions, issue reports and work messages. Use STE100 principles for English. Use writing-for-agents for agent instructions."
---

# Write for the reader

Identify who will read this and what they need to do or decide. Follow the repository's documentation policy and required templates. Preserve the author's meaning, voice and degree of certainty. Leave code, commands, identifiers and direct quotations intact when editing prose.

## Choose the structure

- For a procedure, put prerequisites and warnings before the affected action. Give commands in execution order, the expected result and a recovery path for meaningful failures.
- For a tutorial, give the learner a concrete goal and a visible checkpoint after each stage.
- For reference, mirror the interface readers look up. Check defaults and examples against current source or command help.
- For a decision or explanation, lead with the choice, the constraint that drove it and the tradeoff. Link to evidence and give a condition for revisiting it.
- For a PR or issue, state the user-visible problem, the smallest reproducer or before-and-after evidence, and what remains unverified.

## Use Simplified Technical English

Apply ASD-STE100 principles by default when writing in English. Keep the tone natural for the audience.

- Choose familiar, literal words for international readers. Prefer “start the build” to “kick off the build.” Keep precise technical terms and exact interface labels.
- Use one term for each thing and one meaning for each term. Replace “clear the queue” with “delete the pending jobs” only if the source confirms that meaning.
- Prefer active voice and one idea per sentence. Aim for up to 20 words per instruction and 25 per descriptive sentence. Keep conditions with the actions they govern.
- In procedures, put the condition first. Give one action per step unless the actions must occur together.

When the user asks to learn vocabulary, explain a word choice from the edit in a separate chat note. Show the original phrase, the revision and the difference in meaning. Keep the note out of the deliverable.

Before calling a word approved, check its meaning and part of speech in the [ASD-STE100 dictionary](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf#page=137). Claim compliance only after checking the full text against the writing rules and dictionary, including permitted technical terms.

## Check the result

Name the actor, action and observable result. Replace claims like "improves reliability" with what failed and how the change prevents it. Keep uncertainties visible and distinguish observations from predictions.

Cut generic introductions, praise, repeated summaries, filler, invented jargon and unsupported comparisons. Keep the qualification beside the claim it limits.

Read the result once as someone unfamiliar with the change. Check that links resolve, a procedure names the correct starting state, and every consequential claim has support. Flag stale commands separately when only prose edits were requested.
