# Xulo Standard Library Specification — Delta: §1.4 Signature Manifest

> **Delta** — replaces “1.4 Signature manifest” in `README.md`.

### 1.4 Signature manifest

`signature-manifest.toml` is the machine-readable form of the member surface:
every module, every constant and function signature, and every built-in type's
fields, methods, and statics. It is the source a checker consumes;
`signature-index.md` is validated against it. A signature change edits the
manifest and updates the index.

The manifest is a tooling artifact, not a chapter: it carries no new normative
text, and where it and a module chapter disagree, the chapter governs.
