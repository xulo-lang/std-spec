#!/usr/bin/env python3
"""Validate (or emit) the standard-library signature manifest.

Usage:
    python tools/check-signature-manifest.py            # validate
    python tools/check-signature-manifest.py --emit     # write signature-manifest.toml

The manifest is `signature-manifest.toml` at the repository root. The index is
`signature-index.md`. The validator compares `(module, member)` entries and the
module profiles/capabilities.

Python 3.10 has no `tomllib`; this script parses the small TOML subset the
manifest uses, so it has no third-party dependency.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "signature-index.md"
MANIFEST = ROOT / "signature-manifest.toml"
README = ROOT / "README.md"

# The compatibility metadata `--emit` writes when no existing manifest can be
# read. The chapter's § 2 table is the normative copy; the validator checks
# that the manifest matches it.
DEFAULT_KERNEL_RANGE = ">=0.1.0, <0.2.0"
KERNEL_RANGE_RE = re.compile(r"^>=(\d+)\.(\d+)\.(\d+), <(\d+)\.(\d+)\.(\d+)$")

# Keep in sync with modules/README.md § 1.1. A later change can parse the
# chapter instead of duplicating the table.
MODULE_META = {
    "math": ("pure", [], []),
    "time": ("host", ["clock"], []),
    "io": ("host", ["io"], []),
    "fs": ("host", ["fs"], []),
    "path": ("pure", [], []),
    "os": ("host", ["os", "fs"], []),
    "net": ("host", ["net"], []),
    "http": ("host", ["net"], ["clock"]),
    "process": ("host", ["process"], []),
    "json": ("pure", [], []),
    "regex": ("pure", [], []),
    "fmt": ("pure", [], []),
    "hint": ("pure", [], []),
}
MODULE_ORDER = list(MODULE_META)

# The only member-level gates. `std::math` is pure; its two random members
# need `entropy`.
MEMBER_CAPABILITY = {
    ("math", "random"): "entropy",
    ("math", "random_int"): "entropy",
}

# `std::io` exports these, but the glob face excludes them because their names
# belong to the prelude intrinsics.
MEMBER_FACE = {
    ("io", "print"): False,
    ("io", "println"): False,
}


def code_span(cell: str) -> str | None:
    m = re.search(r"`([^`]*)`", cell)
    return m.group(1) if m else None


def module_of(cell: str) -> str | None:
    m = re.search(r"`std::([a-z]+)`", cell)
    return m.group(1) if m else None


def split_top(text: str) -> list[str]:
    """Split on top-level commas, respecting <>, {}, [], ()."""
    parts: list[str] = []
    cur: list[str] = []
    depth = 0
    for ch in text:
        if ch in "<{([":
            depth += 1
        elif ch in ">})]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        parts.append("".join(cur).strip())
    return parts


def split_param(param: str) -> tuple[str, str, str | None] | None:
    """Split `name: type = default` into (name, type, default)."""
    depth = 0
    colon = None
    for i, ch in enumerate(param):
        if ch in "<{([":
            depth += 1
        elif ch in ">})]":
            depth -= 1
        elif ch == ":" and depth == 0:
            colon = i
            break
    if colon is None:
        return None
    name = param[:colon].strip()
    rest = param[colon + 1 :].strip()
    default = None
    depth = 0
    for i, ch in enumerate(rest):
        if ch in "<{([":
            depth += 1
        elif ch in ">})]":
            depth -= 1
        elif ch == "=" and depth == 0:
            default = rest[i + 1 :].strip()
            rest = rest[:i].strip()
            break
    return name, rest, default


def parse_function(sig: str) -> tuple[list[str], str, int, list[str]] | None:
    if not sig.startswith("fn("):
        return None
    depth = 0
    start = sig.index("(")
    close = None
    for i in range(start, len(sig)):
        if sig[i] == "(":
            depth += 1
        elif sig[i] == ")":
            depth -= 1
            if depth == 0:
                close = i
                break
    if close is None:
        return None
    rest = sig[close + 1 :].strip()
    if not rest.startswith(":"):
        return None
    ret = rest[1:].strip()
    params: list[str] = []
    defaults: list[bool] = []
    for part in split_top(sig[start + 1 : close]):
        if not part:
            continue
        split = split_param(part)
        if split is None:
            return None
        _name, typ, default = split
        params.append(typ)
        defaults.append(default is not None)
    # Defaults must be a suffix.
    if any(defaults[i] and not defaults[i + 1] for i in range(len(defaults) - 1)):
        return None
    optional_tail = sum(1 for d in defaults if d)
    generics = sorted({g for t in params + [ret] for g in re.findall(r"\b[A-Z]\b", t)})
    return params, ret, optional_tail, generics


def collect_index() -> dict[tuple[str, str], dict]:
    entries: dict[tuple[str, str], dict] = {}
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = line.strip().strip("|").split("|")
        if len(cells) < 3:
            continue
        member = code_span(cells[0])
        module = module_of(cells[-1])
        if member is None or module is None:
            continue
        # Methods of a built-in type (`string.replace`) and type rows are not
        # module members for this manifest.
        if "." in member:
            continue
        raw_sig = cells[1]
        if raw_sig.strip().startswith("type"):
            continue
        sig = code_span(raw_sig)
        if sig is None:
            continue
        if "(constant)" in raw_sig:
            entries[(module, member)] = {
                "kind": "const",
                "type": sig,
                "face": "(not in the face)" not in cells[-1],
            }
            continue
        parsed = parse_function(sig)
        if parsed is None:
            continue
        params, ret, optional_tail, generics = parsed
        entries[(module, member)] = {
            "kind": "fn",
            "params": params,
            "ret": ret,
            "optional_tail": optional_tail,
            "generics": generics,
            "face": "(not in the face)" not in cells[-1],
        }
    return entries


TYPE_ROW = re.compile(
    r"^\|\s*`([^`]+)`\s*\|(.*)\|\s*`std::([a-z]+)`[^|]*\|\s*$"
)


def parse_named_function(text: str) -> dict | None:
    """Parse `name(params): ret` (the part after `fn `)."""
    text = text.strip().replace("\\|", "|")
    open_paren = text.find("(")
    if open_paren <= 0:
        return None
    name = text[:open_paren].strip()
    depth = 0
    close = None
    for i in range(open_paren, len(text)):
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
            if depth == 0:
                close = i
                break
    if close is None:
        return None
    rest = text[close + 1 :].strip()
    if not rest.startswith(":"):
        return None
    ret = rest[1:].strip()
    params: list[str] = []
    optional_tail = 0
    for part in split_top(text[open_paren + 1 : close]):
        if not part:
            continue
        parsed = split_param(part)
        if parsed is None:
            return None
        _param_name, typ, default = parsed
        params.append(typ)
        # `flags: string?` is optional without `= null`: the chapter says an
        # omitted argument takes the empty string.
        if default is not None or typ.strip().endswith("?"):
            optional_tail += 1
    return {
        "name": name,
        "params": params,
        "ret": ret,
        "optional_tail": optional_tail,
    }


def collect_index_types() -> dict[tuple[str, str], dict]:
    types: dict[tuple[str, str], dict] = {}
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        match = TYPE_ROW.match(line)
        if not match:
            continue
        name, spec, module = match.group(1), match.group(2), match.group(3)
        if not spec.strip().startswith("type"):
            continue
        fields: list[dict] = []
        members: list[dict] = []
        for segment in spec.split(";"):
            segment = segment.strip()
            if not segment:
                continue
            low = segment.lower()
            tokens = [token.strip() for token in re.findall(r"`([^`]+)`", segment)]
            if low.startswith("fields"):
                for token in tokens:
                    if ":" not in token:
                        continue
                    field_name, field_ty = token.split(":", 1)
                    fields.append(
                        {"name": field_name.strip(), "type": field_ty.strip()}
                    )
            elif low.startswith("type"):
                for token in tokens:
                    if not (token.startswith("{") and token.endswith("}")):
                        continue
                    for item in split_top(token[1:-1]):
                        if ":" not in item:
                            continue
                        field_name, field_ty = item.split(":", 1)
                        fields.append(
                            {"name": field_name.strip(), "type": field_ty.strip()}
                        )
            if low.startswith("static"):
                kind = "static"
            elif low.startswith(("method", "setter", "type")):
                kind = "method"
            else:
                kind = None
            if kind is None:
                continue
            for token in tokens:
                token = token.strip()
                if not token.startswith("fn "):
                    continue
                parsed = parse_named_function(token[3:])
                if parsed is None:
                    continue
                parsed["kind"] = kind
                members.append(parsed)
        types[(module, name)] = {"fields": fields, "members": members}
    return types


def parse_value(value: str):
    if value in ("true", "false"):
        return value == "true"
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [parse_value(v.strip()) for v in split_top(inner)]
    if value.startswith('"') and value.endswith('"'):
        return json.loads(value)
    try:
        return int(value)
    except ValueError:
        return value


def parse_manifest(text: str) -> tuple[int | None, str | None, list[dict]]:
    version = None
    kernel = None
    modules: list[dict] = []
    module = None
    member = None
    type_entry = None
    # "module", "member", "type", "field", "type_member"
    scope = "module"

    def active() -> dict | None:
        if scope == "member":
            return member
        if scope == "type":
            return type_entry
        if scope == "field":
            return type_entry["fields"][-1] if type_entry else None
        if scope == "type_member":
            return type_entry["members"][-1] if type_entry else None
        return None

    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line == "[[module]]":
            module = {"members": [], "types": []}
            modules.append(module)
            member = None
            type_entry = None
            scope = "module"
            continue
        if line == "[[module.member]]":
            if module is None:
                raise ValueError("member before module")
            member = {}
            module["members"].append(member)
            scope = "member"
            continue
        if line == "[[module.type]]":
            if module is None:
                raise ValueError("type before module")
            type_entry = {"fields": [], "members": []}
            module["types"].append(type_entry)
            scope = "type"
            continue
        if line == "[[module.type.field]]":
            if type_entry is None:
                raise ValueError("type field before type")
            type_entry["fields"].append({})
            scope = "field"
            continue
        if line == "[[module.type.member]]":
            if type_entry is None:
                raise ValueError("type member before type")
            type_entry["members"].append({})
            scope = "type_member"
            continue
        if "=" not in line:
            raise ValueError(f"not a key/value line: {line!r}")
        key, value = line.split("=", 1)
        key = key.strip()
        parsed = parse_value(value.strip())
        target = active()
        if target is not None:
            target[key] = parsed
        elif module is not None and scope == "module":
            module[key] = parsed
        elif key == "version":
            version = parsed
        elif key == "kernel":
            kernel = parsed
        else:
            raise ValueError(f"top-level key before a module: {key!r}")
    return version, kernel, modules


def emit(entries: dict[tuple[str, str], dict], types: dict[tuple[str, str], dict]) -> str:
    kernel = DEFAULT_KERNEL_RANGE
    if MANIFEST.exists():
        try:
            _, existing, _ = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
            if existing:
                kernel = existing
        except ValueError:
            pass
    lines = ["version = 2", f"kernel = {json.dumps(kernel)}", ""]
    for module in MODULE_ORDER:
        profile, caps, optional_caps = MODULE_META[module]
        lines += ["[[module]]", f"name = {json.dumps(module)}", f"profile = {json.dumps(profile)}"]
        if caps:
            lines.append(f"capabilities = {json.dumps(caps)}")
        if optional_caps:
            lines.append(f"optional_capabilities = {json.dumps(optional_caps)}")
        lines.append("")
        module_entries = [
            (name, entry)
            for (m, name), entry in entries.items()
            if m == module
        ]
        module_entries.sort(key=lambda item: (item[1]["kind"] == "fn", item[0]))
        for name, entry in module_entries:
            lines += ["[[module.member]]", f"name = {json.dumps(name)}", f"kind = {json.dumps(entry['kind'])}"]
            if entry["kind"] == "const":
                lines.append(f"type = {json.dumps(entry['type'])}")
            else:
                lines.append(f"params = {json.dumps(entry['params'])}")
                lines.append(f"ret = {json.dumps(entry['ret'])}")
                if entry["optional_tail"]:
                    lines.append(f"optional_tail = {entry['optional_tail']}")
                if entry["generics"]:
                    lines.append(f"generics = {json.dumps(entry['generics'])}")
            capability = MEMBER_CAPABILITY.get((module, name))
            if capability:
                lines.append(f"capability = {json.dumps(capability)}")
            if MEMBER_FACE.get((module, name)) is False:
                lines.append("face = false")
            lines.append("")
        module_types = [
            (name, entry)
            for (m, name), entry in types.items()
            if m == module
        ]
        module_types.sort(key=lambda item: item[0])
        for name, entry in module_types:
            lines += ["[[module.type]]", f"name = {json.dumps(name)}"]
            for field in entry["fields"]:
                lines += [
                    "",
                    "[[module.type.field]]",
                    f"name = {json.dumps(field['name'])}",
                    f"type = {json.dumps(field['type'])}",
                ]
            members = sorted(
                entry["members"], key=lambda member: (member["kind"] == "static", member["name"])
            )
            for type_member in members:
                lines += [
                    "",
                    "[[module.type.member]]",
                    f"name = {json.dumps(type_member['name'])}",
                    f"kind = {json.dumps(type_member['kind'])}",
                    f"params = {json.dumps(type_member['params'])}",
                    f"ret = {json.dumps(type_member['ret'])}",
                ]
                if type_member["optional_tail"]:
                    lines.append(f"optional_tail = {type_member['optional_tail']}")
            lines.append("")
    return "\n".join(lines)


def norm_type(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip())


def parse_kernel_range(
    text: str,
) -> tuple[tuple[int, int, int], tuple[int, int, int]] | None:
    match = KERNEL_RANGE_RE.match(text)
    if match is None:
        return None
    numbers = tuple(int(part) for part in match.groups())
    return numbers[:3], numbers[3:]


def readme_kernel_range() -> str | None:
    """The `kernel` cell of the README §2 compatibility table, or None.

    The column is found by its header name, not by position or by taking the
    row's first code span: the same row also carries the language-spec link
    and the reference implementation's commit in code spans.
    """
    rows: list[list[str]] = []
    for raw in README.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("|"):
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
    for index, cells in enumerate(rows):
        if "std spec" not in cells or "kernel" not in cells:
            continue
        column = cells.index("kernel")
        for data in rows[index + 1 :]:
            if all(set(cell) <= set("-: ") for cell in data):
                continue  # the header separator row
            if len(data) > column and data[column]:
                return data[column].strip("` ").strip()
    return None


def validate(
    entries: dict[tuple[str, str], dict],
    types: dict[tuple[str, str], dict],
) -> list[str]:
    if not MANIFEST.exists():
        return [f"{MANIFEST.name} does not exist; run with --emit first"]
    version, kernel, modules = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
    problems: list[str] = []
    if version != 2:
        problems.append(f"manifest version is {version!r}, expected 2")
    if not isinstance(kernel, str) or not kernel:
        problems.append("manifest kernel range is missing")
    else:
        parsed = parse_kernel_range(kernel)
        if parsed is None:
            problems.append(f"manifest kernel range is malformed: {kernel!r}")
        elif parsed[0] >= parsed[1]:
            problems.append(f"manifest kernel range has no width: {kernel!r}")
        readme = readme_kernel_range()
        if readme is None:
            problems.append(
                "README §2 compatibility table is missing the `kernel` column"
            )
        elif readme != kernel:
            problems.append(
                f"README kernel {readme!r} != manifest kernel {kernel!r}"
            )

    seen_modules = set()
    seen_members: set[tuple[str, str]] = set()
    for module in modules:
        name = module.get("name")
        if name not in MODULE_META:
            problems.append(f"unknown module {name!r}")
            continue
        if name in seen_modules:
            problems.append(f"duplicate module {name!r}")
            continue
        seen_modules.add(name)
        profile, caps, optional_caps = MODULE_META[name]
        if module.get("profile") != profile:
            problems.append(f"{name}: profile {module.get('profile')!r}, expected {profile!r}")
        if module.get("capabilities", []) != caps:
            problems.append(f"{name}: capabilities {module.get('capabilities', [])!r}, expected {caps!r}")
        if module.get("optional_capabilities", []) != optional_caps:
            problems.append(
                f"{name}: optional_capabilities {module.get('optional_capabilities', [])!r}, expected {optional_caps!r}"
            )
        for member in module["members"]:
            member_name = member.get("name")
            key = (name, member_name)
            if key in seen_members:
                problems.append(f"{name}::{member_name}: duplicate member")
                continue
            seen_members.add(key)
            expected = entries.get(key)
            if expected is None:
                problems.append(f"{name}::{member_name}: not in signature-index.md (or not a manifest member)")
                continue
            if member.get("kind") != expected["kind"]:
                problems.append(f"{name}::{member_name}: kind {member.get('kind')!r}, expected {expected['kind']!r}")
                continue
            if expected["kind"] == "const":
                if norm_type(str(member.get("type", ""))) != norm_type(expected["type"]):
                    problems.append(
                        f"{name}::{member_name}: type {member.get('type')!r}, expected {expected['type']!r}"
                    )
            else:
                actual_params = [norm_type(str(p)) for p in member.get("params", [])]
                expected_params = [norm_type(p) for p in expected["params"]]
                if actual_params != expected_params:
                    problems.append(
                        f"{name}::{member_name}: params {actual_params!r}, expected {expected_params!r}"
                    )
                if norm_type(str(member.get("ret", ""))) != norm_type(expected["ret"]):
                    problems.append(
                        f"{name}::{member_name}: ret {member.get('ret')!r}, expected {expected['ret']!r}"
                    )
                if member.get("optional_tail", 0) != expected["optional_tail"]:
                    problems.append(
                        f"{name}::{member_name}: optional_tail {member.get('optional_tail', 0)}, expected {expected['optional_tail']}"
                    )
                actual_generics = member.get("generics", [])
                if actual_generics != expected["generics"]:
                    problems.append(
                        f"{name}::{member_name}: generics {actual_generics!r}, expected {expected['generics']!r}"
                    )
            if member.get("face", True) != expected["face"]:
                problems.append(
                    f"{name}::{member_name}: face {member.get('face', True)}, expected {expected['face']}"
                )
            capability = MEMBER_CAPABILITY.get(key)
            if member.get("capability") != capability:
                problems.append(
                    f"{name}::{member_name}: capability {member.get('capability')!r}, expected {capability!r}"
                )

        seen_types: set[tuple[str, str]] = set()
        for type_entry in module.get("types", []):
            type_name = type_entry.get("name")
            key = (name, type_name)
            if key in seen_types:
                problems.append(f"{name}::{type_name}: duplicate type")
                continue
            seen_types.add(key)
            expected = types.get(key)
            if expected is None:
                problems.append(f"{name}::{type_name}: not in signature-index.md")
                continue
            actual_fields = [
                (field.get("name"), norm_type(str(field.get("type", ""))))
                for field in type_entry.get("fields", [])
            ]
            expected_fields = [
                (field["name"], norm_type(field["type"])) for field in expected["fields"]
            ]
            if actual_fields != expected_fields:
                problems.append(
                    f"{name}::{type_name}: fields {actual_fields!r}, expected {expected_fields!r}"
                )
            actual_members = type_entry.get("members", [])
            expected_members = {member["name"]: member for member in expected["members"]}
            seen_type_members: set[str] = set()
            for type_member in actual_members:
                member_name = type_member.get("name")
                if member_name in seen_type_members:
                    problems.append(f"{name}::{type_name}::{member_name}: duplicate member")
                    continue
                seen_type_members.add(member_name)
                expected_member = expected_members.get(member_name)
                if expected_member is None:
                    problems.append(
                        f"{name}::{type_name}::{member_name}: not in signature-index.md"
                    )
                    continue
                if type_member.get("kind") != expected_member["kind"]:
                    problems.append(
                        f"{name}::{type_name}::{member_name}: kind "
                        f"{type_member.get('kind')!r}, expected {expected_member['kind']!r}"
                    )
                actual_params = [
                    norm_type(str(param)) for param in type_member.get("params", [])
                ]
                expected_params = [norm_type(param) for param in expected_member["params"]]
                if actual_params != expected_params:
                    problems.append(
                        f"{name}::{type_name}::{member_name}: params "
                        f"{actual_params!r}, expected {expected_params!r}"
                    )
                if norm_type(str(type_member.get("ret", ""))) != norm_type(
                    expected_member["ret"]
                ):
                    problems.append(
                        f"{name}::{type_name}::{member_name}: ret "
                        f"{type_member.get('ret')!r}, expected {expected_member['ret']!r}"
                    )
                if type_member.get("optional_tail", 0) != expected_member["optional_tail"]:
                    problems.append(
                        f"{name}::{type_name}::{member_name}: optional_tail "
                        f"{type_member.get('optional_tail', 0)}, expected "
                        f"{expected_member['optional_tail']}"
                    )
            for expected_member in expected_members.values():
                if expected_member["name"] not in seen_type_members:
                    problems.append(
                        f"{name}::{type_name}::{expected_member['name']}: missing from "
                        f"signature-manifest.toml"
                    )

    for name in MODULE_ORDER:
        if name not in seen_modules:
            problems.append(f"missing module {name!r}")
    for key in entries:
        if key not in seen_members:
            problems.append(f"{key[0]}::{key[1]}: missing from signature-manifest.toml")
    for key in types:
        if key[0] in seen_modules and key not in {
            (module["name"], type_entry.get("name"))
            for module in modules
            for type_entry in module.get("types", [])
        }:
            problems.append(f"{key[0]}::{key[1]}: missing from signature-manifest.toml")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help=f"write {MANIFEST.name} from the index")
    args = parser.parse_args()
    entries = collect_index()
    types = collect_index_types()
    if args.emit:
        MANIFEST.write_text(emit(entries, types), encoding="utf-8")
        print(f"wrote {MANIFEST.name} ({len(entries)} members, {len(types)} types)")
        return 0
    problems = validate(entries, types)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"{MANIFEST.name} matches {INDEX.name} ({len(entries)} members)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
