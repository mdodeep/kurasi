#!/usr/bin/env python3
"""Optional MCP stdio server for the Kurasi Kurasiin contrast checker.

Requires MCP Python SDK v2: pip install "mcp>=2,<3".
The SDK handles the MCP protocol lifecycle and current protocol revisions.
"""

from __future__ import annotations


from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from contrast_core import check_contrast as calculate_contrast

mcp = MCPServer("kurasi-contrast")


@mcp.tool()
def check_contrast(foreground: str, background: str) -> dict[str, object]:
    """Compute WCAG 1.4.3 text contrast for two solid sRGB hex colors.

    Large text means at least 18 pt regular or 14 pt bold. This tool cannot
    inspect gradients, images, alpha blending, CSS variables, or rendered DOM.
    """
    try:
        result = calculate_contrast(foreground, background)
    except (TypeError, ValueError) as exc:
        raise ToolError(str(exc)) from exc

    return {
        "foreground": result["foreground"],
        "background": result["background"],
        "ratio": result["ratio"],
        "raw_ratio": result["raw_ratio"],
        "normal_text_aa": result["normal_text"]["pass"],
        "large_text_aa": result["large_text"]["pass"],
        "large_text_definition": "at least 18 pt regular or 14 pt bold",
    }


if __name__ == "__main__":
    # MCP stdio uses stdout as the protocol stream. Do not print to stdout here.
    mcp.run()
