# Design: `std` Cannot Be Shadowed

## The decision

§2.4 keeps the resolution order — bindings in scope, manifest packages, root
modules, then the built-in `std` tree — but `std` itself can never be the name
of a manifest package, a root module, or an alias. It therefore always falls
through to the built-in tree.

The enforcement points match the language specification's
`add-reserved-std-root`:

| Spelling | Rejected by | Result |
|----------|-------------|--------|
| a manifest dependency whose path name is `std` | the package manager | manifest error before checking |
| a root-level `mod std` (file-backed or inline) | the language | `E0114` |
| a `use`/`pub use` binding whose local name is `std`, in any module (except the bare `use std;`, which is `E0607`) | the language | `E0114` |

The remaining §2.4 bullet is unchanged: a package or root module named `math`
still shadows the bare `math`, and `std::math::…` still names the built-in
module.

§2.5's lead-in becomes neutral: the rejected spellings are errors because the
module is not shadowed (review §2.4), not because the program is assumed to be
"unshadowed" as a global property.

## Alternatives considered

### Keep the shadowing rule and document its consequences

**Cost.** This is the status quo. It keeps `std::` meaning dependent on the
manifest, so a dependency addition can silently redirect every qualified path.
The ambiguity is the reason the qualified spelling exists. Rejected.

### Reserve `std` only in the package manager

**Cost.** Single-file programs, tests, and generated sources that declare
`mod std` or alias `std` would still shadow the root. The manifest and the
header must agree. Rejected.

### Reserve `std` only in the language

**Cost.** A dependency path name is resolved before source names, so a manifest
entry named `std` would shadow the root with no header spelling to reject.
Rejected.

### State a precedence rule instead of a reservation

**Cost.** A rule such as "the built-in `std` outranks a dependency named `std`"
would keep the dependency usable under its key and make the qualified path
stable, but the same dependency would then be unreachable by its own path name
without an alias — a silent export of a name the program cannot use. Rejecting
the spelling with a direct repair (`alias`, or rename the module) is clearer.
Rejected.

## Consequences

- `std::` denotes the standard library whenever the standard library is
  available; no manifest entry, `mod`, or alias intercepts it.
- A program that currently relies on shadowing `std` must rename the
  dependency (or add `alias`) or rename the module/alias; the diagnostic names
  the repair.
- The `math`/`json`/`net` shadowing behaviour and the `E0607` hints in §2.5 are
  unchanged.
- `use std;` keeps its own diagnostic: it names the root, which has no members,
  so it stays `E0607` (§2.3). `E0114` applies only when a `use` gives the name
  `std` to another module or member; the chapter states the precedence so the
  two rules do not overlap.
- No member, signature, capability, or version change; the manifest and the
  header rules are the language specification's, and the package manager
  implements the manifest half.
