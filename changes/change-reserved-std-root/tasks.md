# Tasks: Reserved `std` Root

An acceptance must make these edits together; the change is folded in whole or
not at all.

- [ ] `modules/README.md` — replace the `std` shadowing bullet in “2.4
      Shadowing: which `math` wins” with the reserved-root paragraph, and
      change the “Against an unshadowed program” lead-in of “2.5 Spellings that
      are rejected” ([specs/modules/README.md](specs/modules/README.md)).
- [ ] Confirm no other passage promises that a package or module can shadow
      `std`; the §2.4 `math`/`json`/`net` rule and §2.5 hints stay as written.
- [ ] Move this directory to `changes/archive/`, set the proposal status to
      `accepted`, and move the index row to “Archived”.
- [ ] Out-of-repository follow-ups, tracked separately: the language
      specification's `add-reserved-std-root` registers `E0114` and the
      manifest path-name rule; the package manager reports the manifest error;
      the checker rejects a root-level `mod std` and any `use` binding named
      `std`.
