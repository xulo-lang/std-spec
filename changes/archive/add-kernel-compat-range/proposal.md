# Add Kernel Compatibility Range

**Status:** accepted · **Date:** 2026-12-05 · **Affects:**
`README.md`, `signature-manifest.toml`, `tools/check-signature-manifest.py`,
`changes/README.md`

## Summary

A standard-library version today declares which **language specification**
version it is written against, but not which **kernel** (the compiler release
providing the language, runtime, and compile-time services) can link it.
This change adds a kernel compatibility range to the machine-readable
manifest:

```toml
version = 2
kernel = ">=0.1.0, <0.2.0"
```

and states the rule in `README.md` § 2:

- every std version declares the kernel range it supports;
- the toolchain accepts a std version only when the kernel version satisfies
  that version's own range, and otherwise reports a toolchain error;
- a program resolves one std compatibility line — versions from incompatible
  lines are never mixed.

**Single source.** § 2 remains the normative statement (chapters govern). The
manifest carries the same range as machine-readable metadata, and the
validator checks that the § 2 table and the manifest agree; a consumer reads
the manifest, not the table. Neither copy can drift silently.

The kernel version is the compiler release version (`xulo`’s workspace version,
currently `0.1.0`; the first line of `xupm --version`), not the language
specification version.

## Motivation

The standard-library layering decision fixes the relationship on paper
(stable kernel contract, independently versioned std, one std line per
program), but this repository has no machine-readable statement of it. A
toolchain therefore cannot answer “may this kernel link this std version?”
without hard-coding an answer, and a std patch release cannot adjust the
answer without a compiler release.

The compatibility table in § 2 is also stale: it still writes the language
specification as `0.1.x`, while the implementation repository and the
layering decision are on `spec 0.2.0`.

## Scope

**In scope**

- a top-level `kernel` field in `signature-manifest.toml`;
- manifest format version `2` (the validator requires it; `--emit` writes it);
- the compatibility rule and the corrected table in `README.md` § 2;
- a § 1.4 note that the manifest mirrors the § 2 range;
- validator support: parse the field, require format 2, validate the range
  grammar, and cross-check the § 2 table against the manifest.

**Out of scope**

- adding or changing any module, member, or signature;
- the exact error code/name a toolchain reports (a toolchain concern; the
  layering decision names `xupm` as the owner);
- any language diagnostic — compatibility is not a language rule;
- lockfile or resolver behavior (the package manager owns it).

## Dependencies

No language-specification change is required. Compatibility is a toolchain
and package concern; the language specification does not define package
versions or the kernel version axis.

The change depends on the layering decision (`xulo/docs/stdlib-layering.md`
§ 5.2–§ 5.5), which fixes “one std line per program” and leaves version
errors to `xupm`. It is the separate `std-spec` change the decision’s baseline
note calls for (the § 2 compatibility table update).

## Deltas

The post-acceptance text is under [`specs/`](specs/).
