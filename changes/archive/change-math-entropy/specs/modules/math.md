# `std::math` — Delta: Random Seed and Hostless Availability

> **Delta** — replaces the module preamble's "host-independent" sentence, the
> first three bullets of the `## Random` section, and the `Total` row of the
> `## Failure model` table in `modules/math.md`; it adds an availability
> paragraph after the random bullet list. The signatures, the uniform-range
> rule, and the `lo > hi` failure are unchanged.

## Preamble

Replace:

The module is host-independent: the same inputs give the same results on every
machine, up to the last bits of transcendental functions (§ 5.7 of
[`README.md`](README.md)).

with:

The module is host-independent except for the two members that draw from the
`entropy` capability: on a target that supplies a fixed seed their sequence is
reproducible but may differ from a host's; a target without any seed does not
provide them. The remaining members give the same results on every machine, up
to the last bits of transcendental functions (§ 5.7 of
[`README.md`](README.md)).

## Random

Replace the first bullet with:

- The stream starts at a seed drawn from the platform's **`entropy`**
  capability when the process starts; a host port draws that seed from system
  entropy. Successive calls yield successive values of one generator, each
  53 random bits scaled by 2⁻⁵³ — `0.0` is possible, `1.0` is not.

Replace the second bullet with:

- The sequence is **not cryptographic**. With a system or hardware entropy
  source it is not reproducible across runs; with a fixed seed it is. Do not
  use it for security, salts, or anything that needs a predictable seed.

Replace the third bullet with:

- `random_int` draws from that **same stream**: interleaving it with
  `random` advances one sequence, under the same seed and the same
  non-cryptographic warning.

Add this paragraph after the last bullet:

A port without a system entropy source supplies a fixed seed or a hardware
entropy source for these two members; with a fixed seed the stream is
reproducible across runs, and the port documents that. If the port supplies
neither, `random` and `random_int` are unavailable; a program that calls
either fails to build with a toolchain availability error. This is a
build-time toolchain error, not a language diagnostic, and not a runtime
failure.

The `entropy` capability and the hostless profile are defined by the
standard-library layering decision (outside this specification); this chapter
uses the capability name only to state the seed source.

## Failure model

In the table, replace the first cell of the `Total` row with:

`Total (where available)`
