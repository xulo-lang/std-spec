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


def parse_manifest(text: str) -> tuple[int | None, list[dict]]:
    version = None
    modules: list[dict] = []
    module = None
    member = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line == "[[module]]":
            module = {"members": []}
            modules.append(module)
            member = None
            continue
        if line == "[[module.member]]":
            if module is None:
                raise ValueError("member before module")
            member = {}
            module["members"].append(member)
            continue
        if "=" not in line:
            raise ValueError(f"not a key/value line: {line!r}")
        key, value = line.split("=", 1)
        key = key.strip()
        parsed = parse_value(value.strip())
        if member is not None:
            member[key] = parsed
        elif module is not None:
            module[key] = parsed
        elif key == "version":
            version = parsed
        else:
            raise ValueError(f"top-level key before a module: {key!r}")
    return version, modules


def emit(entries: dict[tuple[str, str], dict]) -> str:
    lines = ["version = 1", ""]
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
    return "\n".join(lines)


def norm_type(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip())


def validate(entries: dict[tuple[str, str], dict]) -> list[str]:
    if not MANIFEST.exists():
        return [f"{MANIFEST.name} does not exist; run with --emit first"]
    version, modules = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
    problems: list[str] = []
    if version != 1:
        problems.append(f"manifest version is {version!r}, expected 1")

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

    for name in MODULE_ORDER:
        if name not in seen_modules:
            problems.append(f"missing module {name!r}")
    for key in entries:
        if key not in seen_members:
            problems.append(f"{key[0]}::{key[1]}: missing from signature-manifest.toml")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help=f"write {MANIFEST.name} from the index")
    args = parser.parse_args()
    entries = collect_index()
    if args.emit:
        MANIFEST.write_text(emit(entries), encoding="utf-8")
        print(f"wrote {MANIFEST.name} ({len(entries)} members)")
        return 0
    problems = validate(entries)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"{MANIFEST.name} matches {INDEX.name} ({len(entries)} members)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
