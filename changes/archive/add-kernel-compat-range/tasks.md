# Tasks: Add Kernel Compatibility Range

- [x] Fold the § 1.4 paragraph and the § 2 compatibility replacement from
      `specs/README.md` into `README.md`.
- [x] Confirm readers accept manifest format 2: `xulo-std-face` and
      `xulo-semantic` are line-based and ignore top-level keys before the
      first module; `xulo-semantic/tests/std_face.rs` and
      `xulo-semantic/tests/std_manifest.rs` remain the confirmation suites.
- [x] Add `kernel = ">=0.1.0, <0.2.0"` to `signature-manifest.toml` and bump
      its first line to `version = 2`.
- [x] Update `tools/check-signature-manifest.py`: parse `kernel`, require
      format 2, validate the range grammar (tuple comparison, lower < upper),
      cross-check the § 2 table’s `kernel` column by header name, and preserve
      the existing `kernel` line in `--emit` (falling back to the script
      constant).
- [x] Leave `signature-index.md` unchanged (members only).
- [x] Move this directory to `changes/archive/` and drop its index row.

## Implementation follow-up (outside this repository)

- [ ] `xulo-std-face` exposes the manifest’s `kernel` range.
- [ ] `xupm` reports a toolchain error when the compiler/kernel version is
      outside the range; it does not introduce a language diagnostic.
- [ ] Update the `std-spec` submodule pin in `xulo` after this change is
      pushed.
- [x] The compiler release keeps fixing one default std line
      (`STD_LINE`/`STD_VERSION`).
