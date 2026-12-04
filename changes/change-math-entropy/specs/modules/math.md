# `std::math` — Delta: Random Seed and Hostless Availability

> **Delta** — replaces the first, second, and third bullets of the
> `## Random` section in `modules/math.md`, and adds an availability paragraph
> after the bullet list; the signatures, the uniform-range rule, and the
> `lo > hi` failure are unchanged.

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

A port that does not provide a system entropy source MUST provide a fixed seed
or a hardware entropy source for these two members. With a fixed seed the
stream is reproducible across runs, and the port MUST document that. If the
port provides neither, `random` and `random_int` are unavailable; a program
that calls either does not build. Availability is a build-time property, not a
runtime failure.
