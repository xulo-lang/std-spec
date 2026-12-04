# Change Math Random Entropy

**Status:** accepted · **Date:** 2026-12-04 · **Affects:**
`modules/math.md`, `changes/README.md`

## Summary

`std::math::random` and `random_int` draw from one process-wide stream whose
seed is taken from system entropy. The standard-library layering decision
(outside this repository) introduces an `entropy` platform capability and a
hostless profile: the capability may be absent, or a port may supply a fixed
seed. This change states where the seed comes from and what the two members do
on a target without system entropy, so a hostless program is not left with an
unspecified or silently non-random stream.

The change:

- names the platform's `entropy` capability as the seed source;
- keeps system entropy as the host behavior;
- allows a port to supply a fixed seed or a hardware entropy source instead;
- makes the two members unavailable when the port supplies neither; a program
  that calls either fails to build with a toolchain availability error;
- updates the module preamble's host-independent sentence and the `Failure
  model` table's `Total` row for the entropy-dependent members;
- keeps the existing non-cryptographic warning and the `random_int(lo, hi)`
  runtime failure for `lo > hi`.

No signature, grammar, or language-diagnostic changes. The unavailable-member
failure is a build-time toolchain error, not a language diagnostic.

## Motivation

`modules/math.md` currently says only that the stream "starts at a seed drawn
from system entropy when the process starts". That is true on a host and
silent about every other target. The layering decision names `entropy` as a
platform capability and says a hostless profile may lack it; without this
change, the standard library and the platform model disagree about a member
that every target still lists.

A hostless program has no system entropy. Leaving the seed unspecified means
an implementation could seed from a constant, from the clock, or from nothing,
and a reader could not tell whether `random` is reproducible, merely weak, or
unavailable. The two members are non-cryptographic either way; the missing
piece is only where the seed comes from and what happens when there is none.

## Scope

In scope:

- the `## Random` section of `modules/math.md`: the seed source, the fixed-seed
  case, availability, and the reproducibility sentence;
- the module preamble's "host-independent" sentence;
- the `Failure model` table's `Total` row label.

Out of scope:

- the `std::math` roadmap candidate `Random` (a future module, not this
  change);
- the signatures of `random` and `random_int` — unchanged;
- the language specification's macro sandbox: randomness remains forbidden at
  compile time (`builtins/sandbox.md`), and this change does not alter it;
- how a platform port obtains entropy or stores a fixed seed;
- the language specification's diagnostic table: an unavailable member is a
  toolchain availability error, not a language diagnostic.

## Dependencies

The `entropy` capability and the hostless profile are defined by the
standard-library layering decision (outside this repository), §4.7. This change
cites the capability by name; it must not be accepted before that definition
is published.

The no-entropy case is a build-time availability error reported by the
toolchain (`xupm`/the compiler), not a language diagnostic. This follows the
layering decision's diagnostic-ownership rule (§9): a pure std member whose
capability is missing is reported by the toolchain, and the language
specification's diagnostic table is unchanged. The error's name and code are a
toolchain follow-up (§9, F8), not part of this change.

## Relationship to other work

The standard-library layering decision defines the `entropy` capability and the
hostless profile. This change applies that model to `std::math`; it does not
depend on the language specification changing, and it does not add a member or
a language diagnostic.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
