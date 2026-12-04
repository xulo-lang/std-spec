# Tasks

- [ ] Add `signature-manifest.toml` for the pilot modules `std::math`,
      `std::json`, and `std::hint`.
- [ ] Add a validation script or test that compares the manifest with
      `signature-index.md` (member set, kind, parameters, return).
- [ ] Extend the manifest to all thirteen modules once the pilot schema is
      reviewed.
- [ ] Confirm no module chapter, member, signature, or diagnostic changes.
- [ ] Confirm the checker phases are tracked separately in the implementation
      repository (F3 Phases 2–4).
- [ ] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
