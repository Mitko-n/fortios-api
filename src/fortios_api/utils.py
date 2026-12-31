"""Character sanitization, validation, and filter escaping helpers for FortiOS."""

from __future__ import annotations

import re
from typing import Final

DEFAULT_MAX_NAME_LENGTH: Final[int] = 79
FORBIDDEN_NAME_CHARS: Final[re.Pattern[str]] = re.compile(r'[\x00-\x1f"\'<>?&\\]+')


def sanitize_object_name(
    name: str,
    *,
    max_length: int = DEFAULT_MAX_NAME_LENGTH,
    replacement: str = "_",
) -> str:
    """Sanitize a FortiOS CMDB object name by replacing forbidden characters and truncating."""
    if max_length <= 0:
        raise ValueError("max_length must be positive.")
    cleaned = FORBIDDEN_NAME_CHARS.sub(replacement, name.strip())
    if replacement:
        cleaned = re.sub(rf"{re.escape(replacement)}+", replacement, cleaned).strip(replacement)
    if not cleaned:
        raise ValueError("Sanitized object name is empty.")
    return cleaned[:max_length]


def validate_object_name(name: str, *, max_length: int = DEFAULT_MAX_NAME_LENGTH) -> str:
    """Validate that a FortiOS CMDB object name has no forbidden characters or invalid length."""
    if max_length <= 0:
        raise ValueError("max_length must be positive.")
    if not name or name != name.strip() or FORBIDDEN_NAME_CHARS.search(name):
        raise ValueError(f"Invalid FortiOS object name: {name!r}")
    if len(name) > max_length:
        raise ValueError(f"Object name exceeds {max_length} characters ({len(name)}): {name!r}")
    return name


def escape_filter_value(value: str) -> str:
    """Escape literal `\\` and `.` characters for FortiOS `filter=` patterns."""
    return value.replace("\\", "\\\\").replace(".", "\\.")


__all__ = [
    "DEFAULT_MAX_NAME_LENGTH",
    "FORBIDDEN_NAME_CHARS",
    "escape_filter_value",
    "sanitize_object_name",
    "validate_object_name",
]
