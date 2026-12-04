# Tasks

- [ ] Add the full `signature-manifest.toml` for all thirteen modules'
      constants and functions (acceptance precondition). The `std::math`,
      `std::json`, and `std::hint` pilot only validates the schema.
- [ ] Record host module capabilities (`module.capabilities` /
      `module.optional_capabilities`) and the pure-module member gate
      (`std::math::random`/`random_int` → `capability = "entropy"`).
- [ ] Add `tools/check-signature-manifest.py` and run it against
      `signature-index.md`; key by `(module, name)`, normalize signatures,
      compare module/member capabilities with `modules/README.md` § 1.1, and
      check that each trailing `optional_tail` parameter has an `=` default
      (`null`, `0`, or `[]`).
- [ ] Fold `specs/README.md` into `README.md`: add
      `### 1.4 Signature manifest` and the `signature-manifest.toml` row in
      § 4 Document Map.
- [ ] Fold `specs/signature-index.md` into `signature-index.md`: add the
      manifest-validation note.
- [ ] Confirm no module chapter, member, signature, or diagnostic changes.
- [ ] Confirm the checker phases are tracked separately in the implementation
      repository (F3 Phases 2–4).
- [ ] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
