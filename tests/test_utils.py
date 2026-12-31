"""Unit tests for FortiOS character sanitization, validation, and filter escaping."""

from __future__ import annotations

import pytest

from fortios_api import escape_filter_value, sanitize_object_name, validate_object_name


def test_sanitize_object_name() -> None:
    assert sanitize_object_name("  Web Server 01  ") == "Web Server 01"
    assert sanitize_object_name('host<"test">&?') == "host_test"
    assert sanitize_object_name("TEST_WEB_POLICY / 24", max_length=35) == "TEST_WEB_POLICY / 24"
    assert sanitize_object_name("a" * 50, max_length=35) == "a" * 35
    with pytest.raises(ValueError):
        sanitize_object_name('""??&&')


def test_validate_object_name() -> None:
    assert validate_object_name("TEST_WEB_POLICY / 24", max_length=35) == "TEST_WEB_POLICY / 24"
    with pytest.raises(ValueError):
        validate_object_name(" leading_space")
    with pytest.raises(ValueError):
        validate_object_name('bad"quote')
    with pytest.raises(ValueError):
        validate_object_name("bad&amp")
    with pytest.raises(ValueError):
        validate_object_name("x" * 36, max_length=35)


def test_escape_filter_value() -> None:
    assert escape_filter_value("192.168.1.") == r"192\.168\.1\."
    assert escape_filter_value(r"corp\admin.1") == r"corp\\admin\.1"
