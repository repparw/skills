---
name: writing-for-agents
description: "Write or revise agent instructions, AGENTS.md files and skills."
---

# Write instructions for agents

Identify the decision the agent needs to make and what would go wrong without the instruction. For skills, read [skill mechanics](SKILL-MECHANICS.md) for invocation settings, layout and routing.

## Put guidance where it changes a decision

- Keep shared instructions short. Use the words people use in requests and the project uses in code.
- Keep common steps in order. Group each rule with its exceptions. Link optional detail at the step that needs it.
- Say when to follow a link and what it covers. List distinct triggers once. If agents miss a reference, improve the trigger before copying its contents.
- Keep one source of truth. Point to configuration or command help for discoverable facts. Record the rationale, convention or failure that a lookup would miss.

## Make completion observable

State the action, scope and evidence of completion. “List each changed model and the callers you checked” gives a reviewer a stopping point.

Prefer direct instructions. Keep explicit authorization limits beside the affected action and say what remains possible without approval.

If agents rush a step, clarify what counts as done. If later instructions still distract them, defer those instructions until the step is complete.

## Check the result

Try a request that should trigger the guidance and a nearby one that should skip it. Check what the agent reads, does and stops short of doing. Cut repetition and instructions that make no observable difference.
