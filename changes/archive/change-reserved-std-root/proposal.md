# Change Reserved `std` Root

**Status:** accepted · **Date:** 2026-12-04 · **Affects:**
`modules/README.md`, `changes/README.md`

## Summary

The standard library's root `std` is the one head every program can name, but
§2.4 currently says a program that declares a package named `std` shadows the
built-in root entirely. A shadowed `std` makes the meaning of `std::…` depend
on the dependency set, and it contradicts the layering decision that `std` is a
reserved package root.

This change removes the shadowing of `std`:

- a manifest MUST NOT map a dependency to the path name `std`; the package
  manager reports that as a manifest error;
- a root-level `mod std` and any `use`/`pub use` binding whose local name is
  `std` are rejected by the language (`E0114`, accepted in the language
  specification as `add-reserved-std-root`, spec `364a117`);
- shadowing every other name — `math`, `json`, `net`, … — is unchanged.

`std` therefore always resolves to the built-in tree when the standard library
is available. The change is confined to §2.4, the §2.5 lead-in that refers to
an "unshadowed program", and the parenthetical in the well-formedness summary;
the module list, members, signatures, and capability model are untouched.

## Motivation

§2.4 gives two consequences of the resolution order. The first is intrinsic to
the module system: a package or root module named `math` shadows the bare
spelling, while `std::math::…` stays unambiguous. The second is different:
a program that declares a package named `std` shadows the built-in root
entirely and does not reach the standard library through `std::`.

That second rule makes the standard library optional by accident. Adding a
dependency named `std` silently rewrites every `std::` path in the package, and
moving the same code to a project without that dependency reverses the change.
A reader cannot tell which tree a path denotes without reading the manifest and
every header, which is exactly the ambiguity the qualified spelling exists to
avoid.

The language specification is gaining the corresponding reservation at the
manifest and the header (`add-reserved-std-root`, proposed there). This change
is the standard-library half: it states that `std` has no shadow, so the
resolver's last step is always the built-in tree.

## Scope

In scope:

- §2.4's `std` shadowing bullet;
- the §2.5 phrase "Against an unshadowed program", which presumes shadowing.

Out of scope:

- the contents, member list, signatures, and versioning of the standard
  library — unchanged here;
- the capability model and host/port availability — unchanged here;
- the language diagnostic for a root-level `mod std` and a `use` binding named
  `std`, and the manifest
  error — specified in the language specification and implemented by the
  toolchain;
- shadowing of `math`, `json`, `net`, and every other module name — unchanged.

## Deltas

The post-acceptance text is under [`specs/`](specs/).
