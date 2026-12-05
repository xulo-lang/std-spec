# Design: Add Kernel Compatibility Range

## Problem

The manifest (`signature-manifest.toml`) is the single machine-readable source
for the std surface; the compatibility statement in `README.md` § 2 is a human
table that no tool reads. The layering decision requires:

- a stable kernel with its own version (the compiler release);
- independently versioned std, declaring the kernel range it supports;
- one std compatibility line per program;
- version errors reported by the package manager, not the language.

Without a machine-readable range, the toolchain either hard-codes the answer or
parses a Markdown table.

## Alternatives

### A. Keep the range in the § 2 table only

The table is normative and already exists. Costs: the checker and `xupm` cannot
consume it without parsing Markdown; a std patch release that widens the range
would edit prose only. Rejected.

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

### E. Range in the § 2 table and mirrored in the manifest (chosen)

The chapter stays normative (the repository rule is “chapters govern”), but
the same fact is written in the manifest for tools, and the validator enforces
equality:

```toml
version = 2
kernel = ">=0.1.0, <0.2.0"
```

- one grammar, one place for tools to read; the § 2 table is the normative
  human statement, the manifest its machine-readable mirror;
- the validator parses the § 2 table row and compares it with the manifest, so
  neither copy can drift;
- the format version (1 → 2) makes the new field mandatory rather than
  optional, so a consumer cannot silently ignore it;
- the grammar is deliberately small: exactly two comparators, `>=` lower bound
  and `<` upper bound, each `MAJOR.MINOR.PATCH`, separated by `, ` (comma and
  one space). Anything else is a validator error.

## Semantics

- **Kernel version**: the version of the compiler release that provides the
  language, runtime, and compile-time services. It is not the language
  specification version and not the std version. It is the `xulo` workspace
  version (`0.1.0` today; the first line of `xupm --version`).
- **Range**: inclusive lower bound, exclusive upper bound, compared as a
  `(MAJOR, MINOR, PATCH)` tuple — never as strings (`0.10.0` is greater than
  `0.9.0`).
- **Resolution**: filter candidates by the std compatibility line first
  (`0.1.x`), then check **each candidate version’s own** `kernel` range against
  the kernel; among the candidates that accept the kernel, the highest patch
  wins. A version outside the line is never considered.
- **Failure model**: a kernel accepted by no candidate is a toolchain error
  reported by the package manager. It carries no language diagnostic code; the
  layering decision assigns it to `xupm`. Proposed text:

  ```text
  error: std-incompatible: std 0.1.x accepts kernel >=0.1.0, <0.2.0; this kernel is 0.2.0
    = note: update xupm or use a std version compatible with this kernel
  ```

  The exact name may follow `xupm`’s error catalog; it is not a language code.

## Validator

`tools/check-signature-manifest.py`:

- `parse_manifest` accepts `kernel` before the first `[[module]]` (today any
  top-level key other than `version` is an error) and stores it;
- requires `version = 2`;
- validates the grammar above and that the lower bound is below the upper
  bound as a tuple;
- reads the `kernel` cell of the § 2 compatibility table and fails when it does
  not equal the manifest value. The cell is located **by the table header’s
  `kernel` column name**, not by position or by taking the first code span in
  the row: the same row contains the language-spec link and the reference
  implementation’s commit, both in code spans.
- the README fold and the cross-check land in the **same acceptance commit**;
  the validator must not require the `kernel` column before the § 2 table has
  been folded, or `main` would fail validation between the two edits;
- `--emit` preserves the existing manifest’s `kernel` line when present and
  falls back to a script constant when writing a new manifest, so regenerating
  from the index cannot drop it.

`signature-index.md` stays a member index; it gains no compatibility row.

## Compatibility of this change

The manifest format version moves from 1 to 2 in the same change, so the
repository’s own manifest and the validator stay consistent. Both readers that
embed the manifest must accept 2 before the bump lands — `xulo-std-face` and
`xulo-semantic` (its `src/lib.rs` reader and the `tests/std_face.rs` /
`tests/std_manifest.rs` suites) — as must any other consumer that checks the
format version. The `xulo-semantic` reader is line-based and ignores top-level
keys before the first module, so it is expected to pass unchanged; the
blocking task is to confirm that, not to edit it. No chapter text outside
`README.md` § 1.4 and § 2 changes.
