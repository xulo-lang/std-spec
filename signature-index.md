# Signature Index

Every member of the thirteen modules in one list, ordered case-insensitively by
member name. Constants show their type; a type's row shows it together with its
callable members. The face of each module — the names its
glob binds — is [`modules/README.md`](modules/README.md) § 3; where this
index and a chapter disagree, the chapter governs.

Notation: [`README.md`](README.md) § 3.4 — `T?` optional, `T | U` union,
`fn(A): R` a function, `Task<T>` an asynchronous computation, `Result<T, E>`
the built-in result, `{ f: T, … }` a structural object, `never` a call that
returns no value at all.

`signature-manifest.toml` is the machine-readable counterpart of this index;
the two are validated against each other. A signature change edits the manifest
and updates this index.

| Member | Signature | Module |
|--------|-----------|--------|
| `abs` | `fn(x: number): number` | `std::math` |
| `acos` | `fn(x: float): float` | `std::math` |
| `append` | `fn(path: string, contents: string): Result<unit, Error>` | `std::fs` |
| `append_bytes` | `fn(path: string, bytes: List<u8>): Result<unit, Error>` | `std::fs` |
| `arch` | `fn(): string` | `std::os` |
| `args` | `fn(): List<string>` | `std::process` |
| `asin` | `fn(x: float): float` | `std::math` |
| `atan` | `fn(x: float): float` | `std::math` |
| `atan2` | `fn(y: float, x: float): float` | `std::math` |
| `basename` | `fn(path: string): string` | `std::path` |
| `black_box` | `fn(value: T): T` — `T` is the operand's static type; no type argument is written | `std::hint` |
| `cbrt` | `fn(x: float): float` | `std::math` |
| `ceil` | `fn(x: float): int` | `std::math` |
| `chdir` | `fn(path: string): Result<unit, Error>` | `std::os` |
| `Child` | type; methods `fn wait(): Result<{ stdout: string, stderr: string, code: number }, Error>`, `fn kill(): Result<unit, Error>`, `fn pid(): number` | `std::process` |
| `clamp` | `fn(x: number, lo: number, hi: number): number` | `std::math` |
| `Command` | type; static `fn shell(cmd: string): Command`, `fn direct(program: string, args: List<string>): Command`; setters `fn input(s: string): Command`, `fn cwd(path: string): Command`, `fn env(name: string, value: string): Command`, `fn timeout(ms: u64): Command`; methods `fn run(): Result<{ stdout: string, stderr: string, code: number }, Error>`, `fn launch(): Result<Child, Error>` | `std::process` |
| `copy` | `fn(from: string, to: string): Result<unit, Error>` | `std::fs` |
| `cos` | `fn(x: float): float` | `std::math` |
| `count_leading_zeros` | `fn(x: int): int` | `std::math` |
| `count_trailing_zeros` | `fn(x: int): int` | `std::math` |
| `cpu_count` | `fn(): number` | `std::os` |
| `create_new` | `fn(path: string, contents: string): Result<unit, Error>` | `std::fs` |
| `cwd` | `fn(): Result<string, Error>` | `std::os` |
| `dirname` | `fn(path: string): string` | `std::path` |
| `E` | `float` (constant) | `std::math` |
| `eprint` | `fn(text: string): Result<unit, Error>` | `std::io` |
| `eprintln` | `fn(text: string): Result<unit, Error>` | `std::io` |
| `exec` | `fn(program: string, args: List<string>, input: string? = null, timeout: u64? = null): Result<{ stdout: string, stderr: string, code: number }, Error>` | `std::process` |
| `exec_path` | `fn(): Result<string, Error>` | `std::os` |
| `exists` | `fn(path: string): bool` | `std::fs` |
| `exit` | `fn(code: number): never` | `std::process` |
| `exp` | `fn(x: float): float` | `std::math` |
| `expm1` | `fn(x: float): float` | `std::math` |
| `ext` | `fn(path: string): string` | `std::path` |
| `fetch` | `fn(url: string, timeout: u64? = null): Result<Response, Error>` | `std::http` |
| `floor` | `fn(x: float): int` | `std::math` |
| `flush` | `fn(): Result<unit, Error>` | `std::io` |
| `format` | `fn(template: string, args: List<any> = []): string` | `std::fmt` |
| `format` | `fn(ms: u64): string` | `std::time` |
| `from_parts` | `fn(year: int, month: int, day: int, hour: int = 0, minute: int = 0, second: int = 0, millisecond: int = 0): u64` | `std::time` |
| `getenv` | `fn(name: string): Result<string?, Error>` | `std::os` |
| `home_dir` | `fn(): Result<string, Error>` | `std::os` |
| `host_name` | `fn(): Result<string, Error>` | `std::os` |
| `hypot` | `fn(a: float, b: float): float` | `std::math` |
| `INFINITY` | `float` (constant) | `std::math` |
| `is_absolute` | `fn(path: string): bool` | `std::path` |
| `join` | `fn(a: string, b: string): string` | `std::path` |
| `launch` | `fn(cmd: string, input: string? = null, timeout: u64? = null): Result<Child, Error>` | `std::process` |
| `likely` | `fn(condition: bool): bool` | `std::hint` |
| `listen` | `fn(addr: string): Result<Server, Error>` | `std::http` |
| `log` | `fn(x: float): float` | `std::math` |
| `log10` | `fn(x: float): float` | `std::math` |
| `log1p` | `fn(x: float): float` | `std::math` |
| `log2` | `fn(x: float): float` | `std::math` |
| `max` | `fn(a: number, b: number): number` | `std::math` |
| `min` | `fn(a: number, b: number): number` | `std::math` |
| `mkdir` | `fn(path: string): Result<unit, Error>` | `std::fs` |
| `monotonic` | `fn(): u64` | `std::time` |
| `monotonic_nanos` | `fn(): u64` | `std::time` |
| `NAN` | `float` (constant) | `std::math` |
| `normalize` | `fn(path: string): string` | `std::path` |
| `now` | `fn(): u64` | `std::time` |
| `now_nanos` | `fn(): u64` | `std::time` |
| `parse` | `fn(text: string): Result<any, Error>` | `std::json` |
| `parse` | `fn(text: string): Result<u64, Error>` | `std::time` |
| `parts` | `fn(ms: u64): { year: int, month: int, day: int, hour: int, minute: int, second: int, millisecond: int }` | `std::time` |
| `PI` | `float` (constant) | `std::math` |
| `pid` | `fn(): number` | `std::os` |
| `platform` | `fn(): string` | `std::os` |
| `pop_count` | `fn(x: int): int` | `std::math` |
| `pow` | `fn(base: float, exp: float): float` | `std::math` |
| `print` | `fn(text: string): Result<unit, Error>` | `std::io` (not in the face) |
| `println` | `fn(text: string): Result<unit, Error>` | `std::io` (not in the face) |
| `random` | `fn(): float` | `std::math` |
| `random_int` | `fn(lo: int, hi: int): int` | `std::math` |
| `read` | `fn(path: string): Result<string, Error>` | `std::fs` |
| `read` | `fn(): Result<string, Error>` | `std::io` |
| `read_bytes` | `fn(path: string): Result<List<u8>, Error>` | `std::fs` |
| `read_dir` | `fn(path: string): Result<List<string>, Error>` | `std::fs` |
| `read_line` | `fn(): Result<string?, Error>` | `std::io` |
| `read_n` | `fn(max: number): Result<string?, Error>` | `std::io` |
| `realpath` | `fn(path: string): Result<string, Error>` | `std::fs` |
| `RegexError` | type `{ message: string }`; constructed only by `RegExp::compile`'s `Err` | `std::regex` |
| `RegexMatch` | type `{ value: string, index: int, end: int }` with `fn group(ref: number \| string): string?` | `std::regex` |
| `RegExp` | type; static `fn compile(pattern: string, flags: string?): Result<RegExp, RegexError>`; methods `fn test(input: string): bool`, `fn find(input: string): RegexMatch?`, `fn find_all(input: string): List<RegexMatch>` | `std::regex` |
| `relative` | `fn(from: string, to: string): string?` | `std::path` |
| `remove` | `fn(path: string): Result<unit, Error>` | `std::fs` |
| `remove_dir` | `fn(path: string): Result<unit, Error>` | `std::fs` |
| `rename` | `fn(from: string, to: string): Result<unit, Error>` | `std::fs` |
| `Request` | type; fields `method: string`, `path: string`, `query: List<{ name: string, value: string }>`, `form: List<{ name: string, value: string }>`, `headers: List<{ name: string, value: string }>`, `body: string`, `version: string`, `remote_addr: string`; methods `fn header(name: string): string?`, `fn query_value(name: string): string?`, `fn form_value(name: string): string?` | `std::http` |
| `request` | `fn(method: string, url: string, headers: List<{ name: string, value: string }>? = null, body: string? = null, timeout: u64? = null): Result<Response, Error>` | `std::http` |
| `Response` | type; fields `status: number`, `headers: List<{ name: string, value: string }>`, `body: string`; static `fn text(body: string, status: number = 200): Response`, `fn json(value: any, status: number = 200): Result<Response, Error>`; method `fn header(name: string): string?` | `std::http` |
| `rotate_left` | `fn(x: int, amount: u64): int` | `std::math` |
| `rotate_right` | `fn(x: int, amount: u64): int` | `std::math` |
| `round` | `fn(x: float): int` | `std::math` |
| `run` | `fn(cmd: string, input: string? = null, timeout: u64? = null): Result<{ stdout: string, stderr: string, code: number }, Error>` | `std::process` |
| `Server` | type; methods `fn addr(): Result<string, Error>`, `fn serve(handler: fn(Request): Response): Result<unit, Error>`; constructed only by `listen` | `std::http` |
| `set_mode` | `fn(path: string, mode: number): Result<unit, Error>` | `std::fs` |
| `set_times` | `fn(path: string, modified: u64): Result<unit, Error>` | `std::fs` |
| `setenv` | `fn(name: string, value: string): Result<unit, Error>` | `std::os` |
| `sign` | `fn(x: number): number` | `std::math` |
| `sin` | `fn(x: float): float` | `std::math` |
| `sleep` | `fn(ms: u64): Task<unit>` | `std::time` |
| `sock_close` | `fn(handle: number): Result<unit, Error>` | `std::net` |
| `sock_local_addr` | `fn(handle: number): Result<string, Error>` | `std::net` |
| `sock_peer_addr` | `fn(handle: number): Result<string, Error>` | `std::net` |
| `sock_read` | `fn(handle: number, max: number, timeout: u64? = null): Result<string?, Error>` | `std::net` |
| `sock_shutdown` | `fn(handle: number): Result<unit, Error>` | `std::net` |
| `sock_shutdown_write` | `fn(handle: number): Result<unit, Error>` | `std::net` |
| `sock_write` | `fn(handle: number, data: string, timeout: u64? = null): Result<number, Error>` | `std::net` |
| `spin_loop` | `fn(): unit` | `std::hint` |
| `split` | `fn(path: string): { dir: string, base: string, ext: string }` | `std::path` |
| `sqrt` | `fn(x: float): float` | `std::math` |
| `stat` | `fn(path: string): Result<{ kind: string, size: number, modified: u64, mode: number }, Error>` | `std::fs` |
| `stdin_is_tty` | `fn(): bool` | `std::io` |
| `stdout_is_tty` | `fn(): bool` | `std::io` |
| `stem` | `fn(path: string): string` | `std::path` |
| `string.replace` | `fn(pattern: RegExp, replacer: string \| fn(RegexMatch): string): string` | `std::regex` |
| `string.split` | `fn(re: RegExp): List<string>` | `std::regex` |
| `stringify` | `fn(value: any, indent: number? = null): Result<string, Error>` | `std::json` |
| `tan` | `fn(x: float): float` | `std::math` |
| `TAU` | `float` (constant) | `std::math` |
| `tcp_accept` | `fn(handle: number, timeout: u64? = null): Result<number, Error>` | `std::net` |
| `tcp_connect` | `fn(addr: string, timeout: u64? = null): Result<number, Error>` | `std::net` |
| `tcp_listen` | `fn(addr: string): Result<number, Error>` | `std::net` |
| `temp_dir` | `fn(prefix: string? = null): Result<string, Error>` | `std::fs` |
| `temp_dir_in` | `fn(dir: string, prefix: string? = null): Result<string, Error>` | `std::fs` |
| `temp_file` | `fn(prefix: string? = null): Result<string, Error>` | `std::fs` |
| `temp_file_in` | `fn(dir: string, prefix: string? = null): Result<string, Error>` | `std::fs` |
| `tmp_dir` | `fn(): string` | `std::os` |
| `to_fixed` | `fn(x: float, digits: int): string` | `std::math` |
| `touch` | `fn(path: string): Result<unit, Error>` | `std::fs` |
| `trunc` | `fn(x: float): int` | `std::math` |
| `unlikely` | `fn(condition: bool): bool` | `std::hint` |
| `unsetenv` | `fn(name: string): Result<unit, Error>` | `std::os` |
| `user_name` | `fn(): Result<string, Error>` | `std::os` |
| `valid` | `fn(text: string): bool` | `std::json` |
| `walk` | `fn(path: string): Result<List<string>, Error>` | `std::fs` |
| `weekday` | `fn(ms: u64): int` | `std::time` |
| `with_ext` | `fn(path: string, ext: string): string` | `std::path` |
| `wrapping_add` | `fn(a: int, b: int): int` | `std::math` |
| `wrapping_mul` | `fn(a: int, b: int): int` | `std::math` |
| `wrapping_sub` | `fn(a: int, b: int): int` | `std::math` |
| `write` | `fn(path: string, contents: string): Result<unit, Error>` | `std::fs` |
| `write_bytes` | `fn(path: string, bytes: List<u8>): Result<unit, Error>` | `std::fs` |
