# Design: Signature Manifest

## The decision

`signature-manifest.toml` is the machine-readable member surface. It is a
tooling artifact, not a chapter: it carries no new normative text, and a module
chapter still governs where the two disagree. `signature-index.md` remains the
human view and is validated against the manifest.

The schema, in TOML:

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
name = "random_int"
kind = "fn"
params = ["int", "int"]
ret = "int"
```

Required fields:

| Field | Meaning |
|-------|---------|
| `module.name` | the module segment, e.g. `math` |
| `module.profile` | `pure` or `host`, matching `modules/README.md` § 1.1 |
| `member.name` | the member name |
| `member.kind` | `const`, `fn`, or `type` |
| `member.type` | a constant's type |
| `member.params` | a function's parameter types, in order |
| `member.ret` | a function's return type |
| `member.optional_tail` | how many trailing parameters may be omitted (default 0) |

The first version covers `std::math`, `std::json`, and `std::hint`: constants,
functions, numeric/string/`any` types, and `Result`/`List` returns. Type
members (`RegExp`, `Server`, `Command`, …) and the special static dispatch stay
out of the pilot.

## Validation

A small script or test parses `signature-index.md` and compares, for each
module:

- the member set;
- each member's kind (constant vs function);
- each function's parameter and return spelling.

A mismatch fails. The index remains the human-readable view; the manifest is
the machine-readable view.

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

## Consequences

- One machine-readable member surface exists for the checker to consume.
- The index and the manifest are checked against each other.
- No member, signature, or behavior changes.
- The checker phases (F3 Phases 2–4) can start once the schema is stable.
- Type members and special static dispatch are deferred; the manifest schema
  must grow before the checker can drop those residual tables.
