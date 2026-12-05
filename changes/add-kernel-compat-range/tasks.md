# Tasks: Add Kernel Compatibility Range

An acceptance folds the `specs/README.md` deltas into `README.md` and applies
the following, in order. The manifest bump and the table cross-check are
**blocked** until the readers accept format 2 and the § 2 table is folded.

1. Fold the § 1.4 paragraph and the § 2 compatibility replacement from
   [`specs/README.md`](specs/README.md) into `README.md`, so the `kernel`
   column exists.
2. **Blocking:** confirm every reader accepts manifest format 2 **before** the
   bump:
   - `xulo-std-face` (the shared manifest reader) and its tests;
   - `xulo-semantic`’s embedded reader (`src/lib.rs`) and the
     `tests/std_face.rs` / `tests/std_manifest.rs` suites. The reader is
     line-based and ignores top-level keys before the first `[[module]]`, so no
     code change is expected — run the suites to confirm; change code only if
     the confirmation fails;
   - `tools/check-signature-manifest.py` (below);
   - any other consumer that validates the format version.
3. In the same commit as the fold, add `kernel = ">=0.1.0, <0.2.0"` to
   `signature-manifest.toml`, bump its first line to `version = 2`, and enable
   the validator’s table cross-check. Splitting these would fail validation
   on `main` between the edits.
4. Update `tools/check-signature-manifest.py`:
   - `parse_manifest` accepts `kernel` before the first `[[module]]` and
     stores it (today any top-level key other than `version` is an error);
   - require manifest `version = 2`;
   - validate the range grammar (`>=A.B.C, <D.E.F`), comparing the bounds as
     a `(MAJOR, MINOR, PATCH)` tuple and requiring lower < upper;
   - cross-check the `kernel` cell of the § 2 table against the manifest,
     locating the cell **by the header’s `kernel` column name** (the row also
     contains the language-spec link and the implementation commit in code
     spans);
   - `--emit` preserves the existing `kernel` line when present and uses a
     script constant otherwise.
5. Leave `signature-index.md` unchanged (members only).
6. Move this directory to `changes/archive/` and drop its index row.

## Implementation follow-up (outside this repository)

- [ ] `xulo-std-face` exposes the manifest’s `kernel` range.
- [ ] `xupm` reports a toolchain error when the compiler/kernel version is
      outside the range; it does not introduce a language diagnostic.
- [ ] Update the `std-spec` submodule pin in `xulo` after acceptance.
- [ ] The compiler release keeps fixing one default std line (already done:
      `STD_LINE`/`STD_VERSION`).
