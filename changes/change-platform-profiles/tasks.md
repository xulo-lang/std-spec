# Tasks

- [ ] Fold `### 1.1 Platform profiles and capabilities` and the §5.5 note into
      `modules/README.md`.
- [ ] Fold the availability qualifiers into `modules/os.md` and
      `modules/time.md`.
- [ ] Confirm every `std::os` member appears in the capability table: `os`
      covers environment, cwd, pid, platform, arch, cpu_count, host_name,
      user_name, and exec_path; `fs` + `os` cover tmp_dir, home_dir, and
      chdir.
- [ ] Confirm `std::os` requires the union `{os, fs}`; a target missing `fs`
      provides no `std::os`, even for the `os`-only members.
- [ ] Cross-check `modules/http.md`: `clock` is optional for the server `Date`
      header; a host without a clock omits it.
- [ ] Confirm `signature-index.md` needs no change: no member or signature is
      added.
- [ ] Confirm the language spec's diagnostic table is unchanged: an
      unavailable module or member is a build-time toolchain error, not a
      language diagnostic.
- [ ] Confirm the `os` and `entropy` capability definitions are published by
      the layering decision before this change is accepted.
- [ ] Note that the proposal-stage rename to `Proposed` is a separate commit
      already on `main` and not part of this change.
- [ ] When the change lands, move this directory to `changes/archive/` with
      status `accepted`; drop the active index row and add the archived row in
      `changes/README.md`.
