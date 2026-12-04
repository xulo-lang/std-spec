# Tasks: Reserved `std` Root

An acceptance must make these edits together; the change is folded in whole or
not at all.

- [x] `modules/README.md` — replace the `std` shadowing bullet in “2.4
      Shadowing: which `math` wins” with the reserved-root paragraph, and
      change the “Against an unshadowed program” lead-in of “2.5 Spellings that
      are rejected” ([specs/modules/README.md](specs/modules/README.md)).
- [x] Confirm no other passage promises that a package or module can shadow
      `std`; the §2.4 `math`/`json`/`net` rule and §2.5 hints stay as written.
- [x] State the `use std;` precedence: the bare-root import stays `E0607`,
      while `E0114` covers a `use` that gives the name `std` to another module
      or member.
- [x] Reword the well-formedness summary’s “(unshadowed)” parenthetical to
      “(when the head is not shadowed)”.
- [x] Move this directory to `changes/archive/`, set the proposal status to
      `accepted`, and move the index row to “Archived”.
- [x] The language specification’s `add-reserved-std-root` is accepted
      (`E0114`, the manifest path-name rule; spec `364a117`).
- [ ] Out-of-repository implementation follow-ups, tracked separately: the
      package manager reports the manifest path-name error; the checker emits
      `E0114` for a root-level `mod std` and for a `use`/`pub use` binding
      named `std`.
