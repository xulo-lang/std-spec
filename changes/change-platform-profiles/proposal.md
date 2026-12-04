# Change Platform Profiles

**Status:** review · **Date:** 2026-12-04 · **Affects:**
`modules/README.md`, `modules/os.md`, `modules/time.md`, `changes/README.md`

## Summary

The module inventory lists the thirteen modules but not which of them are pure
and which need the host, nor which platform capabilities a host module
reaches. The standard-library layering decision introduces a hostless profile
and the capability names (`clock`, `entropy`, `fs`, `io`, `net`, `os`,
`process`; `memory` is a kernel/port primitive). This change adds a normative
"platform profiles and capabilities" section to `modules/README.md`:

- a pure/host classification of the thirteen modules;
- a capability table that assigns every host module, every `std::os` member,
  and the one pure member (`std::math::random`/`random_int`) to the capability
  it needs;
- the rule that a host module is available only when its capabilities are
  present, with `std::os` requiring the union `{os, fs}`, and the toolchain
  reporting an unavailable module or member at build time;
- the hostless surface: the pure modules, no host module, and entropy-gated
  random members per `modules/math.md`.

It also qualifies the availability wording of `modules/os.md` and
`modules/time.md`, and adds a portability-versus-availability note to
`modules/README.md` § 5.5.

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
environment, the working directory, host identity, hardware information, and
the host directories; `std::time` has pure calendar members inside a host
module; `std::math` has a host-gated member inside a pure module. The
classification and the capability table make those relationships explicit.

## Scope

In scope:

- a new `### 1.1 Platform profiles and capabilities` in `modules/README.md`;
- the pure/host table, the capability table, the availability rule, and the
  hostless surface;
- a portability-versus-availability note in `modules/README.md` § 5.5;
- availability qualifiers in `modules/os.md` and `modules/time.md` so their
  total-member claims hold only where the module is provided.

Out of scope:

- per-member gating of `std::os` (the module is gated as a whole, requiring the
  union `{os, fs}`);
- adding or removing a module or member;
- the `entropy` seed details — `modules/math.md` owns them;
- the toolchain error name and code — a toolchain follow-up (F8);
- the language specification — this is a standard-library surface rule.

## Dependencies

The profile and capability names come from the standard-library layering
decision (outside this repository), including the `os` capability for the
environment, working directory, identity, and hardware members of `std::os`.
The `entropy` rule is already accepted in `change-math-entropy`; the toolchain
error name/code is tracked separately (F8).

The change does not add a language diagnostic. An unavailable module or member
is a build-time toolchain error, not a language diagnostic.

## Relationship to other work

This change is the central classification that `change-math-entropy` and the
future host-module chapters refer to. It does not depend on the language
specification changing.

The proposal-stage rename to `Proposed` is a separate commit (`d9ac21a`)
already on `main`; this change only adds its index row, not the workflow
wording.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
