#!/usr/bin/env python3
"""Check that icons/map.json accounts for every icon in Tine's source.

    scripts/icon-audit.py <tine-clone>          # compare; exit 1 on any difference
    scripts/icon-audit.py <tine-clone> --dump   # print what was found, as JSON

Finds inline SVGs (by their drawing), symbol characters (by Unicode category, so
none has to be thought of first), ASCII characters standing alone as a label or
opening one ("+ New page"), escaped characters, icons drawn in CSS, and the arrows
the browser draws on <select> and <summary>. Each must have an entry in map.json that
either names a GNOME icon or says why Tine's own is kept. Run it against the new
tag after every Tine update.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

MAP = Path(__file__).resolve().parent.parent / "icons" / "map.json"
SKIP = re.compile(r"\.test\.|\.test-|test\.support|/mock|Fixtures|/i18n/(messages|literals|locales/(?!en/))")
SHAPE = re.compile(r"<(path|rect|circle|ellipse|line|polyline|polygon)\b([^>]*)>", re.S)
GEOMETRY = ("d", "x", "y", "width", "height", "rx", "cx", "cy", "r", "ry", "x1", "y1", "x2", "y2", "points")
# Typographic punctuation, not pictures.
PLAIN = set("–—…‘’“”„«»·§©®°´¨¿¡、。，；：？！（）【】《》〈〉「」『』￥\ufe0f\ufe0e\u200d")
LONE = re.compile(r"(?:>|^)\s*([+\-?xX!*#@~^…])\s*(?:</|$)", re.M)


def strip_comments(text: str) -> str:
    """Blank out comments, keeping line numbers."""
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    return re.sub(r"(^|\s)//[^\n]*", r"\1", text)


def shapes(body: str) -> str:
    out = []
    for tag, attrs in SHAPE.findall(body):
        geo = []
        for name in GEOMETRY:
            m = re.search(rf'(?<![\w-]){name}=(?:"([^"]*)"|\{{([^}}]*)\}})', attrs)
            if m:
                geo.append(f"{name}={m[1] if m[1] is not None else m[2]}")
        out.append(f"{tag} {' '.join(geo)}")
    return " | ".join(out)


def scan(root: Path) -> dict[str, dict[str, int]]:
    found: dict[str, Counter[str]] = {"svg": Counter(), "char": Counter(), "css": Counter(), "native": Counter()}
    for path in sorted((root / "src").rglob("*")):
        rel = path.relative_to(root / "src").as_posix()
        if path.suffix not in (".ts", ".tsx", ".css", ".ftl") or SKIP.search("/" + rel):
            continue
        raw = path.read_text(encoding="utf-8")
        if path.suffix == ".ftl":
            text = re.sub(r"^#.*$", "", raw, flags=re.M)
        else:
            text = strip_comments(raw)
        if path.suffix == ".tsx" or path.suffix == ".ts":
            for m in re.finditer(r"<svg\b[^>]*>(.*?)</svg>", text, re.S):
                found["svg"][shapes(m[1]) or f"?{rel}"] += 1
            if "createElementNS" in text:
                found["svg"][f"built in code: {rel}"] += text.count("createElementNS")
            for m in LONE.finditer(text):
                if path.suffix == ".tsx":
                    found["char"][f"{rel} {m[1]}"] += 1
            for tag in re.findall(r"<(summary|select)\b", text) if path.suffix == ".tsx" else ():
                found["native"][f"{rel} <{tag}>"] += 1
            for m in re.finditer(r"\\u\{?([0-9a-fA-F]{4,6})\}?", text):
                char = chr(int(m[1], 16))
                if unicodedata.category(char) in ("So", "Sm") and char not in PLAIN:
                    found["char"][f"{rel} {char}"] += 1
        if path.suffix == ".css":
            for rule in re.finditer(r"([^{}]+)\{([^{}]*)\}", text):
                selector = " ".join(rule[1].split())
                if "data:image" in rule[2] or re.search(r"rotate\(45deg\)", rule[2]):
                    found["css"][f"{rel} {selector}"] += 1
        where = rel
        for line in text.split("\n"):
            if path.suffix == ".ftl":  # name the message, not just the file
                m = re.match(r"([a-z][\w-]*) *=", line)
                where = f"{path.name} {m[1]}" if m else where
                label = re.match(r"[a-z][\w-]* *= *([^\w\s{\"(\[/.&%$#'`]) ", line)  # "+ New page"
                if label and ord(label[1]) < 128:
                    found["char"][f"{where} {label[1]}"] += 1
            for char in line:
                if ord(char) >= 128 and char not in PLAIN and unicodedata.category(char)[0] in "SP":
                    found["char"][f"{where} {char}"] += 1
    return {kind: dict(sorted(items.items())) for kind, items in found.items()}


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    found = scan(Path(sys.argv[1]).expanduser())
    if "--dump" in sys.argv:
        print(json.dumps(found, ensure_ascii=False, indent=1))
        return 0
    known = json.loads(MAP.read_text(encoding="utf-8"))
    problems = []
    total = 0
    for kind, items in found.items():
        entries = known.get(kind, {})
        for key, count in items.items():
            total += 1
            entry = entries.get(key)
            if entry is None:
                problems.append(f"NEW      {kind}: {key}")
            elif entry["count"] != count:
                problems.append(f"COUNT    {kind}: {key}: {entry['count']} in the map, {count} in Tine")
            elif not entry.get("icon") and not entry.get("keep"):
                problems.append(f"UNDECIDED {kind}: {key}")
        problems += [f"GONE     {kind}: {key}" for key in entries if key not in items]
    print("\n".join(problems) or f"All {total} icons accounted for.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
