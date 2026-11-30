#!/usr/bin/env python3
"""Check Markdown diagram coverage, inline local links, and fenced code blocks."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


SKIP_DIRECTORIES = {".git", ".venv", "build", "dist", "node_modules"}
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LINK = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+[^)]*)?\)")


def markdown_files(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*.md")
        if not any(part in SKIP_DIRECTORIES for part in path.relative_to(root).parts)
    )


def visible_markdown(path: Path) -> tuple[str, int, list[str]]:
    """Mask fenced code and HTML comments while counting Mermaid fences."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    visible: list[str] = []
    errors: list[str] = []
    mermaid_count = 0
    active_fence: tuple[str, int, int] | None = None

    for line_number, line in enumerate(lines, start=1):
        match = FENCE.match(line)
        if active_fence is None and match:
            marker, info = match.groups()
            if info.strip().lower().startswith("mermaid"):
                mermaid_count += 1
            active_fence = (marker[0], len(marker), line_number)
            visible.append("")
            continue

        if active_fence is not None:
            closing = FENCE.match(line)
            if (
                closing
                and closing.group(1)[0] == active_fence[0]
                and len(closing.group(1)) >= active_fence[1]
                and not closing.group(2).strip()
            ):
                active_fence = None
            visible.append("")
            continue

        visible.append(line)

    if active_fence is not None:
        errors.append(f"{path}:{active_fence[2]}: unclosed fenced code block")

    content = "\n".join(visible)
    content = re.sub(
        r"<!--.*?-->",
        lambda match: "\n" * match.group(0).count("\n"),
        content,
        flags=re.DOTALL,
    )
    return content, mermaid_count, errors


def check_local_links(path: Path, content: str) -> list[str]:
    errors: list[str] = []
    for match in LINK.finditer(content):
        destination = match.group(1).strip()
        if destination.startswith("<") and destination.endswith(">"):
            destination = destination[1:-1]

        parsed = urlsplit(destination)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue

        target = unquote(parsed.path)
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            line_number = content.count("\n", 0, match.start()) + 1
            errors.append(
                f"{path}:{line_number}: local link target does not exist: {target}"
            )
    return errors


def main() -> int:
    default_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root",
        nargs="?",
        type=Path,
        default=default_root,
        help="repository root (defaults to this script's repository)",
    )
    root = parser.parse_args().root.resolve()

    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    files = markdown_files(root)
    if not files:
        print(f"No Markdown files found under {root}", file=sys.stderr)
        return 1

    errors: list[str] = []
    mermaid_total = 0
    for path in files:
        content, mermaid_count, file_errors = visible_markdown(path)
        mermaid_total += mermaid_count
        errors.extend(file_errors)
        if mermaid_count == 0:
            errors.append(f"{path}: no Mermaid diagram found")
        errors.extend(check_local_links(path, content))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(
            f"Markdown checks failed: {len(errors)} issue(s) in "
            f"{len(files)} file(s); {mermaid_total} Mermaid diagram(s) found.",
            file=sys.stderr,
        )
        return 1

    print(
        f"Markdown checks passed: {len(files)} file(s), "
        f"{mermaid_total} Mermaid diagram(s), local links resolved, "
        "fenced blocks balanced."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
