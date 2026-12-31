---
name: typescript-best-practices
description: "Design or review TypeScript types, data boundaries and narrowing in TypeScript code."
---

# TypeScript best practices

Follow existing project conventions. Check the affected package with its type checker and tests.

| Rule | Summary |
|------|---------|
| Discriminated unions | Use a shared literal field for mutually exclusive variants. Keep independent options optional. |
| Branded types | Distinguish easy-to-confuse primitives with the project's brand convention. Validate before branding. |
| Constructive modeling | Use shapes that enforce the invariant, such as `[T, ...T[]]` for non-empty arrays. Check value constraints at runtime. |
| Simplest total type | Keep `T[]` when empty input is valid. Otherwise require a non-empty tuple or model an absent result. |
| Boundary validation | Parse external data from `unknown`. Reuse the project's runtime schemas and infer types from them. |
| Narrowing | Prefer built-in narrowing. A custom guard must verify its entire claim. Validate assumptions before a necessary assertion. |
| Exhaustiveness | Check unhandled variants against `never` so new variants break the build. |
| `satisfies` | Check assignability. Add `as const` when exact literals and readonly properties are wanted. |
| Schema-derived types | Derive views of existing types with utilities such as `Pick` or `ReturnType`. |
| Object args | Name easily swapped arguments with an options object. |
| Tests | Prefer real dependencies when safe and practical. Check resource cleanup where relevant. |
| Diagnostics | Use the project's structured logger and include enough context to trace a failure. |

See [examples](references/patterns.md) for the affected pattern.
