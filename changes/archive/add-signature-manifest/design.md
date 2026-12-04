# Design: Signature Manifest

## The decision

`signature-manifest.toml` is the machine-readable member surface. It is a
tooling artifact, not a chapter: it carries no new normative text, and a module
chapter still governs where the two disagree. `signature-index.md` remains the
human view and is validated against the manifest.

The first version covers all thirteen modules' **constants and functions**.
Type members (`RegExp`, `Server`, `Command`, …) remain in their chapters and
are added by a later change. A pilot over `std::math`, `std::json`, and
`std::hint` validates the schema before the full manifest is written.

## Schema

```toml
version = 1

[[module]]
name = "math"
profile = "pure"

[[module.member]]
name = "PI"
kind = "const"
type = "float"

[[module.member]]
name = "abs"
kind = "fn"
params = ["number"]
ret = "number"

[[module.member]]
name = "random"
kind = "fn"
params = []
ret = "float"
capability = "entropy"

[[module.member]]
name = "black_box"
kind = "fn"
generics = ["T"]
params = ["T"]
ret = "T"

[[module]]
name = "os"
profile = "host"
capabilities = ["os", "fs"]

[[module]]
name = "http"
profile = "host"
capabilities = ["net"]
optional_capabilities = ["clock"]
```

| Field | Meaning |
|-------|---------|
| `module.name` | the module segment, e.g. `math` |
| `module.profile` | `pure` or `host`, matching `modules/README.md` § 1.1 |
| `module.capabilities` | a host module's required capabilities, e.g. `["os", "fs"]` |
| `module.optional_capabilities` | a host module's optional capabilities, e.g. `http`'s `clock` |
| `member.name` | the member name |
| `member.kind` | `const` or `fn` |
| `member.type` | a constant's type |
| `member.params` | a function's parameter types, in order |
| `member.ret` | a function's return type |
| `member.optional_tail` | how many trailing parameters may be omitted (default 0) |
| `member.capability` | a member-level capability inside a pure module, e.g. `entropy` |
| `member.generics` | type variables the member introduces, e.g. `["T"]` |
| `member.face` | whether the member is in the module's glob face (default true) |

Host modules are gated as wholes (`modules/README.md` § 1.1), so their
capabilities live on the module: `std::time` is `["clock"]`, `std::fs`
`["fs"]`, `std::io` `["io"]`, `std::net` `["net"]`, `std::http` `["net"]` with
optional `["clock"]`, `std::os` `["os", "fs"]`, and `std::process`
`["process"]`. `member.capability` is only for a pure module with a gated
member: `std::math` stays `pure`, and `random`/`random_int` carry
`capability = "entropy"`.

## Type vocabulary

`type`, `params`, and `ret` use the signature notation of `README.md` § 3.4:

- base: `bool`, `string`, `int`, `float`, `number`, `u8`, `u64`, `unit`,
  `never`, `any`, `unknown`, `Error`;
- nullable: `T?`;
- generic: `List<T>`, `Result<T, E>`, `Task<T>`;
- named std types: `Response`, `Server`, `Child`, `Command`, `RegExp`,
  `RegexMatch`, `RegexError`; their own members are out of scope, but the names
  appear in function signatures;
- type variables: a single uppercase letter (`T`, `U`) listed in
  `member.generics`;
- structural records: `{ field: type, … }`, written as in `README.md` § 3.4;
- unions: `T | U`, written as in `README.md` § 3.4; allowed for completeness,
  though the current module functions do not use one.

`black_box` is `generics = ["T"]`, `params = ["T"]`, `ret = "T"`. `spin_loop`
is `params = []`, `ret = "unit"`. `never` is used by `std::process::exit`; it
is part of the vocabulary.

`print` and `println` are `face = false`: `std::io` exports them, but the glob
face excludes them because their names belong to the prelude intrinsics.

## Optional parameters

`T?` is a **nullable type**, not an optional parameter. A parameter is optional
only through `optional_tail`, which counts that many trailing parameters that
may be omitted. The current std surface pads an omitted nullable parameter with
`null`; `json::stringify` is written as:

```toml
params = ["any", "number?"]
optional_tail = 1
```

`optional_tail` counts the trailing parameters that may be omitted, regardless
of their default value. The current surface defaults to `null`, to `0`
(`from_parts`'s `hour`/`minute`/`second`/`millisecond`), or to `[]`
(`fmt::format`'s `args`). The manifest does not carry the literal default in
this change; a later `default` field records it before the checker consumes
those members.

The validator checks that each of the last `optional_tail` parameters carries
an `=` default in the index; it does not require the value to be `null`.

## Validation

The validator is `tools/check-signature-manifest.py`, run manually and by CI if
configured. It parses `signature-index.md` and `signature-manifest.toml`:

1. Key both sides by `(module, name)`, so `std::fmt::format` and
   `std::time::format` are distinct.
2. In the Signature cell, take the text up to the first ` — ` (em dash) or the
   end of the cell; ignore trailing prose such as `black_box`'s note.
3. Extract `fn(params): ret`; split the parameter list, strip each parameter
   name (`x: number` → `number`), and preserve order. Normalize whitespace and
   `Result<T, E>` spacing. A constant's Signature cell is a type, optionally
   followed by `(constant)`; strip that suffix. A row whose Signature starts
   with `type` is a type member and is skipped.
4. Ignore parenthetical notes in the Module column (for example
   `(not in the face)`); use the `std::<module>` token.
5. Compare the member set, kind, parameter types, and return type.
6. Compare `module.profile`, `module.capabilities`, and
   `module.optional_capabilities` with `modules/README.md` § 1.1; compare any
   `member.capability` with the § 1.1 member rows.
7. Check that each of the last `optional_tail` parameters carries an `=`
   default in the index; the value may be `null`, `0`, or `[]`.
8. Compare `member.face` with the index's `(not in the face)` note.
9. Skip type members; they are out of the first version.

The validator does not compare parameter names, the literal default value, or
prose.

## Alternatives considered

### Parse `signature-index.md` in the checker

**Cost.** Markdown tables are fragile, and the index cannot carry the optional
trailing parameters or the checker's special return types. A formatting change
would break the checker. Rejected.

### Mirror the checker's `BuiltinTy`/`BuiltinRet`

**Cost.** It leaks implementation vocabulary into the specification and makes
the manifest unreadable to a specification reader. Rejected for the manifest;
the checker mapping belongs in the consumer.

### Use JSON instead of TOML

**Cost.** JSON is fine for generated data but noisy to hand-edit, and this file
is edited by specification authors. TOML is the better fit; a generator can
still emit TOML.

### Accept the pilot only and extend later

**Cost.** § 1.4 would state that the manifest covers every module while three
of thirteen are present, which is false at acceptance. Rejected; the full
13-module constants/functions manifest is the acceptance bar.

### Put the capability on the module profile

**Cost.** `std::math` is pure except for two members; a module-level profile
would either make the whole module host or lose the gate. A member-level
`capability` is the narrower model. Rejected.

## Consequences

- One machine-readable member surface exists for the checker to consume.
- The index and the manifest are checked against each other.
- No member, signature, or behavior changes.
- The checker phases (F3 Phases 2–4) can start once the schema is stable.
- Type members and non-null defaults are deferred; the manifest schema must
  grow before the checker can drop those residual tables.
