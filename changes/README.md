# Change Proposals

This directory tracks proposed changes to the Xulo Standard Library
Specification in the OpenSpec style. A proposal describes the specification as
it *would* read after the change; it does not amend the chapters themselves.
Until a change is accepted and folded in, the main chapters remain normative:
a construct that appears only in a proposal is not part of the standard
library, and where a proposal and a chapter disagree, the chapter governs.

A change to this repository never adds syntax: grammar and diagnostics belong
to the [language specification](https://github.com/xulo-lang/spec), which is
changed first; the change here then cites it. A proposal whose adoption
depends on a language change MUST name that change in its `proposal.md`.

## Workflow

Every change passes through the same stages:

- **Proposed.** The change directory exists with the three required artifacts —
  `proposal.md`, `design.md`, and at least one file under `specs/` — and the
  [index](#index) records it with status `proposed`. A proposal MAY be edited
  freely.
- **Review.** The proposal is being evaluated: the alternatives in `design.md`
  are weighed against the chosen design, the deltas in `specs/` are checked
  against the chapters they claim to replace, and the scope is confirmed. The
  index records the status `review`.
- **Accepted.** The deltas are folded into the chapters they name, so that the
  replacement text becomes chapter text; the index entry is dropped and the
  directory is moved to `archive/` with status `accepted`.
- **Rejected.** The directory is moved to `archive/` with status `rejected`,
  recorded by a one-line reason in its `proposal.md`, and is never folded in.

Two rules hold at every stage:

1. **Unaccepted changes MUST NOT contradict the main chapters.** The current
   chapters are normative until acceptance; a proposal states its deltas as
   future text, never as present fact.
2. **A change is folded in whole or not at all.** Partial folding would leave
   the chapters inconsistent with one another, so a change that cannot be
   applied completely stays proposed.

## Directory layout

Each change lives in one directory named after its change ID:

```text
changes/
├── README.md                 workflow, artifact rules, change IDs, index
└── <change-id>/
    ├── proposal.md           required: what the change does and why
    ├── design.md             required: alternatives, choice, rationale
    ├── specs/                required: normative deltas
    │   └── <chapter>.md      one file per affected chapter
    └── tasks.md              optional: the edits an acceptance requires
```

- Change IDs are **kebab-case** (`add-std-glob-with-exclusion`), name the
  change rather than its motivation, and are never reused.
- `proposal.md`, `design.md`, and `specs/` are required, and `specs/` MUST
  hold at least one file. `tasks.md` is optional.
- A file under `specs/` is named after the chapter it modifies — `json.md`
  for [`../modules/json.md`](../modules/json.md) — so that a reader can match
  every delta to its chapter at a glance. A change to the shared conventions
  in [`../modules/README.md`](../modules/README.md) uses `README.md`.

## Artifact rules

| Artifact | Contents |
|----------|----------|
| `proposal.md` | **What** the change adds, removes, or alters; **why** it is wanted, argued from examples; the **scope** — what is in and what is out; any dependency on the language specification. Carries the status metadata and no normative text. |
| `design.md` | The alternatives considered with their costs, the design actually chosen, and the rationale for choosing it, including the signature, semantics, and failure-model consequences. |
| `specs/` | The exact normative deltas: post-acceptance replacement text, one file per affected chapter. |
| `tasks.md` | Optional checklist of the cross-references and neighbouring passages — `signature-index.md`, `modules/README.md`, other module chapters — an acceptance must update. |

Each file under `specs/` follows one convention. Its first heading is the
target chapter's own heading followed by a delta marker, and the line after it
is a blockquote naming the file the delta replaces:

```markdown
# `std::json` — Delta: Preserve Key Order

> **Delta** — replaces the “Object” paragraph in `modules/json.md`.
```

The `> **Delta** — …` blockquote is required and MUST name the target file.
The body then gives the post-acceptance text in full, so that folding the
change in is a matter of copying the body into the chapter it names.

## Change ID conventions

A change ID begins with a verb phrase that states the direction of the edit:

| Prefix | Use |
|--------|-----|
| `add-` | a member, module, rule, or chapter that does not exist yet |
| `remove-` | a member, module, rule, or chapter that is deleted |
| `change-` | a member, module, rule, or chapter that is altered in place |

The remainder of the ID is kebab-case and names the library element touched,
never a version number or an implementation detail.

## Index

| Change | Status | Summary |
|--------|--------|---------|

## Archived

Accepted and rejected changes leave the index above and are kept in
`archive/` with their final status.

| Change | Status | Summary |
|--------|--------|---------|
| [archive/add-kernel-compat-range/](archive/add-kernel-compat-range/proposal.md) | accepted | Declares the kernel compatibility range in `README.md` § 2 (corrected to language spec 0.2.x), mirrors it as `kernel = ">=0.1.0, <0.2.0"` in the manifest (format 2), and extends the validator to parse, cross-check, and preserve it; no member, signature, or language change. |
| [archive/add-type-members-to-signature-manifest/](archive/add-type-members-to-signature-manifest/proposal.md) | accepted | Adds `[[module.type]]`, `[[module.type.field]]`, and `[[module.type.member]]` for the eight built-in types, plus validator/`--emit` support; 136 module members and 8 types; no signature or chapter change. |
| [archive/change-reserved-std-root/](archive/change-reserved-std-root/proposal.md) | accepted | `std` cannot be shadowed: a manifest path name `std`, a root-level `mod std`, and a `use` binding named `std` are rejected, so the resolver always falls through to the built-in tree; the `math`/`json`/`net` shadowing rule is unchanged; §2.4 and the §2.5 lead-in of `modules/README.md` are updated. |
| [archive/add-signature-manifest/](archive/add-signature-manifest/proposal.md) | accepted | Adds `signature-manifest.toml` as the machine-readable member surface and a validation script; covers all thirteen modules' constants and functions with module-level capabilities for host modules and a member-level `entropy` gate (type members deferred); adds §1.4, the document-map row, and the index note; no member, signature, or checker change. |
| [archive/change-platform-profiles/](archive/change-platform-profiles/proposal.md) | accepted | The module inventory gains a pure/host classification and a capability table (`clock`, `entropy`, `fs`, `io`, `net`, `os`, `process`) assigning every `std::os` member; host modules are gated as wholes, `std::http` uses `clock` optionally, and §5.5 distinguishes portability from availability; `os.md`/`time.md` total claims are qualified by capability availability. |
| [archive/change-math-entropy/](archive/change-math-entropy/proposal.md) | accepted | `std::math::random` and `random_int` take their seed from the platform `entropy` capability; a host uses system entropy, a port may supply a fixed seed or hardware source, and a target with neither does not provide the members (a toolchain availability error); the module preamble and the `Failure model` `Total` row are adjusted; signatures and the `lo > hi` failure are unchanged. |
| [archive/change-fmt-display-dispatch/](archive/change-fmt-display-dispatch/proposal.md) | accepted | `%v`/`%s` become a `Display`/`Debug` consumer under the directive's `Format`; precision and `#` hand off to user implementations; fixed-bit values join the integer/float verbs |
