# Kurasi Code Comments

This directory contains the `kurasi-code-comments` Agent Skill.

## Files

- `SKILL.md`: rules for reviewing, writing, updating, and removing source-code
  comments, docblocks, docstrings, API documentation comments, TODO markers,
  and tooling directives.

## Scope

The skill is comment-only by default. It preserves executable code and treats
public API documentation, type annotations, generated markers, compiler and
lint directives, and legal notices as potentially functional source metadata.
It does not impose a universal one-line limit on docblocks or docstrings.

## Installation

From the repository root:

```bash
npx skills add mdodeep/kurasi --skill kurasi-code-comments
```

See the root `README.md` for the full installation and update guide.

## Author

`mdodeep`
