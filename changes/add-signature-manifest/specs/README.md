# Xulo Standard Library Specification — Delta: Signature Manifest

> **Delta** — adds `### 1.4 Signature manifest` after § 1.3 in `README.md`;
> no other passage changes.

## 1.4 Signature manifest

Add after § 1.3 and before `## 2. Status and Versioning`:

### 1.4 Signature manifest

`signature-manifest.toml` is the machine-readable form of the member surface:
every module, member, signature, and type member this specification defines.
It is the source a checker consumes; `signature-index.md` is generated from it
or validated against it. A signature change edits the manifest and updates the
index.

The manifest is a tooling artifact, not a chapter: it carries no new normative
text, and where it and a module chapter disagree, the chapter governs.
