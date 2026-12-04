# `std::os` — Delta: Capability Availability

> **Delta** — qualifies the total-member claim and the `Total` row of
> `modules/os.md` with the module's capability availability; no member changes.

## Opening paragraph

Replace the opening paragraph of `modules/os.md`, before `## Environment`,
with:

Its fallible members report
failure in the `Result` slot; `pid`, `platform`, `arch`, `tmp_dir`, and
`cpu_count` are total and never fail. The module is host-dependent — which

with:

Its fallible members report
failure in the `Result` slot; on a target that provides the module's
capabilities, `pid`, `platform`, `arch`, `tmp_dir`, and `cpu_count` are total
and never fail. The module is host-dependent — which

## Process and host identity

Replace:

- `pid`, `platform`, `arch`, and `cpu_count` are total: every process has an
  id, a running program is always on one OS family and one CPU architecture,
  and a host always presents at least one execution context. They never
  return `Result` and never `null`, and `cpu_count` is never `0`.

with:

- On a target that provides the module's capabilities, `pid`, `platform`,
  `arch`, and `cpu_count` are total: every process has an id, a running
  program is always on one OS family and one CPU architecture, and a host
  always presents at least one execution context. They never return `Result`
  and never `null`, and `cpu_count` is never `0`.

## Failure model

In the table, replace the `Total` row's first cell with:

`Total (where available)`

After the table, add:

Availability is a build-time property. `std::os` requires the union `{os, fs}`:
a target without either capability does not provide the module, even for the
members that use only one of the two. The total members are total on a target
that provides it.

## Paragraph after the Failure model table

Replace the paragraph after the Failure model table, under `## Failure model`:

No `std::os` member stops the program on the program's own inputs: the nine
fallible members answer every bad name, unreadable value, and unenterable
path with `Err`, and the five total ones answer every call.

with:

No `std::os` member stops the program on the program's own inputs: the nine
fallible members answer every bad name, unreadable value, and unenterable
path with `Err`, and on a target that provides the module's capabilities, the
five total ones answer every call.

with:

path with `Err`, and the five total ones answer every call on a target that
provides the module's capabilities.
