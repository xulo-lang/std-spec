# Add Signature Manifest

**Status:** review · **Date:** 2026-12-04 · **Affects:**
`README.md`, `changes/README.md`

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

The first version is a pilot over `std::math`, `std::json`, and `std::hint`;
the schema is extended to the remaining modules after it is reviewed.

## Motivation

The checker's std tables and the specification can drift. A signature change
touches three places: the module chapter, `signature-index.md`, and the
checker's Rust table. The chapter and index are prose; the checker table is
code. Nothing mechanically compares the three.

`signature-index.md` is readable but not a stable input for a checker. Parsing
a Markdown table is fragile, and the table does not encode the optional
trailing parameters, `any`/`Task`/`Never` returns, or type members the checker
needs. A manifest can carry those fields explicitly.

## Scope

In scope:

- `signature-manifest.toml` and its schema;
- a pilot manifest for `std::math`, `std::json`, and `std::hint`;
- a validation script or test that compares the manifest with
  `signature-index.md`;
- a `### 1.4 Signature manifest` section in `README.md`.

Out of scope:

- checker changes and the removal of the Rust tables — F3 Phases 2–4 in the
  implementation repository;
- generating `signature-index.md` from the manifest (the first version
  validates; generation follows once the schema is stable);
- type members beyond the pilot;
- adding or changing a member, signature, or normative rule.

## Dependencies

The manifest uses the signature notation this specification already writes
(the Xulo type strings in `signature-index.md` and the module chapters),
including `any` from § 1.3 item 2. The checker mapping is a separate change.

This change does not add a language rule or a diagnostic.

## Relationship to other work

This is Phase 1 of the F3 design
([`docs/std-signature-manifest.md`](https://github.com/xulo-lang/xulo/blob/master/docs/std-signature-manifest.md))
in the implementation repository. The checker generation phases are separate
and must not land before the manifest is stable.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
