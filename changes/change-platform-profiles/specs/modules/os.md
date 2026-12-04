# `std::os` — Delta: Capability Availability

> **Delta** — qualifies the total-member claim and the `Total` row of
> `modules/os.md` with the module's capability availability; no member changes.

## Preamble

Replace:

Its fallible members report
failure in the `Result` slot; `pid`, `platform`, `arch`, `tmp_dir`, and
`cpu_count` are total and never fail. The module is host-dependent — which

with:

Its fallible members report
failure in the `Result` slot; on a target that provides the module's
capabilities, `pid`, `platform`, `arch`, `tmp_dir`, and `cpu_count` are total
and never fail. The module is host-dependent — which

## Failure model

In the table, replace the `Total` row's first cell with:

`Total (where available)`

After the table, add:

Availability is a build-time property. A target without the `os` and `fs`
capabilities does not provide the module; the total members are total on a
target that provides it.

## Total members

Replace:

path with `Err`, and the five total ones answer every call.

with:

path with `Err`, and the five total ones answer every call on a target that
provides the module's capabilities.
