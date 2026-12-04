# Tasks: Type Members in the Signature Manifest

- [x] Extend `tools/check-signature-manifest.py` to parse the type rows of
      `signature-index.md`, emit `[[module.type]]` blocks, and validate them.
- [x] Regenerate `signature-manifest.toml` with `--emit`; confirm 136 module
      members and 8 types.
- [x] Replace the “type members remain defined by their chapters” paragraph in
      `README.md` §1.4 ([specs/README.md](specs/README.md)).
- [x] Move this directory to `changes/archive/`, set the proposal status to
      `accepted`, and move the index row to “Archived”.
- [x] Out-of-repository follow-up: `xulo-semantic` generates its std type faces
      and inherent member tables from the new sections (xulo `5ce0ed7`).
