# Tasks: Add Kernel Compatibility Range

An acceptance folds the `specs/README.md` deltas into `README.md` and applies
the following, in order.

- [ ] Fold the § 1.4 paragraph and the § 2 compatibility replacement from
      [`specs/README.md`](specs/README.md) into `README.md`.
- [ ] Add `kernel = ">=0.1.0, <0.2.0"` to `signature-manifest.toml` and bump
      its first line to `version = 2`.
- [ ] Update `tools/check-signature-manifest.py`:
      - require manifest `version = 2`;
      - parse and validate the `kernel` range grammar (exactly `>=A.B.C, <D.E.F`,
        lower below upper);
      - write both lines from `--emit`.
- [ ] Leave `signature-index.md` unchanged (members only).
- [ ] Move this directory to `changes/archive/` and drop its index row.

## Implementation follow-up (outside this repository)

- [ ] `xulo-std-face` exposes the manifest’s `kernel` range.
- [ ] `xupm` reports a toolchain error when the compiler/kernel version is
      outside the range; it does not introduce a language diagnostic.
- [ ] The compiler release keeps fixing one default std line (already done:
      `STD_LINE`/`STD_VERSION`).
