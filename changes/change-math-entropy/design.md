# Design: Seeded Randomness Under the Entropy Capability

## The decision

The seed for the `std::math` random stream comes from the platform's
`entropy` capability. A host port uses system entropy. A port that has no
system entropy MUST provide either a fixed seed or a hardware entropy source;
with a fixed seed the stream is reproducible across runs and the port MUST
document that. A port that provides neither does not provide `random` or
`random_int`; a program that calls either does not build.

The two members keep their signatures, their one-stream behavior, their
53-bit scaling (for `random`), their uniform range (for `random_int`), and the
`lo > hi` runtime failure. The non-cryptographic warning stays.

## Alternatives considered

### Require system entropy on every target

**Cost.** A hostless target has no system entropy, so the standard library
would either be unimplementable there or would have to violate its own rule.
Rejected.

### Always use a fixed seed

**Cost.** It makes every host's stream reproducible and removes the only
entropy-dependent behavior in the standard library on hosts that do have
entropy. The existing host contract would change for no benefit. Rejected.

### Move `random` and `random_int` to a host-only module

**Cost.** It changes the module surface and removes the members from
`std::math` on every target, including a hostless port that can supply a fixed
seed. The layering decision keeps them in `std::math` and gates them on a
capability. Rejected.

### Make the stream deterministic everywhere

**Cost.** It contradicts "not reproducible across runs" on a host and changes
the host behavior. A fixed seed on a particular port is a narrower exception.
Rejected.

### Leave the seed unspecified

**Cost.** A hostless implementation could silently use a constant, the clock,
or no entropy at all, and the reader could not tell whether the stream is
reproducible or unavailable. Rejected.

## Consequences

- A host behaves as before: system entropy, one stream, non-reproducible.
- A hostless port that supplies a fixed seed provides both members; the
  stream is reproducible and the port documents it.
- A hostless port that supplies a hardware source provides both members; the
  stream is not reproducible.
- A hostless port that supplies neither does not provide the members; a
  program that calls either does not build. This is a build-time availability
  property, not a runtime failure.
- The `Failure model` table's "Total" row still applies on a target that
  provides the members; availability is separate from totality.
- The language spec's `builtins/sandbox.md` still forbids randomness in
  macros; this change does not touch it.
- No signature, grammar, or diagnostic change.
