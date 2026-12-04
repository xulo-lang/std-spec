# The `std` Root — Delta: Platform Profiles and Capabilities

> **Delta** — adds `### 1.1 Platform profiles and capabilities` after the
> module inventory in `modules/README.md`; no other passage changes.

## 1.1 Platform profiles and capabilities

Add this section after the inventory table and before `## 2. Reaching the
standard library`:

The inventory lists the complete face of `std`; a target provides a subset of
it according to its **platform profile** and the capabilities its platform port
supplies.

| Profile | Modules |
|---------|---------|
| pure | `std::math` (except `random` and `random_int`), `std::json`, `std::regex`, `std::fmt`, `std::path`, `std::hint` |
| host | `std::time`, `std::io`, `std::fs`, `std::os`, `std::net`, `std::http`, `std::process` |

A pure module reaches no host capability; it may use the kernel's values,
collections, and GC. A host module reaches one or more capabilities:

| Capability | Modules or members |
|------------|--------------------|
| `clock` | `std::time` |
| `entropy` | `std::math::random`, `std::math::random_int` |
| `fs` | `std::fs`; the host-directory members of `std::os` |
| `io` | `std::io` |
| `net` | `std::net`, `std::http` |
| `process` | `std::process`; the environment, working-directory, process-identity, and executable-path members of `std::os` |

`memory` is a kernel and platform-port primitive, not a capability that a
standard-library module reaches directly; a pure module's use of the heap and
GC does not make it a host module.

A host module is available only when its capabilities are present, even if one
of its members is otherwise pure; a module chapter MAY state that such a member
remains available without the capability, but this section does not promise
such an exception. `std::time`'s ISO 8601 calendar members are the current
example of pure members inside a host module; the module's availability still
follows the `clock` capability.

A target that supplies no capability for a module or member does not provide
it. A **hostless** target provides the pure modules and no host module; a pure
member that requires a capability — `std::math::random` and `random_int` when
`entropy` is absent — is unavailable. The toolchain reports an unavailable
module or member at build time; this is not a language diagnostic. The
standard-library layering decision defines the profile and capability names,
and `modules/math.md` defines the random stream's seed and availability.
