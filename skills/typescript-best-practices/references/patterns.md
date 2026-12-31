# TypeScript patterns

Use the project's existing conventions for the patterns below.

## Branded types

Brand primitives so they can't be mixed up. Validate once at the boundary. Downstream code trusts the type.

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) throw new Error(`Invalid agent id: ${input}`);
  return input;
}

function focusAgent(id: AgentId): void {
  /* input is trusted */
}
```

## Discriminated unions

Use a shared field with a distinct literal for each variant. This ties the required payload to the state.

```ts
type DiffState =
  | { kind: "loading" }
  | { kind: "ready"; diff: GitDiff }
  | { kind: "error"; error: string };
```

## Constructive modeling

A non-empty tuple guarantees index zero. A computed index still needs a bounds check. Narrow once where empty input is handled.

```ts
type NonEmpty<T> = readonly [T, ...T[]];

function isNonEmpty<T>(items: readonly T[]): items is NonEmpty<T> {
  return items.length > 0;
}

function first<T>(items: NonEmpty<T>): T {
  return items[0];
}
```

Keep a plain array for operations such as summing from zero. If absence is a valid result, return `T | undefined`.

A plain `number` admits negative durations, infinity and `NaN`. Validate the duration before constructing a range.

```ts
type DurationMs = number & { readonly __brand: "DurationMs" };
type TimeRange = { start: Date; durationMs: DurationMs };

function isDurationMs(value: number): value is DurationMs {
  return Number.isFinite(value) && value >= 0;
}
```

## `unknown` over `any`

Treat external data as `unknown`. Narrow before use.

```ts
function readFoo(input: unknown): unknown {
  if (typeof input === "object" && input !== null && "foo" in input) {
    return input.foo;
  }
  return undefined;
}
```

External sources include RPC payloads, `JSON.parse`, `postMessage`, IPC, file contents, environment variables, database results.

## Schemas before hand-rolled guards

Reuse the repository's schemas for validation and derive the TypeScript type from the schema.

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

Use `safeParse` when failure is an expected branch. Where no schema library exists, a small guard can avoid a new dependency.

## Type assertions

A type assertion skips runtime validation. Check the complete shape before trusting an external value.

When the type comes first, annotate the validator with the type it proves. The compiler then rejects a validator that proves less than the type. Remove `name` from the object below and the assignment fails to compile.

```ts
import { z } from "zod";

type User = { id: string; name: string };

const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

## Type guards

Checking the discriminant is enough here because the input is already a validated `Shape`.

```ts
function isCircle(s: Shape): s is Shape & { kind: "circle" } {
  return s.kind === "circle";
}
```

Prefer discriminant narrowing when possible.

## Exhaustiveness

In default arms, assign the discriminant to a `never`-typed local.

```ts
// Value-returning switch
function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    default: {
      const _exhaustive: never = s;
      return _exhaustive;
    }
  }
}

// Void switch
function handle(s: Shape): void {
  switch (s.kind) {
    case "circle":
      drawCircle(s);
      break;
    case "rect":
      drawRect(s);
      break;
    default: {
      const _exhaustive: never = s;
      void _exhaustive;
    }
  }
}
```

Return-style in value-returning switches, void-style in statement switches.

## `satisfies` and literal types

`satisfies` checks assignability. A mutable property can still widen to `string`. Use a const assertion to retain the literal here.

```ts
type Config = { theme: string; cols: number };
const config = { theme: "dark", cols: 3 } as const satisfies Config;
const dark: "dark" = config.theme;
```

## Boundary validation

Follow the wire contract for unknown fields and version handling. Handle malformed persisted data at the read boundary.

## Schema-derived types

When a `.proto`, OpenAPI spec, GraphQL schema, or database migration already defines a shape, derive from the generated types instead of duplicating them.

```ts
import type { ChecksMessage } from "<generated module>";
function renderChecks(s: Pick<ChecksMessage, "totalCount" | "checks">) {
  /* ... */
}
```

Reach for `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, `typeof` before writing a new interface.

## Object arguments

When adjacent parameters have the same type, the compiler can miss a swap. Name the coordinates at the call site.

```ts
openFile(uri, { line: 10, column: 1 });
```
