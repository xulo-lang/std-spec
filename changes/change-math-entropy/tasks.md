# Tasks

- [ ] Fold the preamble, `Random`, and `Failure model` changes into
      `modules/math.md`.
- [ ] Confirm `signature-index.md` needs no change: both signatures are
      unchanged.
- [ ] Confirm `modules/README.md` needs no change: `std::math` and its members
      are unchanged.
- [ ] Confirm the `std::math` roadmap candidate `Random` (`README.md` §1.2) is
      not this change and stays a candidate.
- [ ] Confirm the language spec's `builtins/sandbox.md` still forbids
      randomness in macros; this change does not touch it.
- [ ] Confirm the language spec's diagnostic table is unchanged: an
      unavailable member is a toolchain availability error, not a language
      diagnostic.
- [ ] Confirm the `entropy` capability definition is published by the
      standard-library layering decision before this change is accepted.
- [ ] Confirm the layering decision's §4.7/§9 assign the unavailable-member
      error to the toolchain and track its name/code in F8.
- [ ] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
