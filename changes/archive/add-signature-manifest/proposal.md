# Add Signature Manifest

**Status:** accepted · **Date:** 2026-12-04 · **Affects:**
`README.md`, `signature-index.md`, `changes/README.md`

## Summary

The member surface of the thirteen modules is human-readable: the module
chapters define it, and `signature-index.md` lists it in one Markdown table.
The reference checker currently hardcodes the same surface in Rust. This change
adds `signature-manifest.toml`, a machine-readable form of the surface, and a
validation step that keeps it consistent with `signature-index.md`.

This is the standard-library half of F3
([`docs/std-signature-manifest.md`](https://github.com/xulo-lang/xulo/blob/master/docs/std-signature-manifest.md)).
It adds no member, signature, or normative behavior: it makes the existing
surface machine-readable so the checker can consume one source instead of a
hand-maintained copy.

A pilot over `std::math`, `std::json`, and `std::hint` validates the schema.
Acceptance requires the full manifest for all thirteen modules' constants and
functions. Host module capabilities are recorded at the module level
(`std::os` `["os", "fs"]`, `std::http` `["net"]` with optional `clock`); the
pure `std::math` random members carry a member-level `entropy` gate. Type
members' own member lists (`RegExp`, `Server`, `Command`, …) remain in their
chapters and are added by a later change; their type names may appear in
function signatures.

## Motivation

The checker's std tables and the specification can drift. A signature change
touches three places: the module chapter, `signature-index.md`, and the
checker's Rust table. The chapter and index are prose; the checker table is
code. Nothing mechanically compares the three.

`signature-index.md` is readable but not a stable input for a checker. Parsing
a Markdown table is fragile, and the table does not encode the optional
trailing parameters, `any`/`Task`/`never` returns, or type members the checker
needs. A manifest can carry those fields explicitly.

## Scope

In scope:

- `signature-manifest.toml` and its schema;
- the full manifest for the thirteen modules' constants and functions;
- a validation script at `tools/check-signature-manifest.py`;
- `### 1.4 Signature manifest` and a `signature-manifest.toml` row in
  `README.md` § 4;
- a note in `signature-index.md` that it is validated against the manifest.

Out of scope:

- type members (`RegExp`, `Server`, `Command`, …) — a later change;
- checker changes and the removal of the Rust tables — F3 Phases 2–4 in the
  implementation repository;
- generating `signature-index.md` from the manifest (the first version
  validates; generation follows once the schema is stable);
- adding or changing a member, signature, or normative rule.

## Dependencies

The manifest uses the signature notation this specification already writes
(the Xulo type strings in `signature-index.md` and the module chapters),
including `any` from § 1.3 item 2. The checker mapping is a separate change.

This change does not add a language rule or a diagnostic.

## Relationship to other work

This is Phase 1 of the F3 design
([`docs/std-signature-manifest.md`](https://github.com/xulo-lang/xulo/blob/master/docs/std-signature-manifest.md))
in the implementation repository. The pilot is a schema milestone; the full
manifest is the acceptance bar. The checker generation phases are separate and
must not land before the manifest is stable.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
