# The `std` Root

`std` is a built-in namespace root: the compiler provides it, it is backed by
no file, no manifest entry, and no package initialization, and every program
reaches it without declaring anything. The head `std` has exactly one level
of children — the **modules** — and each module owns a set of members
(constants, functions, or types) selected with `::`.

Version 0.1 defines thirteen modules. The set is closed: a path whose module is
not one of the thirteen does not resolve (`E0607`), and a member a module has not
listed below does not exist (`E0601`). New modules and new members enter
through the workflow in [`../changes/`](../changes/README.md).

This chapter owns how the library is *reached* and what its modules hold in
common. Each member's meaning is specified in its own module chapter.

## 1. Module inventory

| Module | What it covers | Chapter |
|--------|----------------|---------|
| `std::math` | mathematical constants; float and integer functions; random draws | [`math.md`](math.md) |
| `std::time` | wall and monotonic clocks; sleep; ISO 8601 text and calendar fields | [`time.md`](time.md) |
| `std::io` | the process streams: writes, flush, reads, terminal probes | [`io.md`](io.md) |
| `std::fs` | whole-file read/write/append in text and bytes; timestamps; permission bits; exclusive creation; inspection; path resolution; copy and rename; existence; removal; directories and tree walk; temporaries | [`fs.md`](fs.md) |
| `std::path` | portable POSIX path string operations | [`path.md`](path.md) |
| `std::os` | environment; working directory; host directories; process identity; executable path | [`os.md`](os.md) |
| `std::net` | TCP sockets over opaque numeric handles | [`net.md`](net.md) |
| `std::http` | HTTP/1.1 client and server over the TCP primitives | [`http.md`](http.md) |
| `std::process` | exit status; argv; child capture; command building and child handles | [`process.md`](process.md) |
| `std::json` | parse, stringify, and validate the JSON value model | [`json.md`](json.md) |
| `std::regex` | `RegExp`, `RegexMatch`, substitution, and splitting | [`regex.md`](regex.md) |
| `std::fmt` | formatted text from a template and values: verbs, flags, width, and precision | [`fmt.md`](fmt.md) |
| `std::hint` | identity, branch-prediction, and spin-wait hints | [`hint.md`](hint.md) |

### 1.1 Platform profiles and capabilities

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

## 2. Reaching the standard library

### 2.1 Qualified paths

The qualified form needs no `use`:

```xulo
std::io::println("hello")
std::math::floor(3.7)                 // ok
let z = std::math::sqrt(2.25)         // ok: 1.5
```

Three rules bind the head:

1. **`std` is a namespace, not a value.** Using `std`, or a module path with
   no member — `std::math` — as a value or a callee is rejected (`E0607`).
   Only `std::<module>::<member>` denotes something.
2. **A namespace is not a value either.** `let m = std::math;` is rejected
   (`E0607`). Reach members through a path or a `use` binding.
3. **A module member may be constant or function.** `std::math::PI` reads as
   an ordinary `float` value; `std::math::floor(3.7)` as an ordinary call.

### 2.2 `use` forms

Six forms bind `std` names. Each binds under a **local name** — by default
the last segment, or the name after `as`:

| Form | Binds | Example |
|------|-------|---------|
| `use std::<module>;` | the module's namespace under `<module>` | `use std::math;` — then `math::floor(3.7)` |
| `use std::<module> as <alias>;` | the module's namespace under `<alias>` | `use std::io as io;` — then `io::print("x")` |
| `use std::<module>::<name>;` | one member | `use std::math::floor;` — then `floor(3.7)` |
| `use std::<module>::{a, b};` | a group of members | `use std::io::{flush, eprint};` |
| `use std::<module>::*;` | the module's **face** (§ 3) | `use std::math::*;` — the constants and 37 functions |
| `use type std::<module>::<Type>;` | a name for types only | `use type std::regex::RegExp;` |

Notes:

- A namespace binding reached through its alias accepts the same member
  selection as the qualified path — `io::print(…)` and `std::io::print(…)`
  denote the same member — including `std::io`'s withheld `print`/`println`
  (§ 3) and the glob form through the alias: `use m::*` on `m = std::math`
  binds the same face as `use std::math::*`.
- Binding a name the program already declared, or a second binding of one
  name, is a collision (`E0104`).
- An unused binding warns (`W0102`).
- A type-only binding used as a value or callee is rejected (`E0606`).

### 2.3 `use` forms this specification rejects

| Rejected | Code | Because |
|----------|------|---------|
| `use std;` | `E0607` | the root has no members of its own; bind a module, a member, or the face |
| `use std::regex;` · `use std::regex as R;` | `E0607` | `std::regex` has no value namespace; import its names — `use std::regex::{RegExp, RegexError}` |
| `use std::foo;` (unknown module) | `E0607` | the thirteen modules are the whole tree |
| `use std::math::floor::x;` (too deep) | `E0607` | members have no children |
| `use std::math::nope;` | `E0601` | `module `std::math` does not export `nope`` |
| `use std::io::print;` · `use std::io::{print};` | `E0601` | `print` is a prelude intrinsic name and cannot be rebound by a `use` |
| `use std::io as print;` (any local name that is `print`, `println`, `str`, or `assert`) | `E0601` | same refusal; alias under another name |

`std::io`'s `print`/`println` are the case behind the last two rows: the
bare prelude names are intrinsics of the language, and a `use` binding under
those names would type-check as the member while the runtime resolves the
intrinsic. The qualified path and a namespace alias reach the same member
without the ambiguity.

### 2.4 Shadowing: which `math` wins

For a bare head the resolver tries, in order: **bindings in scope** (namespaces
and aliases from `use`), **manifest packages**, the **root modules of the
program**, and only then the **built-in `std` tree**. One consequence:

- A program that declares a package or root module named `math`, `json`,
  `net`, … shadows the bare spelling, and `math::floor(…)` is legal *for that
  program* — it names their module, not `std::math`. The shadow does not
  change `std::math::…`.

`std` itself has no shadow: a manifest MUST NOT map a dependency to the path
name `std`, a root-level `mod std` is rejected by the language (`E0114`), and a
`use` or `pub use` binding whose local name is `std` is rejected the same way.
The package manager reports the manifest error before checking begins. The
resolver's last step is therefore always the built-in tree, and `std::…` always
denotes the standard library when the standard library is available.

One import keeps its own code: `use std;` names the root itself, not another
module or member under a `std` local name, so its failure is `E0607` (§ 2.3).
`E0114` applies when a `use` gives the name `std` to another module or member —
`use std::math as std`, `use dep::std`, or a glob that contributes `std`.

### 2.5 Spellings that are rejected

`std` members are named only through `std`. When the head is not shadowed
(§ 2.4), these are errors (`E0607`), each hinting at the qualified spelling:

```xulo
math::floor(3.7)         // error[E0607]: `math` lives under `std`: use `std::math::floor`
json::parse("[]")        // error[E0607]: `json` lives under `std`: use `std::json::parse`
Math::PI                 // error[E0607]: `Math` lives under `std`: use `std::math::PI`
Time::now()              // error[E0607]: `Time` lives under `std`: use `std::time::now`
Json::parse("[]")        // error[E0607]: `Json` lives under `std`: use `std::json::parse`
Fs::read("a.txt")        // error[E0607]: `Fs` lives under `std`: use `std::fs::read`
```

Both the bare module heads and the capital namespace spellings are pre-`std`
spellings this specification does not define; the migration from the prelude
`Math`/`Time` namespaces is tracked in
[`../README.md`](../README.md) § 1.3. The `Task` namespace and the intrinsics
`print`, `println`, `str`, `assert` are **not** std members — they stay with
the prelude, and `Task::…` remains valid spelling.

A user type, enum, or trait with one of these names takes the spelling for
itself first, exactly as in § 2.4: the rejection is for heads that resolve to
nothing else.

## 3. Module faces

The table lists each module's **exported** members; the **face** — the set
of names its glob binds — coincides with the exports for twelve modules, and
`std::io` withholds two of its ten (see the note below).

| Module | Constants | Functions | Types |
|--------|-----------|-----------|-------|
| `std::math` | `PI` `E` `TAU` `INFINITY` `NAN` | `abs` `min` `max` `sign` `sqrt` `cbrt` `pow` `hypot` `clamp` `floor` `ceil` `round` `trunc` `to_fixed` `sin` `cos` `tan` `asin` `acos` `atan` `atan2` `log` `log2` `log10` `log1p` `exp` `expm1` `random` `random_int` `wrapping_add` `wrapping_sub` `wrapping_mul` `pop_count` `count_leading_zeros` `count_trailing_zeros` `rotate_left` `rotate_right` | — |
| `std::time` | — | `now` `now_nanos` `monotonic` `monotonic_nanos` `sleep` `format` `parse` `parts` `from_parts` `weekday` | — |
| `std::io` | — | `print` `println` `eprint` `eprintln` `flush` `read_line` `read` `read_n` `stdin_is_tty` `stdout_is_tty` | — |
| `std::fs` | — | `read` `read_bytes` `write` `write_bytes` `append` `append_bytes` `create_new` `touch` `set_times` `set_mode` `exists` `realpath` `stat` `copy` `rename` `remove` `mkdir` `read_dir` `walk` `remove_dir` `temp_file` `temp_file_in` `temp_dir` `temp_dir_in` | — |
| `std::path` | — | `is_absolute` `join` `dirname` `basename` `split` `ext` `stem` `with_ext` `normalize` `relative` | — |
| `std::os` | — | `getenv` `setenv` `unsetenv` `cwd` `chdir` `tmp_dir` `home_dir` `pid` `platform` `arch` `host_name` `user_name` `exec_path` `cpu_count` | — |
| `std::net` | — | `tcp_listen` `tcp_accept` `tcp_connect` `sock_read` `sock_write` `sock_shutdown` `sock_shutdown_write` `sock_close` `sock_local_addr` `sock_peer_addr` | — |
| `std::http` | — | `fetch` `request` `listen` | `Request` `Response` `Server` |
| `std::process` | — | `exit` `args` `run` `exec` `launch` | `Command` `Child` |
| `std::json` | — | `parse` `stringify` `valid` | — |
| `std::regex` | — | — | `RegExp` `RegexError` `RegexMatch` |
| `std::fmt` | — | `format` | — |
| `std::hint` | — | `black_box` `likely` `spin_loop` `unlikely` | — |

**`std::io` exports ten functions and withholds two from its face.**
`print` and `println` are members — `std::io::print(…)` is a checked, typed
call to the flushing stream write ([`io.md`](io.md)) — but they are withheld
from the glob face and from single/group `use`, because their local names are
the prelude intrinsics (`E0601`, § 2.3). Reach them through the qualified
path or a namespace alias:

```xulo
std::io::print("io: ")           // ok: the flushing write
use std::io as io;
io::println("hello stdout")       // ok: same member, aliased
use std::io::*;                   // ok: eprint eprintln flush read_line read read_n stdin_is_tty stdout_is_tty
// print("hi") after the glob is the prelude intrinsic — different buffering
// (see io.md), and `use std::io::print;` is error[E0601]
```

**`std::regex` holds types and no values.** Its three types are visible to
the checker without an import — annotation positions resolve them — while
*using* them as expressions (`RegExp::compile(…)`) requires a binding:
`use std::regex::{RegExp}` or `use std::regex::*`. That is why its namespace
form is refused (§ 2.3): there is no value namespace to bind.

## 4. Checking a member call

A call to a `std` member is checked exactly like a call to any other
function, against the signature this specification gives it:

- **Arity** is fixed by the signature; too few or too many arguments are
  `E0207`. Nineteen members accept optional trailing arguments, each with
  the range its chapter states: `std::process::run` (1–3), `std::process::exec`
  (2–4), `std::process::launch` (1–3), `std::net::tcp_connect` (1–2),
  `std::net::tcp_accept` (1–2), `std::net::sock_read` (2–3),
  `std::net::sock_write` (2–3), `std::http::fetch` (1–2),
  `std::http::request` (2–5), `Response::text` (1–2),
  `Response::json` (1–2), `RegExp::compile` (1–2),
  `std::fs::temp_file` and `std::fs::temp_dir` (0–1),
  `std::fs::temp_file_in` and `std::fs::temp_dir_in` (1–2),
  `std::json::stringify` (1–2), `std::fmt::format` (1–2),
  `std::time::from_parts` (3–7). An omitted
  argument takes the default its chapter states.
- **Argument types** are the signature's parameter types; a non-assignable
  argument is `E0202`. Literals coerce as the language's coercion table
  allows (`spec/expressions/literals.md`).
- **Explicit type arguments** are never accepted: `std::json::parse<int>(…)`
  is `E0807`. No `std` member has a type parameter in version 0.1.
- **Operand-typed result.** `std::hint::black_box(value)` has the static type
  of its operand, and that derived type is the one the ordinary assignability
  rules see. `std::hint::black_box(3)` is an `int`, so
  `let x: string = std::hint::black_box(3)` is `E0201`; the result is not
  `any`. `T` in [`hint.md`](hint.md)'s signature is a metavariable for the
  operand's type, derived at each call; it is not a declared type parameter
  and not a type argument a caller writes.
- **Constants are values, not callables**: `std::math::PI(…)` is rejected
  (`E0204`, *not callable*).
- **Unknown members** are `E0601`: ``module `std::json` has no member
  `dumps` `` — the same code a `use` of a non-member gets.
- **A capital or bare head** that reaches a `std` member is `E0607`
  (§ 2.5), even when the member exists.

### Well-formedness summary

| Rule | Code | Example |
|------|------|---------|
| `std` or a module path used as a value or callee | `E0607` | `let s = std;` · `std::math(1)` |
| bare module head; capital namespace head (when the head is not shadowed) | `E0607` | `fs::read("a")` · `Math::PI` |
| unknown module under `std` | `E0607` | `use std::foo;` · `std::foo::x()` |
| unknown member under `std` | `E0601` | `std::json::dumps(…)` · `use std::math::nope;` |
| a `std::regex` type in expression position with no binding | `E0101` | `RegExp::compile("a")` with no `use std::regex::…` (see [`regex.md`](regex.md)) |
| `use` binding under a prelude intrinsic name | `E0601` | `use std::io as print;` |
| `use std;` · `use std::regex;` | `E0607` | see § 2.3 |
| type-only binding used as a value | `E0606` | `use type std::math::floor;` then `floor(3.7)` |
| two bindings of one name; glob overlapping a declaration | `E0104` | `use std::math::floor;` in a module with `fn floor` |
| wrong argument count | `E0207` | `std::math::min(1, 2, 3)` |
| non-assignable argument | `E0202` | `std::fs::read(42)` |
| explicit type arguments on a `std` call | `E0807` | `std::json::parse<int>("[]")` |
| constant called | `E0204` | `std::math::PI(2.0)` |
| unused `use` | `W0102` | `use std::path::join;` with no use of `join` |
| module-scope declaration bearing a prelude reserved name (language rule; applies to any file) | `E0106` | `fn print(…)` |

Member names are **not** reserved: a module MAY declare `fn read`, `fn
normalize`, or `struct RegExp`; such a declaration stands for its own module
and does not conflict with `std` — only the prelude's four intrinsic names
are reserved for declarations.

## 5. Shared conventions

These hold in every module chapter; a chapter that deviates says so
explicitly.

### 5.1 Failures are values

Every fallible `std` member returns the built-in `Result<T, Error>` — with
one exception: `std::regex::RegExp::compile` returns that module's own
`RegexError` ([`regex.md`](regex.md)). No member throws, catches, or panics
on the program's inputs (chapters state the argument domains that are
runtime failures). Failures arrive in the `Err` slot and are handled by
`match`, by `?`, or by ignoring the value:

```xulo
fn read_config(path: string): Result<string, Error> {
  match std::fs::read(path) {
    Result::Ok(text) => Result::Ok(text)
    Result::Err(e) => Result::Err(e)      // or: std::fs::read(path)?
  }
}

match std::fs::write("./a.txt", "hello std") {
  Result::Ok(_) => null
  Result::Err(e) => std::io::eprintln(e.message)
}
```

`Error` carries one field, `message: string`. Message text is informative
([`../README.md`](../README.md) § 3.5): the contract is the `Err` shape and
the failure *classes* a chapter enumerates.

Failure classes say what an `Err` may mean, not what a caller can detect:
a member returning `Result<T, Error>` gives every `Err` the same shape, and
message text is never a discriminator — a program or test MUST NOT recover
a class by matching it ([`../README.md`](../README.md) § 3.5, rule 5). A
caller branches only on what a member offers as data: a `code`, an absence
(`Ok(null)`), a probe such as `exists`/`stat`, or a byte twin such as
`read_bytes`. A member that must let callers recover a class carries a
domain error type in the `E` slot instead; that is a deliberate cost,
because `?` requires the enclosing function's `E` to match and the value
then does not compose with `Result<_, Error>`
([`xulo-spec/error-handling.md`](../xulo-spec/error-handling.md)).

### 5.2 Absence is `null`

A member whose result may simply *not exist* — end of stream, an unset
variable, no match, a relation no string can name — returns `T?` and yields
`null` for that case. Absence is data, not failure, and a member never
reports it as `Err`:

| Absence | Member |
|---------|--------|
| end of input | `std::io::read_line()` → `null`; `std::io::read_n(max)` → `null` |
| no match | `std::regex::RegExp.find` → `null`; `RegexMatch.group` → `null` for group 0, out of range, a non-participating group, or an unknown name |
| no relative path | `std::path::relative` → `null` when one side is absolute and the other relative, or when `from` would climb above the shared anchor |
| variable not set | `std::os::getenv` → `Ok(null)` (set but the operation failed → `Err`) |
| no header, query, or form value | `std::http::Request.header` / `Request.query_value` / `Request.form_value` / `Response.header` → `null` |

### 5.3 Total, fallible, and runtime failure

- **Total** members return their type directly, for every admissible
  argument — `std::path::join`, `std::math::sqrt`, `std::os::pid`.
- **Fallible** members return `Result<T, Error>` — `std::fs::read`,
  `std::net::tcp_connect`, `std::json::parse`.
- **Optional** members return `T?`, or `Result<T?, Error>` when they are both.
- A **runtime failure** — a condition that stops the program, as
  `spec/memory-and-runtime.md` defines it — occurs only where a chapter
  states the argument domain (for example `std::math::to_fixed`'s `digits`
  range). Chapters mark those domains explicitly.

### 5.4 Units

Clocks and delays count in whole units named by the member, never by its
type: `now`, `monotonic`, and `sleep`'s argument are milliseconds; members
whose name ends in `_nanos` are nanoseconds; `std::time::now` counts
milliseconds since the Unix epoch. A unit is part of a member's documented
meaning, not part of its type.

### 5.5 Portability

| Portable (semantics fixed across hosts) | Host-dependent |
|-------------------------------------------|----------------|
| `std::math`, `std::time`, `std::json`, `std::regex`, `std::path`, `std::fmt`, `std::hint` | `std::fs`, `std::os`, `std::net`, `std::http`, `std::process`, `std::io` |

`std::path` is the rule's illustration: it is portable **string** semantics
with POSIX rules regardless of the host, while `std::fs` follows the host's
path conventions. A path built portably with `std::path` and interpreted by
`std::fs` therefore agrees on POSIX hosts and may diverge elsewhere — a
chapter says so where it matters.

Portability and availability are different axes. The Portable column describes
semantics, not whether a target provides the module. `std::math`'s
deterministic members are portable; `random` and `random_int` depend on
`entropy`. `std::time`'s semantics are portable, but the module requires
`clock`. `std::os` is host-dependent in both senses.

### 5.6 Synchronous execution

Every member of version 0.1 is synchronous: the call returns when the host
operation completes. The members that can wait on the outside world for an
unbounded time — the `std::io` readers (`read_line`, `read`, `read_n`), the `std::net`
openers and reads/writes, the `std::http` client calls and server loop
(`fetch`, `request`, `Server::serve`), and the `std::process` child waiters
(`run`, `exec`, `Command::run`, `Child::wait`) — are the **blocking
members** named in the terminology table; while one waits, the caller does
not make progress. Asynchronous
variants are a roadmap candidate (`std::async`, [`../README.md`](../README.md)
§ 1.2), not part of this version. The single member returning a task is
`std::time::sleep`, whose `Task<unit>` must be awaited in an `async` body;
discarding it is `E0218`.

### 5.7 Determinism

Where a chapter claims it, a conforming implementation produces the same
result for the same inputs on every host: `std::json`'s output order, every
`std::fmt` result, every `std::hint` result, every `std::path` member, every
`std::regex` match, and `std::time`'s calendar
members (`format`, `parse`, `parts`, `from_parts`, `weekday`) are
deterministic.
Transcendental `std::math` functions (`sin`, `log`, `exp`, …) delegate to the
host's math library and MAY differ from another implementation in the last
bits; the classification rules (NaN, infinity), rounding, and wrapping
members are fixed by their chapters.

### 5.8 Text and bytes

Every `string` in the library is UTF-8 text, and the streams carry text
only: the `std::io` readers and `std::fs::read` require valid UTF-8 and
fail otherwise, while `std::net::sock_read` and `std::http` bodies decode
lossily, replacing each invalid sequence with U+FFFD. Arbitrary content
crosses the **file** boundary through `std::fs`'s byte twins —
`read_bytes`, `write_bytes`, `append_bytes` — whose unit is `List<u8>` and
which never decode. A string's `.bytes()` reaches its bytes, but the
language has neither a bytes-to-string nor an integer-to-`u8` conversion:
bytes become text only when a text reader accepts them as valid UTF-8, and
byte values come from text, from files, or from literals. A byte-level
surface for the streams (`std::io`, `std::net`, `std::http`) is a roadmap
candidate ([`../README.md`](../README.md) § 1.2), and a std written in Xulo
needs a native platform layer for it (§ 1.1).
