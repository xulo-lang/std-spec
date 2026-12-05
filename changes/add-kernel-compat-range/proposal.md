# Add Kernel Compatibility Range

**Status:** proposed · **Date:** 2026-12-05 · **Affects:**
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
  the range, and otherwise reports a toolchain error;
- a program resolves one std compatibility line — versions from incompatible
  lines are never mixed.

The range lives in the manifest, not in a chapter table, so it is a single
source the checker and the package manager can read. `signature-index.md` is
unchanged: it indexes members, not compatibility.

## Motivation

The standard-library layering decision fixes the relationship on paper
(stable kernel contract, independently versioned std, one std line per
program), but this repository has no machine-readable statement of it. A
toolchain therefore cannot answer “may this kernel link this std version?”
without hard-coding an answer, and a std patch release cannot adjust the
answer without a compiler release.

The compatibility table in § 2 is also stale: it still writes the language
specification as `0.1.x`, while the implementation repository and the
layering decision are on `spec 0.2.0`. Making the compatibility statement
normative and machine-readable is the moment to correct it.

## Scope

**In scope**

- a top-level `kernel` field in `signature-manifest.toml`;
- manifest format version `2` (the validator requires it; `--emit` writes it);
- the compatibility rule and the corrected table in `README.md` § 2;
- a sentence in § 1.4 that the manifest carries the kernel range;
- validator support for the range grammar and its error message.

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
errors to `xupm`.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
