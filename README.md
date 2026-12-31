# Personal agent skills

I use these skills in T3 Code with Codex, OpenCode and Antigravity. [My Nix configuration](https://github.com/repparw/nix/blob/main/modules/aspects/ai/skills.nix) pins this repository and links each directory under [skills](skills) into `~/.agents/skills/`. To install one independently, copy its whole directory, including any references, scripts and provider settings.

The [base instructions](instructions/base.md) apply across projects. Codex and OpenCode also use the [communication rules](instructions/communication.md).

## Choosing a skill

- **Design and review.** Use `architect` to compare designs and prototype a disputed assumption. Use `review` for standard, adversarial or council review. Ask for cleanup explicitly to use its deslop playbook.
- **Verification.** Use `diagnosing-bugs`, `tdd`, `control-ui`, `benchmark-checklist` or `typescript-best-practices` for focused work. Use `codify` to enforce an invariant or create or update a project verification skill.
- **Continuity.** Say “status” or use `$ketchup` for a thread update. When you ask about past work, `ketchup` uses its [recall playbook](skills/ketchup/references/recall.md) to recover missing context and recommend whether to continue, rework or drop it. Use `show-me-your-work` for a local decision trail and `retro` to find recurring friction.
- **Writing.** Use `pr` to draft a PR body, `unslop` for technical prose and [UI text](skills/unslop/references/microcopy.md), `writing-for-agents` for agent instructions and `bro` for a plain-language restatement.
- **Automation.** Use `t3-workflows` on request. T3 owns orchestration and model selection. This catalog ships authoring guidance. Workflow definitions stay editable on the target server.

## Updating

[upstream.json](upstream.json) records the source revisions and paths for the adaptations. The [weekly workflow](.github/workflows/upstream.yml) proposes changes to selected skills in one PR and lists new skills in its report. It leaves open proposals untouched. Run it manually after merging to catch up.

Review the original patches in the workflow artifact before merging. The updater merges clean edits to existing Markdown files. A draft flags conflicts, changes to folded sources, and other files that need a manual decision. Merging accepts the proposed revisions as the next baseline, including changes you chose to skip. Keep the upstream [license notices](LICENSES) and [PR credits](skills/pr/CREDITS.md).

The [workflow API reference](skills/t3-workflows/references/api.md) comes from T3 Code v0.1.16, with its skill frontmatter removed. Review upstream changes against the installed server before updating this reference. The updater keeps those changes separate from the local entry point.

Run `python3 check.py` and `python3 -m unittest` with PyYAML installed. To check an installation's structure, invocation settings and links, run `python3 check.py ~/.agents/skills`. An older catalog can pass. From the revision Home Manager should have installed, run `diff -qr skills ~/.agents/skills` to check the contents. A match prints nothing.
