# Xulo Standard Library Specification — Delta: Kernel Compatibility Range

> **Delta** — adds a paragraph to § 1.4 and replaces the **Compatibility.**
> paragraph and table in § 2 of `README.md`; no other passage changes.

## 1.4 Signature manifest

Add after the existing “The manifest is a tooling artifact …” paragraph:

The manifest also mirrors the **kernel compatibility range** defined in § 2 as
a top-level `kernel` string, so tools can read the same fact without parsing
this chapter. The chapter remains normative; the manifest validator checks
that § 2 and the manifest agree. The field is compatibility metadata, not a
member, and does not appear in `signature-index.md`.

## 2. Status and Versioning

Replace the **Compatibility.** paragraph and the table with:

**Compatibility.** The two specifications version independently; each version
of this document is written against a stated language specification version
and a stated **kernel** version range:

- the **kernel** is the compiler release that provides the language, runtime,
  and compile-time services; its version is not the language specification
  version;
- every std version declares the kernel range it supports. § 2’s table below
  states it normatively, and the manifest’s `kernel` field mirrors it as
  `>=MAJOR.MINOR.PATCH, <MAJOR.MINOR.PATCH` (inclusive lower bound, exclusive
  upper bound, compared as a `(MAJOR, MINOR, PATCH)` tuple);
- a program resolves one std compatibility line; candidates are filtered by
  that line first, each candidate version’s own range is then checked against
  the kernel, and the highest patch that accepts the kernel wins. Versions
  outside the line are never mixed;
- a kernel accepted by no candidate is a toolchain error reported by the
  package manager. It is not a language diagnostic and carries no language
  error code.

| std spec | language spec | kernel | reference implementation |
|----------|---------------|--------|--------------------------|
| 0.1.x | 0.2.x (active, [xulo-lang/spec](https://github.com/xulo-lang/spec)) | `>=0.1.0, <0.2.0` | xulo-lang/xulo @ `08f6556` |
