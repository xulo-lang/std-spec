# Design: Add Kernel Compatibility Range

## Problem

The manifest (`signature-manifest.toml`) is already the single machine-readable
source for the std surface; the compatibility statement in `README.md` § 2 is a
human table that no tool reads. The layering decision requires:

- a stable kernel with its own version (the compiler release);
- independently versioned std, declaring the kernel range it supports;
- one std compatibility line per program;
- version errors reported by the package manager, not the language.

Without a machine-readable range, the toolchain either hard-codes the answer or
parses a Markdown table.

## Alternatives

### A. Keep the range in the § 2 table only

The table is normative and already exists. Costs: the checker and `xupm` cannot
consume it without parsing Markdown; the table is not covered by the manifest
validator; a std patch release that widens the range would edit prose. Rejected.

### B. Integer fields (`kernel_major`, `kernel_minor`)

Easy to parse, but cannot express a patch floor, a future pre-release, or an
upper bound other than the next major. It also creates two spellings for the
same fact and still needs a rule for how they combine. Rejected.

### C. Full semver range grammar

Cargo-style `^`, `~`, `*`, comma-separated comparators, or interval syntax.
Expressive, but the validator is a dependency-free Python script and the
checker would need the same parser; the layering decision only needs
“this std version supports these kernel versions”. Rejected for now; a later
change may widen the grammar.

### D. Separate `compat.toml`

Keeps the manifest focused on members. Costs: a second file the checker must
locate and validate, a second single-source question, and no natural place for
the manifest format version. Rejected.

### E. One range string in the manifest (chosen)

```toml
version = 2
kernel = ">=0.1.0, <0.2.0"
```

- one field, one grammar, one place to edit;
- the checker and `xupm` already read the manifest;
- the format version (1 → 2) makes the new field mandatory rather than
  optional, so a consumer cannot silently ignore it;
- the grammar is deliberately small: exactly two comparators, `>=` lower bound
  and `<` upper bound, each `MAJOR.MINOR.PATCH`, separated by `, ` (comma and
  one space). Anything else is a validator error.

## Semantics

- **Kernel version**: the version of the compiler release that provides the
  language, runtime, and compile-time services. It is not the language
  specification version and not the std version.
- **Range**: inclusive lower bound, exclusive upper bound. A kernel patch in
  the range is compatible.
- **One std line**: a program resolves one compatibility line (`0.1.x` here).
  Within the line, the highest patch that satisfies the kernel range wins; a
  version outside the line is never linked.
- **Failure model**: a kernel outside every candidate's range is a toolchain
  error reported by the package manager. It carries no language diagnostic
  code; the layering decision assigns it to `xupm`.

## Validator

`tools/check-signature-manifest.py`:

- requires `version = 2`;
- parses `kernel` as a top-level string and checks the grammar above;
- rejects a missing field, a malformed range, or a lower bound that is not
  below the upper bound;
- `--emit` writes both lines at the top of the manifest.

`signature-index.md` stays a member index; it gains no compatibility row.

## Compatibility of this change

The manifest format version moves from 1 to 2 in the same change, so the
repository's own manifest and the validator stay consistent. A consumer that
pinned format 1 must update its reader; the implementation repository does so
in the follow-up tracked in `tasks.md`. No chapter text outside `README.md` § 1.4
and § 2 changes.
