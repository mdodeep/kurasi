# Kurasi Human

This directory contains the `kurasi-human` Agent Skill and its supporting
accessibility utilities.

## Contents

- `SKILL.md`: human-centered accessibility and interaction guidance.
- `contrast-check.py`: command-line contrast checker.
- `contrast_core.py`: shared contrast calculation logic.
- `mcp_server.py`: optional MCP stdio server for the contrast checker.
- `requirements-mcp.txt`: dependency for the optional MCP server.
- `references/`: supporting accessibility and WCAG reference material.
- `LICENSE-accessibility-reference`: required license notice for separately
  licensed reference material.

## Contrast checker

Run the checker from the repository root:

```bash
python3 skills/kurasi-human/contrast-check.py "#FFFFFF" "#777777"
python3 skills/kurasi-human/contrast-check.py --selftest
```

The checker evaluates two solid sRGB hexadecimal colors. It does not inspect
rendered pages, opacity, gradients, images, overlays, or full WCAG conformance.

## Optional MCP server

The MCP server is optional. Install its listed requirements in an isolated
Python environment, then configure your MCP host to launch `mcp_server.py` over
stdio. Do not expose the server through an unauthenticated network endpoint.

## Author

`mdodeep`
