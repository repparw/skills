# Skill mechanics

Give each independent task a descriptive directory and a matching `name` in `SKILL.md`. In `description`, state the task and the condition for using it. Models may see only the name and path initially.

## Choose how it starts

For automatic selection, describe a concrete event such as drafting a PR body. Include an exclusion when a nearby task is easy to confuse with it. Test both prompts.

For explicit selection, name the request in the first instruction and keep the description clear about its scope. Set `disable-model-invocation: true` in frontmatter for OpenCode and set `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex. Antigravity can still select a matching description. Check the user's intent in the body. Invocation settings do not grant authority for side effects.

## Keep the entry point small

Keep the common steps in the main file. Put optional examples and checks in `references/*.md` and link them where a decision requires them. Reserve `SKILL.md` for discoverable entry points. Test relative links from the installed directory.

Use a router only for an explicit workflow with a clear stopping point. It should select the checks needed for the task and respect the user's scope. Avoid loading every sibling skill or installing a session hook.
