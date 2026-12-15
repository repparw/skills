# Personal agent skills

I use these skills in T3 Code with Codex, OpenCode and Antigravity. [My Nix configuration](https://github.com/repparw/nix/blob/main/modules/aspects/ai/skills.nix) pins this repository and links each directory under [skills](skills) into `~/.agents/skills/`. To install one independently, copy its whole directory, including any references, scripts and provider settings.

## Choosing a skill

Use `poteto-mode` to opt into extra engineering checks for a task. It loads references as needed. There is no session hook. Use `recall` to catch up without changing anything, `retro` to identify improvements, and `bro` for a plain-language restatement.

The `pr` skill drafts a description. A draft request leaves the remote PR untouched. Verification skills belong in the project that owns the behavior. This collection includes the tools to create and maintain them.

## Updating

[upstream.json](upstream.json) records the source revisions and paths for the adaptations. Review individual changes before importing them. Keep the upstream [license notices](LICENSES) and [PR credits](skills/pr/CREDITS.md).

Run `python3 check.py` with PyYAML installed. The check compares the catalog with its sources, validates invocation settings, and checks local references. To test a Home Manager installation, pass its skill directory as the first argument.
