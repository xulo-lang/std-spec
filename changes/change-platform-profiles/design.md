# Design: Platform Profiles and Capabilities

## The decision

`modules/README.md` gains `### 1.1 Platform profiles and capabilities` after
the inventory, and a portability-versus-availability note in `### 5.5`.
`modules/os.md` and `modules/time.md` qualify their total-member claims.

The classification:

| Profile | Modules |
|---------|---------|
| pure | `std::math` (except `random` and `random_int`), `std::json`, `std::regex`, `std::fmt`, `std::path`, `std::hint` |
| host | `std::time`, `std::io`, `std::fs`, `std::os`, `std::net`, `std::http`, `std::process` |

The capability table assigns every `std::os` member:

| Capability | Modules or members |
|------------|--------------------|
| `clock` | `std::time`; `std::http` optionally, for the server `Date` header |
| `entropy` | `std::math::random`, `std::math::random_int` |
| `fs` | `std::fs`; `std::os::tmp_dir`, `std::os::home_dir`, and `std::os::chdir` together with `os` |
| `io` | `std::io` |
| `net` | `std::net`, `std::http` |
| `os` | `std::os::getenv`, `std::os::setenv`, `std::os::unsetenv`, `std::os::cwd`, `std::os::pid`, `std::os::platform`, `std::os::arch`, `std::os::cpu_count`, `std::os::host_name`, `std::os::user_name`, `std::os::exec_path`; `std::os::tmp_dir`, `std::os::home_dir`, and `std::os::chdir` together with `fs` |
| `process` | `std::process` |

`memory` is a kernel and platform-port primitive, not a capability a standard
library module reaches directly.

A host module is available only when all its required capabilities are
present; `std::time` and `std::os` are gated as whole modules. `std::os`
requires the union `{os, fs}`: a target that has `os` but not `fs` does not
provide the module, even though `getenv`, `pid`, and the other identity members
use only `os`. A pure member of a host module is not separately promised; a
future change may add a named exception. The total-member claims in `os.md` and
`time.md` therefore hold on a target that provides the module's capabilities.

`std::http` optionally uses `clock`: a server writes a `Date` header from the
host clock, and a host without a clock omits it. An optional capability does
not gate the module.

## Alternatives considered

### Map `std::os` to `process` and `fs` instead of adding `os`

**Cost.** `host_name`, `platform`, `arch`, and `cpu_count` describe the host,
not the process; `user_name` and `exec_path` are host identity. Calling them
`process` would mislead. The layering decision now defines `os` for this
surface. Rejected.

### Keep the `os` capability out and gate `std::os` on `process`

**Cost.** Same mislabelling: `std::process` is process control, not host
identity. Rejected.

### A pure-member exception

**Cost.** It is more precise for `std::time`'s calendar members, but it needs a
per-member exception table and matching edits in `os.md` and `time.md`. The
layering decision treats host modules as wholly unavailable; gating the whole
module is the consistent first version. A future change can add named pure
members. Rejected for now.

### Per-module capability notes

**Cost.** Duplication and no central view. Rejected.

### A separate `platform.md` chapter

**Cost.** More ceremony for a short table; `modules/README.md` already owns the
inventory and the shared conventions. Rejected.

### Three profiles: pure, mixed, host

**Cost.** It complicates the inventory and invites a per-member profile system.
A host module with a pure member is still a host module. Rejected.

### Make optional capabilities gate availability

**Cost.** `std::http` can serve without a clock by omitting `Date`; gating it
would remove a usable module. Optional capabilities are separate from required
ones. Rejected.

## Consequences

- A hostless target has a defined surface: the pure modules, no host module, and
  the entropy-gated random members per `modules/math.md`.
- `std::os` has a complete assignment: `os` for environment, working directory,
  identity, hardware, and executable; `fs` + `os` for host directories and
  `chdir`.
- `std::time` and `std::os` are gated as whole modules; their `os.md`/`time.md`
  total claims hold on a target that provides the module's capabilities.
- A target with `os` but no `fs` provides no `std::os`; that is the cost of the
  uniform whole-module rule.
- `std::http` optionally uses `clock`; a host without a clock omits `Date`.
- §5.5 distinguishes portability from availability.
- An unavailable module or member is a build-time toolchain error, not a
  language diagnostic; the error name/code is F8.
- No member, signature, module, or language construct changes.
