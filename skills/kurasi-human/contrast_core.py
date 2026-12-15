#!/usr/bin/env python3
"""WCAG 2.x sRGB contrast calculations shared by the CLI and optional MCP tool."""

from __future__ import annotations

import re
from typing import Any

_HEX_RE = re.compile(r"^[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?$")


def parse_hex(value: str) -> tuple[int, int, int]:
    """Parse #RGB or #RRGGBB. Alpha channels and CSS functions are not accepted."""
    if not isinstance(value, str):
        raise ValueError("color must be a string in #RGB or #RRGGBB format")
    normalized = value.strip()
    if normalized.startswith("#"):
        normalized = normalized[1:]
    if not _HEX_RE.fullmatch(normalized):
        raise ValueError(f"invalid hex color {value!r}; use #RGB or #RRGGBB")
    if len(normalized) == 3:
        normalized = "".join(char * 2 for char in normalized)
    return tuple(int(normalized[index:index + 2], 16) for index in (0, 2, 4))  # type: ignore[return-value]


def _linearize(channel: int) -> float:
    """Convert one 8-bit sRGB channel to linear light using current WCAG formula."""
    srgb = channel / 255.0
    if srgb <= 0.04045:
        return srgb / 12.92
    return ((srgb + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    red, green, blue = (_linearize(channel) for channel in rgb)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(foreground: str | tuple[int, int, int], background: str | tuple[int, int, int]) -> float:
    fg_rgb = parse_hex(foreground) if isinstance(foreground, str) else foreground
    bg_rgb = parse_hex(background) if isinstance(background, str) else background
    if len(fg_rgb) != 3 or len(bg_rgb) != 3 or any(not isinstance(c, int) or c < 0 or c > 255 for c in (*fg_rgb, *bg_rgb)):
        raise ValueError("RGB colors must contain three integer channels between 0 and 255")
    fg_lum = relative_luminance(fg_rgb)
    bg_lum = relative_luminance(bg_rgb)
    lighter, darker = max(fg_lum, bg_lum), min(fg_lum, bg_lum)
    return (lighter + 0.05) / (darker + 0.05)


def check_contrast(foreground: str, background: str) -> dict[str, Any]:
    """Return unrounded and display ratios plus WCAG 1.4.3 text thresholds."""
    ratio = contrast_ratio(foreground, background)
    return {
        "foreground": foreground.strip(),
        "background": background.strip(),
        "ratio": round(ratio, 2),
        "raw_ratio": ratio,
        "normal_text": {"criterion": "WCAG 1.4.3 AA", "threshold": 4.5, "pass": ratio >= 4.5},
        "large_text": {"criterion": "WCAG 1.4.3 AA", "threshold": 3.0, "pass": ratio >= 3.0},
    }
