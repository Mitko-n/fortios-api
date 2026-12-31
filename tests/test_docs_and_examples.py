"""Automated checks for Markdown links/anchors and example notebook hygiene."""

from __future__ import annotations

import ast
import json
import re
from collections import Counter
from pathlib import Path

from fortios_api import endpoints

REPO_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
ENUM_REF_RE = re.compile(r"\b((?:Cmdb|Monitor|Service|Log)\w*)\.([A-Z0-9_]+)\b")


def _github_heading_slug(raw_heading: str) -> str:
    """Compute a GitHub-style Markdown heading slug preserving '--' from removed punctuation."""
    text = re.sub(r"<[^>]+>", "", raw_heading).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def _collect_anchors(md_path: Path) -> set[str]:
    content = md_path.read_text(encoding="utf-8")
    anchors = set(re.findall(r'<a\s+id="([^"]+)"', content))
    for line in content.splitlines():
        match = re.match(r"^#{1,6}\s+(.*)$", line)
        if match:
            slug = _github_heading_slug(match.group(1))
            if slug:
                anchors.add(slug)
    return anchors


def test_markdown_links_and_anchors_are_valid() -> None:
    md_files = [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").glob("*.md"))]
    anchor_cache = {path.resolve(): _collect_anchors(path) for path in md_files}
    broken: list[str] = []

    for md_file in md_files:
        for lineno, line in enumerate(md_file.read_text(encoding="utf-8").splitlines(), 1):
            for match in LINK_RE.finditer(line):
                target = match.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if "#" in target:
                    path_part, anchor = target.split("#", 1)
                else:
                    path_part, anchor = target, ""
                resolved = (md_file.parent / path_part).resolve() if path_part else md_file.resolve()
                if path_part and not resolved.exists():
                    broken.append(f"{md_file.relative_to(REPO_ROOT)}:{lineno} -> missing file {target}")
                elif anchor and resolved in anchor_cache and anchor not in anchor_cache[resolved]:
                    broken.append(f"{md_file.relative_to(REPO_ROOT)}:{lineno} -> missing anchor {target}")

    assert not broken, "Broken markdown links/anchors:\n" + "\n".join(broken)


def test_endpoints_reference_has_unique_anchors() -> None:
    content = (REPO_ROOT / "docs" / "endpoints_reference.md").read_text(encoding="utf-8")
    counts = Counter(re.findall(r'<a\s+id="([^"]+)"', content))
    duplicates = {anchor: count for anchor, count in counts.items() if count > 1}
    assert not duplicates, f"Duplicate anchors found in docs/endpoints_reference.md: {duplicates}"


def test_example_notebooks_are_clean_and_use_valid_endpoints() -> None:
    valid_enums: dict[str, set[str]] = {}
    for name in endpoints.__all__:
        cls = getattr(endpoints, name)
        valid_enums[name] = set(cls.__members__.keys())

    issues: list[str] = []
    notebooks = sorted((REPO_ROOT / "examples").glob("*.ipynb"))
    assert notebooks, "Expected example notebooks under examples/"

    for nb_path in notebooks:
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        code_cells: list[str] = []
        for idx, cell in enumerate(nb["cells"]):
            if cell.get("cell_type") == "code":
                if cell.get("execution_count") is not None or cell.get("outputs"):
                    issues.append(f"{nb_path.name}:cell {idx} has non-empty execution_count or outputs")
                code_cells.append("".join(cell.get("source", [])))

        full_code = "\n\n".join(code_cells)
        tree = ast.parse(full_code)
        imported: set[str] = set()
        used = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)}
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported.add(alias.asname or alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom) and node.module != "__future__":
                for alias in node.names:
                    imported.add(alias.asname or alias.name)

        unused = sorted(imported - used)
        if unused:
            issues.append(f"{nb_path.name}: unused imports {unused}")

        for match in ENUM_REF_RE.finditer(full_code):
            cls_name, attr_name = match.group(1), match.group(2)
            if cls_name in valid_enums and attr_name not in valid_enums[cls_name]:
                issues.append(f"{nb_path.name}: unknown enum member {cls_name}.{attr_name}")

    assert not issues, "Example notebook issues:\n" + "\n".join(issues)
