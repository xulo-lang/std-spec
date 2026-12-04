# Tasks

- [ ] Fold `### 1.1 Platform profiles and capabilities` into `modules/README.md`
      after the inventory table.
- [ ] Cross-check `modules/math.md` for the `entropy`-gated random members; the
      classification cites its availability rule.
- [ ] Cross-check `modules/time.md` for the ISO 8601 calendar members; the
      section says the module is host and does not promise partial
      availability.
- [ ] Cross-check `modules/os.md` for the `process`/`fs` split: environment,
      working directory, identity, and executable under `process`; host
      directories under `fs`.
- [ ] Confirm `signature-index.md` needs no change: no member or signature is
      added.
- [ ] Confirm the language spec's diagnostic table is unchanged: an
      unavailable module or member is a build-time toolchain error, not a
      language diagnostic.
- [ ] Confirm the `entropy`/profile definition is published by the layering
      decision before this change is accepted.
- [ ] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
