# Xulo Standard Library Specification — Delta: Signature Manifest

> **Delta** — adds `### 1.4 Signature manifest` after § 1.3 and a
> `signature-manifest.toml` row in § 4 of `README.md`; no other passage
> changes.

## 1.4 Signature manifest

Add after § 1.3 and before `## 2. Status and Versioning`:

### 1.4 Signature manifest

`signature-manifest.toml` is the machine-readable form of the member surface:
every module and every constant and function signature this specification
defines. It is the source a checker consumes; `signature-index.md` is validated
against it. A signature change edits the manifest and updates the index.

Type members' own member lists (`RegExp`, `Server`, `Command`, …) remain
defined by their chapters; their type names may appear in function signatures.
A later change adds their member rows.

The manifest is a tooling artifact, not a chapter: it carries no new normative
text, and where it and a module chapter disagree, the chapter governs.

## 4. Document Map

Add this row after the `signature-index.md` row:

| [`signature-manifest.toml`](signature-manifest.toml) | Machine-readable member surface; validated against `signature-index.md` |
