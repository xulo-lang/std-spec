# Change Platform Profiles

**Status:** review · **Date:** 2026-12-04 · **Affects:**
`modules/README.md`, `changes/README.md`

## Summary

The module inventory lists the thirteen modules but not which of them are pure
and which need the host, nor which platform capabilities a host module
reaches. The standard-library layering decision introduces a hostless profile
and the capability names (`clock`, `entropy`, `fs`, `io`, `net`, `process`;
`memory` is a kernel/port primitive). This change adds a normative "platform
profiles and capabilities" section to `modules/README.md`:

- a pure/host classification of the thirteen modules;
- a capability table that maps each host module, and the one pure member
  (`std::math::random`/`random_int`), to the capability it needs;
- the rule that a module or member whose capability is missing is not
  provided, and the toolchain reports it at build time;
- the hostless surface: the pure modules, no host module, and entropy-gated
  random members per `modules/math.md`.

No member, signature, module, or language construct is added. The language
specification is unchanged; availability is a build-time toolchain property.

## Motivation

The inventory is the only place that lists the modules, and it says nothing
about the host. A hostless target therefore has no defined standard-library
surface: a reader cannot tell whether `std::json` is available, whether
`std::time` is, or whether `std::math::random` is. `modules/math.md` now says
that `random` and `random_int` need `entropy`, but that fact is invisible from
the inventory.

The standard-library layering decision names the profile and the capabilities,
but those names are not normative in this repository. The result is a gap
between a module list and the platform model: `std::os` spans the process
environment and the host directories; `std::time` has pure calendar members
inside a host module; `std::math` has a host-gated member inside a pure module.
The classification and the capability table make those relationships explicit.

## Scope

In scope:

- a new `### 1.1 Platform profiles and capabilities` in `modules/README.md`;
- the pure/host table, the capability table, the availability rule, and the
  hostless surface.

Out of scope:

- per-member capability annotations in every module chapter;
- adding or removing a module or member;
- the `entropy` seed details — `modules/math.md` owns them;
- the toolchain error name and code — a toolchain follow-up (F8);
- the language specification — this is a standard-library surface rule.

## Dependencies

The profile and capability names come from the standard-library layering
decision (outside this repository). The `entropy` rule is already accepted in
`change-math-entropy`; the toolchain error name/code is tracked separately
(F8).

The change does not add a language diagnostic. An unavailable module or member
is a build-time toolchain error, not a language diagnostic.

## Relationship to other work

This change is the central classification that `change-math-entropy` and the
future host-module chapters refer to. It does not depend on the language
specification changing.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
