# Tasks

- [x] Fold the preamble, `Random`, and `Failure model` changes into
      `modules/math.md`.
- [x] Confirm `signature-index.md` needs no change: both signatures are
      unchanged.
- [x] Confirm `modules/README.md` needs no change: `std::math` and its members
      are unchanged.
- [x] Confirm the `std::math` roadmap candidate `Random` (`README.md` §1.2) is
      not this change and stays a candidate.
- [x] Confirm the language spec's `builtins/sandbox.md` still forbids
      randomness in macros; this change does not touch it.
- [x] Confirm the language spec's diagnostic table is unchanged: an
      unavailable member is a toolchain availability error, not a language
      diagnostic.
- [x] Confirm the `entropy` capability definition is published by the
      standard-library layering decision before this change is accepted.
- [x] Confirm the layering decision's §4.7/§9 assign the unavailable-member
      error to the toolchain and track its name/code in F8.
- [x] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
