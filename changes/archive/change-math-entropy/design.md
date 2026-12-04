# Design: Seeded Randomness Under the Entropy Capability

## The decision

The seed for the `std::math` random stream comes from the platform's
`entropy` capability. A host port uses system entropy. A port without system
entropy supplies either a fixed seed or a hardware entropy source for these
two members; with a fixed seed the stream is reproducible across runs and the
port documents that. A port that supplies neither does not provide `random` or
`random_int`; a program that calls either fails to build with a toolchain
availability error, not a language diagnostic.

The two members keep their signatures, their one-stream behavior, their
53-bit scaling (for `random`), their uniform range (for `random_int`), and the
`lo > hi` runtime failure. The non-cryptographic warning stays.

The module preamble's "host-independent" sentence and the `Failure model`
table's `Total` row are adjusted for the two members: the remaining module is
host-independent, and `Total` holds where the members are available.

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

### Add a language diagnostic for an unavailable member

**Cost.** The language specification has no capability-gated member concept;
its member-resolution rules would report the member as nonexistent, which is
false. The layering decision assigns capability availability to the toolchain.
Rejected; the no-entropy case is a build-time toolchain error, not a language
diagnostic.

### Define `entropy` in this repository

**Cost.** The capability and the hostless profile are platform concepts owned
by the standard-library layering decision; duplicating the definition here
would create a second source of truth. Rejected; the proposal names the
dependency and must not be accepted before the definition is published.

## Consequences

- A host behaves as before: system entropy, one stream, non-reproducible.
- A hostless port that supplies a fixed seed provides both members; the
  stream is reproducible and the port documents it.
- A hostless port that supplies a hardware source provides both members; the
  stream is not reproducible.
- A hostless port that supplies neither does not provide the members; a
  program that calls either fails to build with a toolchain availability
  error. This is a build-time property, not a runtime failure, and it is not a
  language diagnostic.
- The `Failure model` table's `Total` row is labelled "where available"; it
  still applies on a target that provides the members. Availability is
  separate from totality.
- The module preamble no longer claims host independence for the two
  entropy-dependent members; the remaining members keep it.
- The language spec's `builtins/sandbox.md` still forbids randomness in
  macros; this change does not touch it.
- No signature, grammar, or language-diagnostic change.
