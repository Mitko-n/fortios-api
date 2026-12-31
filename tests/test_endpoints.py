"""Tests for generated StrEnum endpoints and schema metadata."""

from __future__ import annotations

import json
from enum import StrEnum
from pathlib import Path

import fortios_api
from fortios_api import CmdbFirewall, _spec_metadata, endpoints


def test_core_firewall_endpoints_present() -> None:
    assert issubclass(endpoints.CmdbFirewall, StrEnum)
    assert CmdbFirewall is endpoints.CmdbFirewall
    assert CmdbFirewall.POLICY == "/api/v2/cmdb/firewall/policy"
    assert CmdbFirewall.ADDRESS == "/api/v2/cmdb/firewall/address"
    assert CmdbFirewall.ADDRGRP == "/api/v2/cmdb/firewall/addrgrp"
    assert endpoints.MonitorSystem.STATUS == "/api/v2/monitor/system/status"


def test_metadata_matches_cmdb_endpoints() -> None:
    assert _spec_metadata.CMDB_METADATA[endpoints.CmdbFirewall.POLICY]["mkey"] == "policyid"
    assert _spec_metadata.CMDB_METADATA[endpoints.CmdbFirewall.ADDRESS]["mkey"] == "name"
    assert _spec_metadata.CMDB_METADATA[endpoints.CmdbFirewall.POLICY]["category"] == "table"
    assert len(_spec_metadata.CMDB_METADATA) == 706
    assert len(_spec_metadata.DIRECTORY_METHODS) == 543


def test_log_and_service_endpoints_present() -> None:
    assert not hasattr(endpoints, "LogApi")
    assert len(endpoints.LogSource) == 5
    assert len(endpoints.LogSearch) == 2
    assert len(endpoints.__all__) == 144
    assert endpoints.LogSource.ARCHIVE == "/api/v2/log/{source}/{type}/archive"
    assert endpoints.LogSource.ARCHIVE_DOWNLOAD == "/api/v2/log/{source}/{type}/archive-download"
    assert endpoints.LogSource.ENTRIES == "/api/v2/log/{source}/{type}"
    assert endpoints.LogSource.RAW == "/api/v2/log/{source}/{type}/raw"
    assert endpoints.LogSource.VIRUS_ARCHIVE == "/api/v2/log/{source}/virus/archive"
    assert endpoints.LogSearch.ABORT == "/api/v2/log/search/abort/{session_id}"
    assert endpoints.LogSearch.STATUS == "/api/v2/log/search/status/{session_id}"
    assert _spec_metadata.DIRECTORY_METHODS[endpoints.LogSource.ARCHIVE_DOWNLOAD] == "GET"
    assert _spec_metadata.DIRECTORY_METHODS[endpoints.LogSearch.STATUS] == "GET"
    assert _spec_metadata.DIRECTORY_METHODS[endpoints.LogSearch.ABORT] == "POST"
    assert "Configuration API (CMDB)" in (endpoints.CmdbFirewall.__doc__ or "")
    assert "Monitor API" in (endpoints.MonitorSystem.__doc__ or "")
    assert "Service API" in (endpoints.ServiceSniffer.__doc__ or "")
    assert "Log API" in (endpoints.LogSource.__doc__ or "")
    assert "Log API" in (endpoints.LogSearch.__doc__ or "")


def test_endpoint_exports_are_declared_and_reexported() -> None:
    declared_classes = {
        name
        for name, value in vars(endpoints).items()
        if isinstance(value, type) and issubclass(value, StrEnum) and value.__module__ == endpoints.__name__
    }

    assert set(endpoints.__all__) == declared_classes
    assert set(endpoints.__all__).issubset(fortios_api.__all__)
    assert all(getattr(fortios_api, name) is getattr(endpoints, name) for name in endpoints.__all__)


def test_schema_manifest_records_available_provenance() -> None:
    manifest_path = Path(__file__).resolve().parents[1] / "schema_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["source"] == "FortiGate REST API schema export"
    assert manifest["source_revision"] == f"{manifest['fortios_version']} build {manifest['build']}"
    assert manifest["retrieved_at"] is None
