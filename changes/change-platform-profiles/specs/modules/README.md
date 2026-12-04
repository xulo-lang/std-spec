# The `std` Root — Delta: Platform Profiles and Capabilities

> **Delta** — adds `### 1.1 Platform profiles and capabilities` after the
> module inventory and a note to `### 5.5 Portability` in `modules/README.md`;
> no other passage changes.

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
| `clock` | `std::time`; `std::http` optionally, for the server `Date` header |
| `entropy` | `std::math::random`, `std::math::random_int` |
| `fs` | `std::fs`; `std::os::tmp_dir`, `std::os::home_dir`, and `std::os::chdir` together with `os` |
| `io` | `std::io` |
| `net` | `std::net`, `std::http` |
| `os` | `std::os::getenv`, `std::os::setenv`, `std::os::unsetenv`, `std::os::cwd`, `std::os::pid`, `std::os::platform`, `std::os::arch`, `std::os::cpu_count`, `std::os::host_name`, `std::os::user_name`, `std::os::exec_path`; `std::os::tmp_dir`, `std::os::home_dir`, and `std::os::chdir` together with `fs` |
| `process` | `std::process` |

`memory` is a kernel and platform-port primitive, not a capability that a
standard-library module reaches directly; a pure module's use of the heap and
GC does not make it a host module.

A host module is available only when all its required capabilities are
present; its members are not separately promised. `std::time` and `std::os`
are gated as whole modules: their total members are total on a target that
provides the module's capabilities. `std::os` requires the union `{os, fs}`:
a target that misses either capability does not provide the module, even for
the members that use only one of the two. A module chapter MAY, in a future
change, name a pure member that remains available without the capability; this
section does not define one.

A target that supplies no capability for a module or member does not provide
it. A **hostless** target provides the pure modules and no host module; a pure
member that requires a capability — `std::math::random` and `random_int` when
`entropy` is absent — is unavailable. The toolchain reports an unavailable
module or member at build time; this is not a language diagnostic. The
standard-library layering decision defines the profile and capability names,
and `modules/math.md` defines the random stream's seed and availability.

`std::http` also uses `clock` optionally: a server writes a `Date` header from
the host clock, and a host without a clock omits it ([`http.md`](http.md)). An
optional capability does not gate the module.

## 5.5 Portability

Add this paragraph after the existing table and the `std::path` illustration:

Portability and availability are different axes. The Portable column describes
semantics, not whether a target provides the module. `std::math`'s
deterministic members are portable; `random` and `random_int` depend on
`entropy`. `std::time`'s semantics are portable, but the module requires
`clock`. `std::os` is host-dependent in both senses.
