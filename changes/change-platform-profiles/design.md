# Design: Platform Profiles and Capabilities

## The decision

`modules/README.md` gains `### 1.1 Platform profiles and capabilities` after
the inventory. It classifies every module as pure or host, lists the capability
each host module (and the one pure member, `std::math::random`/`random_int`)
needs, and states the availability rule.

The classification:

| Profile | Modules |
|---------|---------|
| pure | `std::math` (except `random` and `random_int`), `std::json`, `std::regex`, `std::fmt`, `std::path`, `std::hint` |
| host | `std::time`, `std::io`, `std::fs`, `std::os`, `std::net`, `std::http`, `std::process` |

The capability table:

| Capability | Modules or members |
|------------|--------------------|
| `clock` | `std::time` |
| `entropy` | `std::math::random`, `std::math::random_int` |
| `fs` | `std::fs`; the host-directory members of `std::os` |
| `io` | `std::io` |
| `net` | `std::net`, `std::http` |
| `process` | `std::process`; the environment, working-directory, process-identity, and executable-path members of `std::os` |

`memory` is a kernel and platform-port primitive, not a capability a standard
library module reaches directly.

A host module is available only when its capabilities are present, even if a
member is otherwise pure; a module chapter MAY state a pure member that remains
available without the capability, but this section does not promise one.
`std::time`'s ISO 8601 calendar members are the current example of pure members
inside a host module; the module's availability still follows `clock`.

A pure module is available without a host capability. `std::math`'s two random
members require `entropy`; the rest of the module does not.

## Alternatives considered

### Per-module capability notes

**Cost.** Every chapter would repeat the profile and capability language, and a
reader could not see the whole surface in one place. Rejected; the central
section is the inventory's companion.

### A separate `platform.md` chapter

**Cost.** It adds a chapter for a short table and splits the classification
from the inventory it describes. Rejected; `modules/README.md` already owns the
inventory and the shared conventions.

### Three profiles: pure, mixed, host

**Cost.** It makes the inventory harder to read and invites a per-member
profile system. A host module with a pure member is still a host module; the
module chapter can name the exception. Rejected.

### Add an `os` capability

**Cost.** The layering decision defines `process`, `fs`, and the others; adding
`os` here would create a second capability vocabulary. `std::os` maps to
`process` for the environment, working directory, identity, and executable, and
to `fs` for the host directories. A later change can split `os` out if the
mapping proves too coarse. Rejected for now.

### Leave the inventory unclassified

**Cost.** A hostless target would have no defined standard-library surface, and
`std::math::random`'s `entropy` dependency would stay invisible. Rejected.

## Consequences

- A hostless target has a defined surface: the pure modules, no host module, and
  the entropy-gated random members per `modules/math.md`.
- A host target provides the host modules when their capabilities are present.
- `std::os`'s two capability families are explicit: `process` for environment,
  working directory, identity, and executable; `fs` for host directories.
- `std::time` remains a host module; its calendar members are the example of a
  pure member inside a host module, not a promise of partial availability.
- An unavailable module or member is a build-time toolchain error, not a
  language diagnostic; the error name/code is F8.
- No member, signature, module, or language construct changes.
