# The `std` Root — Delta: Reserved `std`

> **Delta** — replaces “2.4 Shadowing: which `math` wins” and the lead-in of
> “2.5 Spellings that are rejected” in `modules/README.md`.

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

## Well-formedness summary

In the table, replace the row:

| bare module head; capital namespace head (unshadowed) | `E0607` | `fs::read("a")` · `Math::PI` |

with:

| bare module head; capital namespace head (when the head is not shadowed) | `E0607` | `fs::read("a")` · `Math::PI` |
