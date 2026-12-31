"""Generate StrEnum endpoints, metadata, and reference docs from FortiOS schema JSONs."""

from __future__ import annotations

import argparse
import hashlib
import json
import keyword
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = ROOT / "docs" / ".fortios_api_docs" / "fortios_schemas"
ENDPOINTS_OUT = ROOT / "src" / "fortios_api" / "endpoints.py"
METADATA_OUT = ROOT / "src" / "fortios_api" / "_spec_metadata.py"
DOCS_OUT = ROOT / "docs" / "endpoints_reference.md"
MANIFEST_OUT = ROOT / "schema_manifest.json"
SCHEMA_FILES = (
    "api_v2_cmdb.json",
    "api_v2_log.json",
    "api_v2_monitor.json",
    "api_v2_service.json",
)
MAX_LINE_LENGTH = 120


@dataclass(frozen=True, slots=True)
class CmdbEndpointRow:
    member: str
    url: str
    category: str
    mkey: str
    object_range: str
    access_group: str
    readonly: bool


@dataclass(frozen=True, slots=True)
class DirectoryEndpointRow:
    member: str
    url: str
    http_method: str
    access_group: str
    file_download: bool
    file_upload: bool
    deprecated: bool


@dataclass(slots=True)
class ClassSpec:
    name: str
    family: str
    raw_path: str
    docstring: str
    cmdb_rows: list[CmdbEndpointRow]
    dir_rows: list[DirectoryEndpointRow]


def _to_pascal_case(raw: str) -> str:
    """Convert a dotted/hyphenated domain path into PascalCase."""
    parts = re.split(r"[^a-zA-Z0-9]+", raw)
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def _to_member_name(raw: str) -> str:
    """Convert a segment or name into a valid UPPER_SNAKE_CASE Python identifier."""
    if raw.startswith(":"):
        return "BY_" + re.sub(r"[^a-zA-Z0-9]+", "_", raw[1:]).strip("_").upper()
    snake = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", raw)
    snake = re.sub(r"[^a-zA-Z0-9]+", "_", snake).strip("_").upper()
    if not snake or snake[0].isdigit() or keyword.iskeyword(snake):
        snake = f"EP_{snake}"
    return snake


def _normalize_segment(seg: str) -> str:
    """Convert FortiOS ':param' path placeholders to '{param}'."""
    if seg.startswith(":"):
        return "{" + seg[1:] + "}"
    return seg


def _log_class_name(raw_path: str) -> str:
    """Map Log API raw_path segments to <Family><Domain> StrEnum class names."""
    if raw_path == ":source":
        return "LogSource"
    if raw_path == "search":
        return "LogSearch"
    return f"Log{_to_pascal_case(raw_path)}"


def _log_member_name(raw_path: str, raw_name: str, action: str) -> str:
    """Produce concise, readable member names for LogSource and LogSearch classes."""
    if raw_path == ":source" and raw_name == ":type":
        if action == "?subtype":
            return "ENTRIES"
        return _to_member_name(action)
    if raw_path == ":source":
        parts = [_to_member_name(raw_name)]
        if action and action != "select" and not action.startswith("?"):
            parts.append(_to_member_name(action))
        return "_".join(p for p in parts if p)
    if raw_path == "search":
        return _to_member_name(raw_name)

    tokens = [_to_member_name(raw_path), _to_member_name(raw_name)]
    if action.startswith("?"):
        tokens.append(_to_member_name(action[1:]))
    elif action and action != "select":
        tokens.append(_to_member_name(action))
    return "_".join(t for t in tokens if t)


def _family_docstring(family: str, raw_path: str) -> str:
    """Return a clear, family-aware docstring for a generated StrEnum class."""
    if family == "cmdb":
        return f"Configuration API (CMDB) endpoints for {raw_path} (/api/v2/cmdb/{raw_path}/*)."
    if family == "monitor":
        return f"Monitor API endpoints for {raw_path} (/api/v2/monitor/{raw_path}/*) — live state and actions."
    if family == "service":
        return f"Service API endpoints for {raw_path} (/api/v2/service/{raw_path}/*)."
    if raw_path == ":source":
        return "Log API endpoints (/api/v2/log/{source}/*) for traffic, event, and UTM log retrieval and archives."
    if raw_path == "search":
        return "Log API endpoints (/api/v2/log/search/*) for asynchronous log search status and abort."
    return f"Log API endpoints for {raw_path} (/api/v2/log/{raw_path}/*)."


def _collect_cmdb() -> tuple[dict[str, ClassSpec], dict[str, dict[str, str | None]]]:
    """Parse api_v2_cmdb.json into grouped class specs and CMDB metadata."""
    data = json.loads((SCHEMAS_DIR / "api_v2_cmdb.json").read_text(encoding="utf-8"))
    by_class: dict[str, ClassSpec] = {}
    metadata: dict[str, dict[str, str | None]] = {}

    for entry in data.get("results", []):
        path = entry["path"]
        name = entry["name"]
        schema = entry.get("schema", {})
        cls_name = f"Cmdb{_to_pascal_case(path)}"
        member_name = _to_member_name(name)
        url = f"/api/v2/cmdb/{path}/{name}"

        category = schema.get("category")
        mkey = schema.get("mkey")
        object_range = schema.get("object_range")
        access_group = schema.get("access_group") or "-"
        readonly = bool(schema.get("readonly"))

        spec = by_class.get(cls_name)
        if spec is None:
            spec = ClassSpec(
                name=cls_name,
                family="cmdb",
                raw_path=path,
                docstring=_family_docstring("cmdb", path),
                cmdb_rows=[],
                dir_rows=[],
            )
            by_class[cls_name] = spec

        spec.cmdb_rows.append(
            CmdbEndpointRow(
                member=member_name,
                url=url,
                category=category or "-",
                mkey=mkey or "-",
                object_range=object_range or "-",
                access_group=access_group,
                readonly=readonly,
            )
        )
        metadata[url] = {
            "category": category,
            "mkey": mkey,
            "object_range": object_range,
        }

    return by_class, metadata


def _collect_directory_family(
    filename: str,
    family: str,
    prefix: str,
) -> tuple[dict[str, ClassSpec], dict[str, str]]:
    """Parse monitor/service/log directory schema JSON into grouped class specs."""
    data = json.loads((SCHEMAS_DIR / filename).read_text(encoding="utf-8"))
    directory = data.get("directory") or data.get("results", {}).get("directory", [])

    by_class: dict[str, ClassSpec] = {}
    methods: dict[str, str] = {}

    for entry in directory:
        raw_path = entry["path"]
        raw_name = entry["name"]
        action = entry.get("action", "") or ""
        req = entry.get("request") or {}
        resp = entry.get("response") or {}
        http_method = (req.get("http_method") or "GET").upper()
        access_group = entry.get("access_group") or "-"
        file_download = bool(resp.get("file_download"))
        file_upload = bool(req.get("file_upload"))
        deprecated = bool(resp.get("deprecated"))

        cls_name = _log_class_name(raw_path) if family == "log" else f"{prefix}{_to_pascal_case(raw_path)}"
        norm_path = _normalize_segment(raw_path)
        norm_name = _normalize_segment(raw_name)

        if family == "log":
            member_name = _log_member_name(raw_path, raw_name, action)
            if action.startswith("?"):
                url = f"/api/v2/{family}/{norm_path}/{norm_name}"
            elif action and action != "select":
                norm_action = _normalize_segment(action)
                url = f"/api/v2/{family}/{norm_path}/{norm_name}/{norm_action}"
            else:
                url = f"/api/v2/{family}/{norm_path}/{norm_name}"
        else:
            tokens = [_to_member_name(raw_name)]
            if action.startswith("?"):
                url = f"/api/v2/{family}/{norm_path}/{norm_name}"
                tokens.append(_to_member_name(action[1:]))
            elif action and action != "select":
                norm_action = _normalize_segment(action)
                url = f"/api/v2/{family}/{norm_path}/{norm_name}/{norm_action}"
                tokens.append(_to_member_name(action))
            else:
                url = f"/api/v2/{family}/{norm_path}/{norm_name}"
            member_name = "_".join(t for t in tokens if t)

        spec = by_class.get(cls_name)
        if spec is None:
            spec = ClassSpec(
                name=cls_name,
                family=family,
                raw_path=raw_path,
                docstring=_family_docstring(family, raw_path),
                cmdb_rows=[],
                dir_rows=[],
            )
            by_class[cls_name] = spec

        spec.dir_rows.append(
            DirectoryEndpointRow(
                member=member_name,
                url=url,
                http_method=http_method,
                access_group=access_group,
                file_download=file_download,
                file_upload=file_upload,
                deprecated=deprecated,
            )
        )
        methods[url] = http_method

    return by_class, methods


def _dedupe_cmdb_rows(rows: list[CmdbEndpointRow]) -> list[CmdbEndpointRow]:
    """Ensure unique member names within a CMDB StrEnum class."""
    seen: dict[str, int] = defaultdict(int)
    result: list[CmdbEndpointRow] = []
    for row in sorted(rows, key=lambda r: r.member):
        seen[row.member] += 1
        name = row.member if seen[row.member] == 1 else f"{row.member}_{seen[row.member]}"
        result.append(
            CmdbEndpointRow(
                member=name,
                url=row.url,
                category=row.category,
                mkey=row.mkey,
                object_range=row.object_range,
                access_group=row.access_group,
                readonly=row.readonly,
            )
        )
    return result


def _dedupe_dir_rows(rows: list[DirectoryEndpointRow]) -> list[DirectoryEndpointRow]:
    """Ensure unique member names within a directory StrEnum class."""
    seen: dict[str, int] = defaultdict(int)
    result: list[DirectoryEndpointRow] = []
    for row in sorted(rows, key=lambda r: r.member):
        seen[row.member] += 1
        name = row.member if seen[row.member] == 1 else f"{row.member}_{seen[row.member]}"
        result.append(
            DirectoryEndpointRow(
                member=name,
                url=row.url,
                http_method=row.http_method,
                access_group=row.access_group,
                file_download=row.file_download,
                file_upload=row.file_upload,
                deprecated=row.deprecated,
            )
        )
    return result


def _render_endpoints_py(all_classes: dict[str, ClassSpec]) -> str:
    """Render Ruff-formatted src/fortios_api/endpoints.py."""
    lines: list[str] = [
        '"""Declarative FortiOS REST API v2 endpoint definitions using StrEnum.',
        "",
        "Auto-generated from docs/.fortios_api_docs/fortios_schemas/*.json by scripts/generate_endpoints.py.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from enum import StrEnum",
    ]

    for cls_name in sorted(all_classes):
        spec = all_classes[cls_name]
        lines.append("")
        lines.append("")
        lines.append(f"class {cls_name}(StrEnum):")
        lines.append(f'    """{spec.docstring}"""')
        lines.append("")
        members = (
            [(r.member, r.url) for r in spec.cmdb_rows]
            if spec.family == "cmdb"
            else [(r.member, r.url) for r in spec.dir_rows]
        )
        for member_name, url in members:
            assignment = f'    {member_name} = "{url}"'
            if len(assignment) <= MAX_LINE_LENGTH:
                lines.append(assignment)
            else:
                lines.append(f"    {member_name} = (")
                lines.append(f'        "{url}"')
                lines.append("    )")

    lines.append("")
    lines.append("")
    lines.append("__all__ = [")
    lines.extend(f'    "{cls_name}",' for cls_name in sorted(all_classes))
    lines.append("]")
    lines.append("")
    return "\n".join(lines)


def _render_metadata_py(
    cmdb_meta: dict[str, dict[str, str | None]],
    all_methods: dict[str, str],
) -> str:
    """Render src/fortios_api/_spec_metadata.py."""
    lines: list[str] = [
        '"""Auto-generated FortiOS REST API v2 endpoint metadata.',
        "",
        "Generated from docs/.fortios_api_docs/fortios_schemas/*.json by scripts/generate_endpoints.py.",
        '"""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import Final",
        "",
        "CMDB_METADATA: Final[dict[str, dict[str, str | None]]] = {",
    ]
    for url in sorted(cmdb_meta):
        info = cmdb_meta[url]
        lines.append(
            f'    "{url}": {{"category": {info["category"]!r}, "mkey": {info["mkey"]!r}, '
            f'"object_range": {info["object_range"]!r}}},'
        )
    lines.append("}")
    lines.append("")
    lines.append("DIRECTORY_METHODS: Final[dict[str, str]] = {")
    lines.extend(f'    "{url}": {all_methods[url]!r},' for url in sorted(all_methods))
    lines.append("}")
    lines.append("")
    return "\n".join(lines)


def _assign_unique_anchors(class_names: list[str]) -> dict[str, str]:
    """Assign collision-free lowercase HTML anchor IDs for all classes."""
    used: dict[str, int] = defaultdict(int)
    anchors: dict[str, str] = {}
    for name in class_names:
        base = name.lower()
        used[base] += 1
        anchors[name] = base if used[base] == 1 else f"{base}-{used[base]}"
    return anchors


def _render_endpoints_reference_md(all_classes: dict[str, ClassSpec], version: str, build: int) -> str:
    """Render docs/endpoints_reference.md from parsed FortiOS schemas."""
    cmdb_specs = [all_classes[k] for k in sorted(all_classes) if all_classes[k].family == "cmdb"]
    monitor_specs = [all_classes[k] for k in sorted(all_classes) if all_classes[k].family == "monitor"]
    service_specs = [all_classes[k] for k in sorted(all_classes) if all_classes[k].family == "service"]
    log_specs = [all_classes[k] for k in sorted(all_classes) if all_classes[k].family == "log"]

    cmdb_count = sum(len(s.cmdb_rows) for s in cmdb_specs)
    monitor_count = sum(len(s.dir_rows) for s in monitor_specs)
    service_count = sum(len(s.dir_rows) for s in service_specs)
    log_count = sum(len(s.dir_rows) for s in log_specs)
    total_classes = len(all_classes)
    total_endpoints = cmdb_count + monitor_count + service_count + log_count

    anchors = _assign_unique_anchors(sorted(all_classes))

    lines: list[str] = [
        '# FortiOS API (`fortios-api`) — Endpoints Reference <a id="top"></a>',
        "",
        "[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)",
        f"[![FortiOS {version}](https://img.shields.io/badge/FortiOS-{version}%20(build%20{build})-red.svg)](#)",
        "[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)",
        "",
        f"Auto-generated catalog of all **{total_classes} `StrEnum` classes** and **{total_endpoints} endpoint constants** in `fortios-api`, generated from FortiOS `{version}` (build `{build}`) schemas via `scripts/generate_endpoints.py`.",
        "",
        "**Docs:** [Hub](./README.md) • [Getting Started](./getting_started.md) • [API Reference](./api_reference.md) • [Architecture](./architecture.md) • **Endpoints Reference**",
        "",
        "---",
        "",
        "## Quick Navigation",
        "",
        "| API Family | Classes | Endpoints | Jump Link |",
        "| --- | :---: | :---: | --- |",
        f"| **Configuration / CMDB (`Cmdb*`)** | {len(cmdb_specs)} | {cmdb_count} | [Configuration (CMDB) Endpoints](#cmdb-endpoints) |",
        f"| **Monitor (`Monitor*`)** | {len(monitor_specs)} | {monitor_count} | [Monitor Endpoints](#monitor-endpoints) |",
        f"| **Service (`Service*`)** | {len(service_specs)} | {service_count} | [Service Endpoints](#service-endpoints) |",
        f"| **Log (`Log*`)** | {len(log_specs)} | {log_count} | [Log Endpoints](#log-endpoints) |",
        f"| **Total** | **{total_classes}** | **{total_endpoints}** | |",
        "",
        "---",
        "",
        '<a id="cmdb-endpoints"></a>',
        "## Configuration (CMDB) Endpoints",
        "",
        "| Class | Endpoints | Quick Import |",
        "| --- | :---: | --- |",
    ]

    lines.extend(
        f"| [`{spec.name}`](#{anchors[spec.name]}) | {len(spec.cmdb_rows)} | `from fortios_api import {spec.name}` |"
        for spec in cmdb_specs
    )
    lines.append("")

    for spec in cmdb_specs:
        lines.append(f'### <a id="{anchors[spec.name]}"></a>`{spec.name}`')
        lines.append("")
        lines.append(spec.docstring)
        lines.append("")
        lines.append(f"Import: `from fortios_api import {spec.name}`")
        lines.append("")
        lines.append("| Member | Path | Category | `mkey` | Scope | Access Group | Notes |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- |")
        for row in spec.cmdb_rows:
            note = "`readonly`" if row.readonly else "-"
            mkey_cell = f"`{row.mkey}`" if row.mkey != "-" else "`-`"
            ag_cell = f"`{row.access_group}`" if row.access_group != "-" else "-"
            lines.append(
                f"| `{row.member}` | `{row.url}` | `{row.category}` | {mkey_cell} | `{row.object_range}` | {ag_cell} | {note} |"
            )
        lines.append("")

    def append_directory_section(
        anchor_id: str,
        heading: str,
        specs: list[ClassSpec],
        *,
        class_notes: dict[str, str] | None = None,
    ) -> None:
        lines.append(f'<a id="{anchor_id}"></a>')
        lines.append(f"## {heading}")
        lines.append("")
        lines.append("| Class | Endpoints | Quick Import |")
        lines.append("| --- | :---: | --- |")
        lines.extend(
            f"| [`{spec.name}`](#{anchors[spec.name]}) | {len(spec.dir_rows)} | `from fortios_api import {spec.name}` |"
            for spec in specs
        )
        lines.append("")
        for spec in specs:
            lines.append(f'### <a id="{anchors[spec.name]}"></a>`{spec.name}`')
            lines.append("")
            lines.append(spec.docstring)
            lines.append("")
            lines.append(f"Import: `from fortios_api import {spec.name}`")
            note = class_notes.get(spec.name) if class_notes else None
            if note:
                lines.append("")
                lines.append(note)
            lines.append("")
            lines.append("| Member | Path | Method | Access Group | Notes |")
            lines.append("| --- | --- | :---: | --- | --- |")
            for row in spec.dir_rows:
                flags: list[str] = []
                if row.file_download:
                    flags.append("`file_download`")
                if row.file_upload:
                    flags.append("`file_upload`")
                if row.deprecated:
                    flags.append("`deprecated`")
                notes_cell = ", ".join(flags) if flags else "-"
                ag_cell = f"`{row.access_group}`" if row.access_group != "-" else "-"
                lines.append(f"| `{row.member}` | `{row.url}` | `{row.http_method}` | {ag_cell} | {notes_cell} |")
            lines.append("")
        lines.append("[↑ Back to Top](#top)")
        lines.append("")

    append_directory_section("monitor-endpoints", "Monitor Endpoints", monitor_specs)
    append_directory_section("service-endpoints", "Service Endpoints", service_specs)
    append_directory_section(
        "log-endpoints",
        "Log Endpoints",
        log_specs,
        class_notes={
            "LogSource": (
                "Typical path parameter values: `{source}` is usually `memory`, `disk`, `fortianalyzer`, "
                "or `forticloud`; `{type}` is usually `traffic`, `event`, or `utm`."
            ),
            "LogSearch": "Path parameter `{session_id}` identifies an asynchronous FortiOS log search session.",
        },
    )
    return "\n".join(lines).rstrip() + "\n"


def _schema_version_and_build() -> tuple[str, int]:
    """Read and validate FortiOS version/build across all schema files."""
    versions: set[str] = set()
    builds: set[int] = set()
    for filename in SCHEMA_FILES:
        data = json.loads((SCHEMAS_DIR / filename).read_text(encoding="utf-8"))
        version = data.get("version")
        build = data.get("build")
        if not isinstance(version, str) or not isinstance(build, int):
            raise ValueError(f"{SCHEMAS_DIR / filename} must declare a FortiOS version and build.")
        versions.add(version)
        builds.add(build)
    if len(versions) != 1 or len(builds) != 1:
        raise ValueError("Schema inputs must all come from the same FortiOS version and build.")
    return next(iter(versions)), next(iter(builds))


def _render_manifest(generated_files: dict[Path, str]) -> str:
    """Create stable provenance metadata and content hashes for the input schemas."""
    schema_entries = {}
    versions: set[str] = set()
    builds: set[int] = set()

    for filename in SCHEMA_FILES:
        schema_path = SCHEMAS_DIR / filename
        data = json.loads(schema_path.read_text(encoding="utf-8"))
        version = data.get("version")
        build = data.get("build")
        if not isinstance(version, str) or not isinstance(build, int):
            raise ValueError(f"{schema_path} must declare a FortiOS version and build.")
        versions.add(version)
        builds.add(build)
        schema_entries[filename] = {
            "fortios_version": version,
            "build": build,
            "sha256": hashlib.sha256(schema_path.read_bytes()).hexdigest(),
        }

    if len(versions) != 1 or len(builds) != 1:
        raise ValueError("Schema inputs must all come from the same FortiOS version and build.")

    fortios_version = next(iter(versions))
    build = next(iter(builds))
    manifest = {
        "fortios_version": fortios_version,
        "build": build,
        "source": "FortiGate REST API schema export",
        "source_url": None,
        "retrieved_at": None,
        "source_revision": f"{fortios_version} build {build}",
        "source_note": (
            "Extracted from a FortiGate using schema_extract.ipynb. The device hostname is omitted; "
            "the original retrieval date was not preserved."
        ),
        "schemas": schema_entries,
        "generated_files": {
            path.relative_to(ROOT).as_posix(): hashlib.sha256(content.encode("utf-8")).hexdigest()
            for path, content in generated_files.items()
        },
    }
    return json.dumps(manifest, indent=2, sort_keys=True) + "\n"


def _check_without_schema_sources() -> None:
    """Check committed generated-file hashes when source schemas are absent from checkout."""
    if not MANIFEST_OUT.is_file():
        raise SystemExit(f"Cannot check generated files without the schema sources or {MANIFEST_OUT.name}.")

    manifest = json.loads(MANIFEST_OUT.read_text(encoding="utf-8"))
    if set(manifest.get("schemas", {})) != set(SCHEMA_FILES):
        raise SystemExit("schema_manifest.json does not list the expected schema input files.")
    expected_hashes = manifest.get("generated_files")
    expected_paths = {
        ENDPOINTS_OUT.relative_to(ROOT).as_posix(),
        METADATA_OUT.relative_to(ROOT).as_posix(),
        DOCS_OUT.relative_to(ROOT).as_posix(),
    }
    current_hashes = {
        path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
        for path in (ENDPOINTS_OUT, METADATA_OUT, DOCS_OUT)
        if path.is_file()
    }
    if set(expected_hashes or {}) != expected_paths or current_hashes != expected_hashes:
        raise SystemExit("Generated endpoint files do not match the hashes recorded in schema_manifest.json.")
    if len(current_hashes) != 3:
        raise SystemExit("A generated file is missing; schema hash verification is incomplete.")
    print("Generated endpoint files match schema_manifest.json; source schema hashes were not recomputed.")


def generate(*, check: bool = False) -> None:
    """Generate endpoint files, reference docs, and schema manifest, or check them without writing."""
    if check:
        available_schemas = [path.is_file() for path in (SCHEMAS_DIR / name for name in SCHEMA_FILES)]
        if not all(available_schemas):
            if any(available_schemas):
                raise SystemExit("Schema sources are incomplete; restore all schema files before checking.")
            _check_without_schema_sources()
            return

    version, build = _schema_version_and_build()
    cmdb_classes, cmdb_meta = _collect_cmdb()
    monitor_classes, monitor_methods = _collect_directory_family("api_v2_monitor.json", "monitor", "Monitor")
    service_classes, service_methods = _collect_directory_family("api_v2_service.json", "service", "Service")
    log_classes, log_methods = _collect_directory_family("api_v2_log.json", "log", "Log")

    all_classes: dict[str, ClassSpec] = {}
    for mapping in (cmdb_classes, monitor_classes, service_classes, log_classes):
        for cls_name, spec in mapping.items():
            existing = all_classes.get(cls_name)
            if existing is None:
                all_classes[cls_name] = spec
            else:
                existing.cmdb_rows.extend(spec.cmdb_rows)
                existing.dir_rows.extend(spec.dir_rows)

    for spec in all_classes.values():
        if spec.cmdb_rows:
            spec.cmdb_rows = _dedupe_cmdb_rows(spec.cmdb_rows)
        if spec.dir_rows:
            spec.dir_rows = _dedupe_dir_rows(spec.dir_rows)

    all_methods = {**monitor_methods, **service_methods, **log_methods}
    generated_files = {
        ENDPOINTS_OUT: _render_endpoints_py(all_classes),
        METADATA_OUT: _render_metadata_py(cmdb_meta, all_methods),
        DOCS_OUT: _render_endpoints_reference_md(all_classes, version, build),
    }
    generated_files[MANIFEST_OUT] = _render_manifest(generated_files)

    if check:
        stale_files = [
            str(path.relative_to(ROOT))
            for path, content in generated_files.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != content
        ]
        if stale_files:
            raise SystemExit(f"Generated files or schema manifest are stale: {', '.join(stale_files)}")
        print("Generated endpoint files, reference docs, and schema manifest are current.")
        return

    for path, content in generated_files.items():
        path.write_text(content, encoding="utf-8")

    total_endpoints = sum(len(s.cmdb_rows) + len(s.dir_rows) for s in all_classes.values())
    print(f"Generated {len(all_classes)} StrEnum classes with {total_endpoints} endpoints -> {ENDPOINTS_OUT}")
    print(f"Generated metadata ({len(cmdb_meta)} CMDB, {len(all_methods)} directory) -> {METADATA_OUT}")
    print(f"Generated endpoints reference -> {DOCS_OUT}")
    print(f"Generated schema provenance manifest -> {MANIFEST_OUT}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if generated endpoints, metadata, reference docs, or the schema manifest are stale",
    )
    generate(check=parser.parse_args().check)
