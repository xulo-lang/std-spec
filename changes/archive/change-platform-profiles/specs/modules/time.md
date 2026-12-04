# `std::time` — Delta: Capability Availability

> **Delta** — qualifies the total-member claim, the host-independent contract,
> and the `Total` row of `modules/time.md` with the module's `clock`
> availability; no member changes.

## Opening paragraph

Replace the opening paragraph of `modules/time.md`, before `## Wall clock`,
with:

The readings and the calendar are total; `parse` is fallible
and `format` and `from_parts` state argument domains (Failure model). The
contract is host-independent ([`README.md`](README.md) § 5.5): the readings
come from the host, but the units, the epoch, the monotonicity guarantee, and
the UTC calendar are fixed here — the same timestamp renders, parses, and
decomposes identically on every machine.

with:

On a target that provides `clock`, the readings and the calendar are total;
`parse` is fallible and `format` and `from_parts` state argument domains
(Failure model). The module is host and requires `clock`; availability is a
build-time property. Where the module is available, the contract is
host-independent ([`README.md`](README.md) § 5.5): the readings come from the
host, but the units, the epoch, the monotonicity guarantee, and the UTC calendar
are fixed here — the same timestamp renders, parses, and decomposes identically
on every machine.

## Failure model

In the table, replace the `Total` row's first cell with:

`Total (where available)`

## Paragraph after the Failure model table

Replace the paragraph after the Failure model table, under `## Failure model`:

The readings, `sleep`, `parts`, and `weekday` cannot fail:

with:

On a target that provides `clock`, the readings, `sleep`, `parts`, and
`weekday` cannot fail:
