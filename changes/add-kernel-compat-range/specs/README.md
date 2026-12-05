# Xulo Standard Library Specification — Delta: Kernel Compatibility Range

> **Delta** — adds a paragraph to § 1.4 and replaces the **Compatibility.**
> paragraph and table in § 2 of `README.md`; no other passage changes.

## 1.4 Signature manifest

Add after the existing “The manifest is a tooling artifact …” paragraph:

The manifest also declares the kernel compatibility range: a top-level
`kernel` string lists the kernel versions this std version supports (the
grammar and semantics are in § 2). The field is part of the manifest’s
compatibility metadata, not a member; it does not appear in
`signature-index.md`.

## 2. Status and Versioning

Replace the **Compatibility.** paragraph and the table with:

**Compatibility.** The two specifications version independently; each version
of this document is written against a stated language specification version
and a stated **kernel** version range:

- the **kernel** is the compiler release that provides the language, runtime,
  and compile-time services; its version is not the language specification
  version;
- every std version declares the kernel range it supports in the manifest’s
  `kernel` field, as `>=MAJOR.MINOR.PATCH, <MAJOR.MINOR.PATCH` (inclusive lower
  bound, exclusive upper bound);
- a program resolves one std compatibility line; within that line the highest
  patch that satisfies the kernel range wins, and versions outside the line
  are never mixed;
- a kernel outside the declared range is a toolchain error reported by the
  package manager. It is not a language diagnostic and carries no language
  error code.

| std spec | language spec | kernel | reference implementation |
|----------|---------------|--------|--------------------------|
| 0.1.x | 0.2.x (active, [xulo-lang/spec](https://github.com/xulo-lang/spec)) | `>=0.1.0, <0.2.0` | xulo-lang/xulo @ `08f6556` |
