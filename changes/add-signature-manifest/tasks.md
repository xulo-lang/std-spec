# Tasks

- [ ] Add the full `signature-manifest.toml` for all thirteen modules'
      constants and functions (acceptance precondition). The `std::math`,
      `std::json`, and `std::hint` pilot only validates the schema.
- [ ] Add `tools/check-signature-manifest.py` and run it against
      `signature-index.md`; key by `(module, name)`, normalize signatures, and
      check `optional_tail` against `= null`.
- [ ] Add `### 1.4 Signature manifest` and the `signature-manifest.toml` row in
      `README.md` § 4 Document Map.
- [ ] Add the manifest-validation note to `signature-index.md`.
- [ ] Confirm no module chapter, member, signature, or diagnostic changes.
- [ ] Confirm the checker phases are tracked separately in the implementation
      repository (F3 Phases 2–4).
- [ ] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
