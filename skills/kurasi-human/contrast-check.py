#!/usr/bin/env python3
"""Check solid sRGB hex color pairs against WCAG text contrast thresholds.

Examples:
  python3 contrast-check.py "#FFFFFF" "#777777"
  python3 contrast-check.py FFF 777 --size normal
  python3 contrast-check.py "#FFFFFF" "#666666" --size both --json
  python3 contrast-check.py --selftest

Exit status: 0 when the selected size check(s) pass; 1 when a threshold fails;
2 for invalid input or a failed self-test. The default checks both normal and
large text thresholds; select --size large only after verifying the WCAG
large-scale text definition (18 pt regular or 14 pt bold).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from contrast_core import check_contrast, contrast_ratio, parse_hex

REFERENCE_HEADER = "| Pairing (foreground on background) | Ratio | Normal AA (4.5) | Large AA (3.0) |"
NAMED_COLORS = {"black": (0, 0, 0), "white": (255, 255, 255)}


def parse_pairing(pairing: str) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    parts = re.split(r"\s+on\s+", pairing.strip(), flags=re.IGNORECASE)
    if len(parts) != 2:
        raise ValueError(f"invalid pairing {pairing!r}")
    parsed = []
    for part in parts:
        token = part.strip()
        match = re.fullmatch(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", token)
        if match:
            parsed.append(parse_hex(match.group(1)))
        elif token.lower() in NAMED_COLORS:
            parsed.append(NAMED_COLORS[token.lower()])
        else:
            raise ValueError(f"cannot parse color {token!r} in pairing {pairing!r}")
    return parsed[0], parsed[1]


def parse_reference_rows(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    in_table = False
    with path.open(encoding="utf-8") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if line.strip() == REFERENCE_HEADER:
                in_table = True
                continue
            if not in_table:
                continue
            if not line.startswith("|"):
                break
            if line.startswith("|---"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) != 4:
                continue
            pairing, ratio, normal, large = cells
            try:
                rows.append({"pairing": pairing, "ratio": float(ratio), "normal": normal.upper(), "large": large.upper()})
            except ValueError as exc:
                raise ValueError(f"invalid reference-table row: {line}") from exc
    return rows


def selftest() -> int:
    doc_path = Path(__file__).resolve().parent / "references" / "WCAG.md"
    if not doc_path.is_file():
        print(f"selftest: reference file not found: {doc_path}", file=sys.stderr)
        return 2
    try:
        rows = parse_reference_rows(doc_path)
        if not rows:
            raise ValueError("no reference rows found")
        failures = 0
        for row in rows:
            fg, bg = parse_pairing(row["pairing"])
            raw = contrast_ratio(fg, bg)
            display = round(raw, 2)
            normal = "PASS" if raw >= 4.5 else "FAIL"
            large = "PASS" if raw >= 3.0 else "FAIL"
            if f"{display:.2f}" != f"{row['ratio']:.2f}":
                failures += 1
                print(f"FAIL {row['pairing']}: table ratio {row['ratio']:.2f}, computed {display:.2f}")
            if normal != row["normal"]:
                failures += 1
                print(f"FAIL {row['pairing']}: normal marked {row['normal']}, expected {normal}")
            if large != row["large"]:
                failures += 1
                print(f"FAIL {row['pairing']}: large marked {row['large']}, expected {large}")
        if failures:
            print(f"selftest: {failures} failure(s)")
            return 1
        print(f"selftest: {len(rows)} reference pairs OK")
        return 0
    except (OSError, ValueError) as exc:
        print(f"selftest: {exc}", file=sys.stderr)
        return 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Check WCAG text contrast for solid sRGB hex colors.")
    parser.add_argument("foreground", nargs="?", help="foreground/text color, #RGB or #RRGGBB")
    parser.add_argument("background", nargs="?", help="background color, #RGB or #RRGGBB")
    parser.add_argument("--size", choices=("normal", "large", "both"), default="both", help="text threshold to evaluate (default: both)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="print machine-readable JSON")
    parser.add_argument("--selftest", action="store_true", help="verify reference values in references/WCAG.md")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.selftest:
        if args.foreground is not None or args.background is not None:
            parser.error("--selftest cannot be combined with color arguments")
        return selftest()
    if args.foreground is None or args.background is None:
        parser.error("foreground and background are both required unless --selftest is used")
    try:
        # Validate both inputs before passing them to the shared implementation.
        parse_hex(args.foreground)
        parse_hex(args.background)
        result = check_contrast(args.foreground, args.background)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    selected = ("normal_text", "large_text") if args.size == "both" else (f"{args.size}_text",)
    passed = all(result[key]["pass"] for key in selected)
    if args.as_json:
        result["checked"] = list(selected)
        result["selected_pass"] = passed
        print(json.dumps(result, indent=2))
    else:
        print(f"ratio: {result['ratio']:.2f}:1")
        print(f"raw ratio: {result['raw_ratio']:.8f}:1")
        if "normal_text" in selected:
            print(f"normal text (4.5:1): {'PASS' if result['normal_text']['pass'] else 'FAIL'}")
        if "large_text" in selected:
            print(f"large-scale text (3.0:1): {'PASS' if result['large_text']['pass'] else 'FAIL'}")
        print("Note: 'large-scale' must be at least 18 pt regular or 14 pt bold.")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
