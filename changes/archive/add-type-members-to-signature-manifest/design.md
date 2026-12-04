# Design: Type Rows in the Manifest

## The decision

The manifest gains three nested sections under `[[module]]`:

```toml
[[module.type]]
name = "Response"

[[module.type.field]]
name = "status"
type = "number"

[[module.type.member]]
name = "text"
kind = "static"
params = ["string", "number"]
ret = "Response"
optional_tail = 1
```

`kind` is `field`, `method`, or `static` by virtue of the section: fields live
under `[[module.type.field]]`, and `[[module.type.member]]` carries a `kind` of
`"method"` or `"static"`. `params` and `ret` use the same spellings as module
functions, plus the type names themselves and member-only forms
(`fn(Request): Response`, `number | string`, `List<RegexMatch>`).

The manifest stays at version 1. The new sections are additive: a consumer that
reads only `[[module.member]]` continues to see the same 136 constants and
functions.

## Where each type row comes from

`signature-index.md` already spells the type rows as prose:

| Row shape | Example | Parsed into |
|-----------|---------|-------------|
| `type { … }` | `RegexError` | fields |
| `type; fields …, methods …` | `Request` | fields, methods |
| `type; static …, methods …` | `RegExp` | statics, methods |
| `type; methods …` | `Child` | methods |

The validator splits a type row on top-level `;`, reads `fields`/`static`/
`setters`/`methods` as the member kind, and parses each backticked
`fn name(…): ret` with balanced parentheses (a parameter may itself be a
function type, `fn(Request): Response`). Field lists are backticked
`name: type` items; a record body `{ … }` is split on top-level commas.

## Alternatives considered

### Mark type members as ordinary `[[module.member]]` rows with a `type` key

**Cost.** The module-member table is keyed by `(module, name)`; two types may
place a member with the same name (`header` on `Request` and `Response`), and
type members are not reached through the module namespace. A flat row would
need a fourth key component and would change the meaning of every existing
consumer. Rejected.

### Keep types hand-written in each checker

**Cost.** This is the status quo and the reason for the change: eight type
entries and two member tables duplicated what the index already states, and a
signature edit had to be mirrored by hand. Rejected.

### Parse the module chapters instead of the index

**Cost.** The index is already the compact, validated member surface; parsing
the chapters' prose and tables would be larger and less stable. The index stays
the human-readable source. Rejected.

## Consequences

- `--emit` writes 8 type blocks after the module members.
- The validator reports a missing, extra, or mismatched type, field, or member
  exactly as it does for module members.
- The statics are present in the manifest even though the current checker keeps
  its own argument diagnostics; a later change can replace those tables without
  touching the manifest again.
- `README.md` §1.4 no longer says type members are deferred.
