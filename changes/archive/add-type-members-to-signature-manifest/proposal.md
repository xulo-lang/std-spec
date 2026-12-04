# Add Type Members to the Signature Manifest

**Status:** accepted · **Date:** 2026-12-04 · **Affects:**
`signature-manifest.toml`, `tools/check-signature-manifest.py`, `README.md`,
`changes/README.md`

## Summary

`signature-manifest.toml` currently covers module constants and functions only.
The type rows of `signature-index.md` — `Command`, `Child`, `Request`,
`Response`, `Server`, `RegExp`, `RegexError`, `RegexMatch` — are normative but
have no machine-readable form. This change adds them:

- a `[[module.type]]` entry for each built-in type;
- `[[module.type.field]]` entries for the record fields (`Request`,
  `Response`, `RegexError`, `RegexMatch`);
- `[[module.type.member]]` entries for methods and statics, with `params`,
  `ret`, and `optional_tail`.

The validator and `--emit` mode parse the type rows of `signature-index.md` and
compare the new sections with them, the same way module members are compared.
No type, field, member, or signature changes; the manifest remains a tooling
artifact and the chapters stay normative.

## Motivation

A checker that generated only module members still had to hand-write every
built-in type's face: `xulo-semantic` kept eight `TypeEntry` constructors and
two closed member tables beside the manifest. That duplication drifted from the
index: the manifest was the single source for constants and functions, but not
for types, so a signature change to `Command::timeout` or `Request.header`
touched generated code and hand-written code in different places.

The index already carries the type rows, with fields and member signatures in
backticks. Extending the manifest is therefore a matter of parsing those rows,
not inventing a second surface.

## Scope

In scope:

- the manifest schema for types, fields, methods, and statics;
- the validator and `--emit` mode;
- the README sentence that says type members are deferred.

Out of scope:

- changing any type, field, method, or static signature;
- moving the standard library's semantics into the manifest — the chapters
  remain normative;
- the checker's static-call argument diagnostics (`Command::shell`,
  `RegExp::compile`, `Response.text`), which keep their own messages; the
  manifest now carries the statics for future use;
- the host capability model and module profiles.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
