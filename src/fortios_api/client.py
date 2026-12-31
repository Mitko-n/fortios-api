"""Core synchronous FortiOS (FortiGate) REST API v2 client using declarative StrEnum endpoints."""

from __future__ import annotations

import configparser
import contextlib
import logging
import os
import re
import ssl
import tempfile
from collections.abc import Callable, Mapping, Sequence
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from os import PathLike
from pathlib import Path
from types import TracebackType
from typing import Any, Final, Self, overload, override
from urllib.parse import quote, urlparse

import httpx
from httpx_retries import Retry, RetryTransport

from ._spec_metadata import DIRECTORY_METHODS
from .exceptions import FortiGateApiError, FortiGateConnectionError, FortiGateTimeoutError, raise_for_status

logger = logging.getLogger(__name__)

type ClientEventHooks = Mapping[str, Sequence[Callable[..., Any]]]

DEFAULT_PORT: Final[int] = 443
DEFAULT_VERIFY_SSL: Final[bool] = False
DEFAULT_TIMEOUT: Final[float] = 30.0
DEFAULT_MAX_RETRIES: Final[int] = 5
# Omit 500 because FortiOS returns HTTP 500 for deterministic CLI validation errors (e.g. -651).
RETRY_STATUSES: Final[tuple[int, ...]] = (429, 502, 503, 504)
DEFAULT_TRANSACTION_TIMEOUT: Final[int] = 60
CMDB_ROOT_PATH: Final[str] = "/api/v2/cmdb"
_DOWNLOAD_CHUNK_SIZE: Final[int] = 65536
_PLACEHOLDER_RE: Final[re.Pattern[str]] = re.compile(r"\{([^}/]+)\}")
_COLON_PLACEHOLDER_RE: Final[re.Pattern[str]] = re.compile(r"(?<=/)[:]([A-Za-z_][A-Za-z0-9_]*)")

type PathId = str | int | Mapping[str, Any] | Sequence[str | int] | None


class _LoggingRetry(Retry):
    """Retry policy that emits structured debug records for each retry attempt."""

    @override
    def sleep(self, response: httpx.Response | Exception) -> None:
        try:
            request = getattr(response, "request", None)
        except RuntimeError:
            request = None
        extra: dict[str, Any] = {"fortios_retry_attempt": self.attempts_made}
        if request is not None:
            extra["fortios_retry_method"] = request.method
            extra["fortios_retry_url"] = str(request.url)
        if isinstance(response, httpx.Response):
            extra["fortios_retry_status_code"] = response.status_code
        else:
            extra["fortios_retry_error"] = type(response).__name__
        logger.debug("Retrying FortiOS request", extra=extra)
        super().sleep(response)


def resolve_path(endpoint: str, resource_id: PathId = None) -> str:
    """Substitute `{placeholder}` or `:placeholder` segments in an endpoint path or append an mkey ID."""
    endpoint = _COLON_PLACEHOLDER_RE.sub(r"{\1}", endpoint)
    placeholders = _PLACEHOLDER_RE.findall(endpoint)

    if resource_id is None or resource_id == "":
        if placeholders:
            raise ValueError(f"Missing path parameter(s) {placeholders} for endpoint '{endpoint}'")
        return endpoint

    if isinstance(resource_id, Mapping):
        missing = [name for name in placeholders if name not in resource_id]
        if missing:
            raise ValueError(f"Missing path parameter(s) {missing} for endpoint '{endpoint}'")
        return _PLACEHOLDER_RE.sub(lambda m: quote(str(resource_id[m.group(1)]), safe=""), endpoint)

    if isinstance(resource_id, Sequence) and not isinstance(resource_id, (str, bytes, bytearray)):
        if not resource_id:
            if placeholders:
                raise ValueError(f"Missing path parameter(s) {placeholders} for endpoint '{endpoint}'")
            return endpoint
        if placeholders:
            if len(resource_id) != len(placeholders):
                raise ValueError(
                    f"Expected {len(placeholders)} path parameter(s) for '{endpoint}', got {len(resource_id)}"
                )
            values = iter(quote(str(v), safe="") for v in resource_id)
            return _PLACEHOLDER_RE.sub(lambda _m: next(values), endpoint)
        joined = "/".join(quote(str(v), safe="") for v in resource_id)
        return f"{endpoint.rstrip('/')}/{joined}"

    encoded = quote(str(resource_id), safe="")
    if placeholders:
        if len(placeholders) != 1:
            raise ValueError(f"Endpoint '{endpoint}' requires {len(placeholders)} path parameters: {placeholders}")
        return _PLACEHOLDER_RE.sub(encoded, endpoint)

    return f"{endpoint.rstrip('/')}/{encoded}"


def _parse_verify_ssl(value: str | None) -> bool | str:
    """Parse INI verify_ssl value as bool or CA bundle file path."""
    if value is None:
        return DEFAULT_VERIFY_SSL
    cleaned = value.strip()
    if not cleaned:
        return DEFAULT_VERIFY_SSL
    lowered = cleaned.lower()
    if lowered in {"true", "1", "yes"}:
        return True
    if lowered in {"false", "0", "no"}:
        return False
    return cleaned


def _resolve_ssl_verify(value: bool | str | ssl.SSLContext) -> bool | ssl.SSLContext:
    """Convert CA bundle file paths to an SSLContext to avoid httpx deprecation warnings."""
    if isinstance(value, str):
        return ssl.create_default_context(cafile=value)
    return value


def _normalize_event_hooks(
    event_hooks: ClientEventHooks | None,
) -> dict[str, list[Callable[..., Any]]] | None:
    """Copy HTTPX event hooks and reject unsupported event names."""
    if event_hooks is None:
        return None
    unknown_events = set(event_hooks) - {"request", "response"}
    if unknown_events:
        raise ValueError(f"Unsupported HTTP event hook(s): {sorted(unknown_events)}")
    return {event: list(hooks) for event, hooks in event_hooks.items()}


def _parse_retry_after(value: str | None) -> float | None:
    """Parse a numeric or RFC 9110 HTTP-date Retry-After header into non-negative seconds."""
    if not value:
        return None
    stripped = value.strip()
    if not stripped:
        return None
    try:
        return max(0.0, float(stripped))
    except ValueError:
        pass
    try:
        dt = parsedate_to_datetime(stripped)
    except (TypeError, ValueError):
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return max(0.0, (dt - datetime.now(UTC)).total_seconds())


def _strip_ini_quotes(value: str | None) -> str | None:
    """Strip optional matching surrounding quotes from an INI value."""
    if value is None:
        return None
    stripped = value.strip()
    if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ("'", '"'):
        return stripped[1:-1]
    return stripped


def _normalize_base_url(host: str, port: int = DEFAULT_PORT) -> str:
    """Build the FortiGate base URL without a trailing `/api/v2` suffix."""
    cleaned = host.strip().rstrip("/")
    if not cleaned:
        raise ValueError("'host' must not be empty.")
    if not cleaned.startswith(("http://", "https://")):
        cleaned = f"https://{cleaned}"

    parsed = urlparse(cleaned)
    if parsed.port is None and port != DEFAULT_PORT:
        cleaned = f"{parsed.scheme}://{parsed.hostname}:{port}{parsed.path}".rstrip("/")

    return cleaned.removesuffix("/api/v2")


def _load_ini_credentials(
    config_path: str | PathLike[str],
    profile: str,
) -> dict[str, Any]:
    """Load FortiGate connection settings from an INI profile."""
    resolved_path = Path(config_path).expanduser()
    if not resolved_path.is_file():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    parser = configparser.ConfigParser()
    parser.read(resolved_path, encoding="utf-8")
    if profile not in parser or (profile == "DEFAULT" and not parser.defaults()):
        raise ValueError(f"Profile '{profile}' not found in {config_path}")

    section = parser[profile]
    raw_port = _strip_ini_quotes(section.get("port"))
    raw_timeout = _strip_ini_quotes(section.get("timeout"))
    raw_max_retries = _strip_ini_quotes(section.get("max_retries"))
    raw_verify = _strip_ini_quotes(section.get("verify_ssl"))

    return {
        "host": _strip_ini_quotes(section.get("host") or section.get("base_url")),
        "token": _strip_ini_quotes(section.get("token") or section.get("api_token") or section.get("auth_token")),
        "port": int(raw_port) if raw_port else None,
        "vdom": _strip_ini_quotes(section.get("vdom")),
        "verify_ssl": _parse_verify_ssl(raw_verify) if raw_verify is not None else None,
        "timeout": float(raw_timeout) if raw_timeout else None,
        "max_retries": int(raw_max_retries) if raw_max_retries else None,
    }


def _clean_params(params: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """Remove None values from query parameters."""
    if not params:
        return None
    cleaned = {k: v for k, v in params.items() if v is not None}
    return cleaned or None


def _merge_get_params(
    params: Mapping[str, Any] | None,
    *,
    filters: str | Sequence[str] | None,
    sort: str | Sequence[str] | None,
    start: int | None,
    count: int | None,
    fields: str | Sequence[str] | None,
) -> dict[str, Any] | None:
    """Build query parameters for `get()` supporting repeated filter/sort keys."""
    merged: dict[str, Any] = dict(params) if params else {}
    if filters is not None:
        merged["filter"] = filters if isinstance(filters, str) else list(filters)
    if sort is not None:
        merged["sort"] = sort if isinstance(sort, str) else list(sort)
    if start is not None:
        merged["start"] = start
    if count is not None:
        merged["count"] = count
    if fields is not None:
        merged["format"] = fields if isinstance(fields, str) else "|".join(fields)
    return merged or None


class FortiGateClient:
    """Unified FortiOS (FortiGate) REST API v2 client accepting `StrEnum` endpoints."""

    def __init__(
        self,
        host: str | None = None,
        token: str | None = None,
        *,
        port: int | None = None,
        vdom: str | None = None,
        config_path: str | PathLike[str] | None = None,
        profile: str = "fortios",
        timeout: float | None = None,
        max_retries: int | None = None,
        verify_ssl: bool | str | ssl.SSLContext | None = None,
        transport: httpx.BaseTransport | None = None,
        event_hooks: ClientEventHooks | None = None,
    ) -> None:
        ini: dict[str, Any] = {}
        if config_path is not None:
            ini = _load_ini_credentials(config_path, profile)

        effective_host = host or ini.get("host")
        effective_token = token or ini.get("token")
        effective_port = port if port is not None else (ini.get("port") or DEFAULT_PORT)
        effective_vdom = vdom if vdom is not None else ini.get("vdom")
        effective_timeout = timeout if timeout is not None else (ini.get("timeout") or DEFAULT_TIMEOUT)
        effective_max_retries = (
            max_retries
            if max_retries is not None
            else (ini["max_retries"] if ini.get("max_retries") is not None else DEFAULT_MAX_RETRIES)
        )
        if effective_max_retries < 0:
            raise ValueError("max_retries must be non-negative")
        effective_verify: bool | str | ssl.SSLContext = (
            verify_ssl
            if verify_ssl is not None
            else (ini["verify_ssl"] if ini.get("verify_ssl") is not None else DEFAULT_VERIFY_SSL)
        )

        if not effective_host:
            raise ValueError("'host' must be provided explicitly or via config file.")
        if not effective_token:
            raise ValueError("'token' must be provided explicitly or via config file.")

        self.profile = profile
        self.vdom = effective_vdom
        self.base_url = _normalize_base_url(effective_host, port=effective_port)
        self.max_retries = effective_max_retries
        if effective_verify is False and transport is None:
            logger.warning(
                "TLS certificate verification is disabled for the FortiOS client; enable verify_ssl or provide a trusted CA bundle for production."
            )

        retry = _LoggingRetry(
            total=effective_max_retries,
            allowed_methods=frozenset({"HEAD", "GET", "OPTIONS", "TRACE"}),
            status_forcelist=RETRY_STATUSES,
            backoff_factor=0.5,
            backoff_jitter=1.0,
            max_backoff_wait=120.0,
            respect_retry_after_header=True,
        )
        transport_to_retry = (
            transport if transport is not None else httpx.HTTPTransport(verify=_resolve_ssl_verify(effective_verify))
        )
        effective_transport = RetryTransport(
            transport=transport_to_retry,
            retry=retry,
        )
        self._client = httpx.Client(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {effective_token}",
                "Accept": "application/json",
            },
            timeout=effective_timeout,
            transport=effective_transport,
            event_hooks=_normalize_event_hooks(event_hooks),
        )

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.close()

    def request(
        self,
        method: str,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        transaction_id: int | str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        files: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Execute an HTTP request against a FortiOS endpoint and return parsed JSON or text."""
        path = resolve_path(str(endpoint), resource_id=resource_id)
        merged_params = _clean_params(params) or {}
        effective_vdom = vdom if vdom is not None else self.vdom
        if effective_vdom and "vdom" not in merged_params:
            merged_params["vdom"] = effective_vdom

        merged_headers = httpx.Headers(headers)
        if transaction_id is not None and "X-TRANSACTION-ID" not in merged_headers:
            merged_headers["X-TRANSACTION-ID"] = str(transaction_id)

        try:
            response = self._client.request(
                method.upper(),
                path,
                params=merged_params or None,
                json=json,
                data=data,
                files=files,
                headers=merged_headers or None,
            )
        except httpx.TimeoutException as exc:
            raise FortiGateTimeoutError(f"Request timed out: {exc}", request_url=path) from exc
        except httpx.HTTPError as exc:
            raise FortiGateConnectionError(f"HTTP connection error: {exc}", request_url=path) from exc

        retry_after = _parse_retry_after(response.headers.get("Retry-After"))
        if response.status_code == 204 or not response.content:
            raise_for_status(response.status_code, request_url=str(response.url), retry_after=retry_after)
            return None

        try:
            payload = response.json()
        except ValueError:
            payload = response.text

        raise_for_status(
            response.status_code,
            response_body=payload,
            request_url=str(response.url),
            retry_after=retry_after,
        )
        return payload

    @overload
    def download(
        self,
        endpoint: str,
        *,
        output_path: None = None,
        method: str | None = None,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
    ) -> bytes: ...

    @overload
    def download(
        self,
        endpoint: str,
        *,
        output_path: str | PathLike[str],
        method: str | None = None,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
    ) -> Path: ...

    def download(
        self,
        endpoint: str,
        *,
        output_path: str | PathLike[str] | None = None,
        method: str | None = None,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
    ) -> bytes | Path:
        """Download binary/file content from a FortiOS endpoint as raw bytes or stream it to disk."""
        endpoint_str = str(endpoint)
        path = resolve_path(endpoint_str, resource_id=resource_id)
        http_method = (method or DIRECTORY_METHODS.get(endpoint_str, "GET")).upper()
        merged_params = _clean_params(params) or {}
        effective_vdom = vdom if vdom is not None else self.vdom
        if effective_vdom and "vdom" not in merged_params:
            merged_params["vdom"] = effective_vdom

        def _raise_download_error(resp: httpx.Response) -> None:
            retry_after = _parse_retry_after(resp.headers.get("Retry-After"))
            try:
                err_payload: Any = resp.json()
            except ValueError:
                err_payload = resp.text
            raise_for_status(
                resp.status_code,
                response_body=err_payload,
                request_url=str(resp.url),
                retry_after=retry_after,
            )

        try:
            if output_path is None:
                response = self._client.request(
                    http_method,
                    path,
                    params=merged_params or None,
                    json=json,
                )
                if response.status_code >= 400:
                    _raise_download_error(response)
                return response.content

            dest = Path(output_path)
            tmp_path: Path | None = None
            with self._client.stream(
                http_method,
                path,
                params=merged_params or None,
                json=json,
            ) as response:
                if response.status_code >= 400:
                    response.read()
                    _raise_download_error(response)
                dest.parent.mkdir(parents=True, exist_ok=True)
                try:
                    with tempfile.NamedTemporaryFile(
                        mode="wb",
                        dir=dest.parent,
                        prefix=f".{dest.name}.",
                        suffix=".part",
                        delete=False,
                    ) as fh:
                        tmp_path = Path(fh.name)
                        for chunk in response.iter_bytes(chunk_size=_DOWNLOAD_CHUNK_SIZE):
                            fh.write(chunk)
                    os.replace(tmp_path, dest)
                    tmp_path = None
                finally:
                    if tmp_path is not None:
                        with contextlib.suppress(OSError):
                            tmp_path.unlink(missing_ok=True)
            return dest
        except httpx.TimeoutException as exc:
            raise FortiGateTimeoutError(f"Request timed out: {exc}", request_url=path) from exc
        except httpx.HTTPError as exc:
            raise FortiGateConnectionError(f"HTTP connection error: {exc}", request_url=path) from exc

    def get(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        filters: str | Sequence[str] | None = None,
        sort: str | Sequence[str] | None = None,
        start: int | None = None,
        count: int | None = None,
        fields: str | Sequence[str] | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP GET request with optional FortiOS filter, sort, paging, and field projection."""
        merged = _merge_get_params(
            params,
            filters=filters,
            sort=sort,
            start=start,
            count=count,
            fields=fields,
        )
        return self.request("GET", endpoint, resource_id=resource_id, vdom=vdom, params=merged, headers=headers)

    def post(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        transaction_id: int | str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        files: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP POST request."""
        return self.request(
            "POST",
            endpoint,
            resource_id=resource_id,
            vdom=vdom,
            transaction_id=transaction_id,
            params=params,
            json=json,
            data=data,
            files=files,
            headers=headers,
        )

    def put(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        transaction_id: int | str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP PUT request."""
        return self.request(
            "PUT",
            endpoint,
            resource_id=resource_id,
            vdom=vdom,
            transaction_id=transaction_id,
            params=params,
            json=json,
            data=data,
            headers=headers,
        )

    def delete(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        transaction_id: int | str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP DELETE request."""
        return self.request(
            "DELETE",
            endpoint,
            resource_id=resource_id,
            vdom=vdom,
            transaction_id=transaction_id,
            params=params,
            json=json,
            headers=headers,
        )

    def schema(self, endpoint: str, *, vdom: str | None = None) -> Any:
        """Fetch the FortiOS JSON schema for an endpoint using `?action=schema`."""
        return self.get(endpoint, vdom=vdom, params={"action": "schema"})

    def move(
        self,
        endpoint: str,
        resource_id: PathId,
        *,
        before: str | int | None = None,
        after: str | int | None = None,
        vdom: str | None = None,
        transaction_id: int | str | None = None,
    ) -> Any:
        """Reorder an item in an ordered CMDB table (e.g., firewall policy) relative to another key."""
        if (before is None) == (after is None):
            raise ValueError("Specify exactly one of 'before' or 'after'.")
        params: dict[str, Any] = {"action": "move"}
        if before is not None:
            params["before"] = before
        else:
            params["after"] = after
        return self.put(endpoint, resource_id=resource_id, vdom=vdom, transaction_id=transaction_id, params=params)

    def transaction_start(
        self,
        timeout: int = DEFAULT_TRANSACTION_TIMEOUT,
        *,
        vdom: str | None = None,
    ) -> int:
        """Start a CMDB batch transaction and return its `transaction-id`."""
        if timeout <= 0:
            raise ValueError("Transaction timeout must be positive.")
        response = self.post(
            CMDB_ROOT_PATH,
            vdom=vdom,
            params={"action": "transaction-start"},
            json={"timeout": timeout},
        )
        results = response.get("results") if isinstance(response, dict) else None
        tx_id = results.get("transaction-id") if isinstance(results, dict) else None
        if tx_id is None:
            raise FortiGateApiError("Missing 'transaction-id' in transaction-start response.", response_body=response)
        return int(tx_id)

    def transaction_list(self, *, vdom: str | None = None) -> Any:
        """List all active CMDB batch transactions."""
        return self.get(CMDB_ROOT_PATH, vdom=vdom, params={"action": "transaction-list"})

    def transaction_show(self, transaction_id: int | str, *, vdom: str | None = None) -> Any:
        """Return uncommitted staged CLI commands for `transaction_id` (FortiOS 7.4.1+)."""
        return self.get(
            CMDB_ROOT_PATH,
            vdom=vdom,
            headers={"X-TRANSACTION-ID": str(transaction_id)},
            params={"action": "transaction-show", "transaction-id": transaction_id},
        )

    def transaction_commit(self, transaction_id: int | str, *, vdom: str | None = None) -> Any:
        """Commit a CMDB batch transaction."""
        return self.post(
            CMDB_ROOT_PATH,
            vdom=vdom,
            transaction_id=transaction_id,
            params={"action": "transaction-commit"},
            json={"transaction-id": int(transaction_id)},
        )

    def transaction_abort(self, transaction_id: int | str, *, vdom: str | None = None) -> Any:
        """Abort a CMDB batch transaction and discard staged changes."""
        return self.post(
            CMDB_ROOT_PATH,
            vdom=vdom,
            transaction_id=transaction_id,
            params={"action": "transaction-abort"},
            json={"transaction-id": int(transaction_id)},
        )

    def transaction(
        self,
        timeout: int = DEFAULT_TRANSACTION_TIMEOUT,
        *,
        vdom: str | None = None,
        auto_commit: bool = True,
    ) -> FortiGateTransaction:
        """Create a context-managed CMDB batch transaction."""
        return FortiGateTransaction(self, timeout=timeout, vdom=vdom, auto_commit=auto_commit)

    def test_connection(self) -> Any:
        """Verify connectivity and authentication via `/api/v2/monitor/system/status`."""
        return self.get("/api/v2/monitor/system/status")


class FortiGateTransaction:
    """Context manager for FortiOS CMDB batch transactions (auto-commit or rollback on error)."""

    def __init__(
        self,
        client: FortiGateClient,
        *,
        timeout: int = DEFAULT_TRANSACTION_TIMEOUT,
        vdom: str | None = None,
        auto_commit: bool = True,
    ) -> None:
        self._client = client
        self.timeout = timeout
        self.vdom = vdom
        self.auto_commit = auto_commit
        self.transaction_id: int | None = None
        self._closed = False

    def __enter__(self) -> Self:
        self.transaction_id = self._client.transaction_start(timeout=self.timeout, vdom=self.vdom)
        self._closed = False
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        if self._closed or self.transaction_id is None:
            return
        if exc_type is not None or not self.auto_commit:
            try:
                self.abort()
            except FortiGateApiError as exc:
                logger.warning("Failed to abort FortiGate transaction %s: %s", self.transaction_id, exc)
            return
        try:
            self.commit()
        except FortiGateApiError:
            try:
                self.abort()
            except FortiGateApiError as exc:
                logger.warning(
                    "Failed to abort FortiGate transaction %s after commit failure: %s", self.transaction_id, exc
                )
            raise

    def _require_open(self) -> int:
        if self._closed or self.transaction_id is None:
            raise RuntimeError("FortiGateTransaction is not active.")
        return self.transaction_id

    def request(
        self,
        method: str,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        files: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Execute a request scoped to this batch transaction."""
        tx_id = self._require_open()
        return self._client.request(
            method,
            endpoint,
            resource_id=resource_id,
            vdom=vdom if vdom is not None else self.vdom,
            transaction_id=tx_id,
            params=params,
            json=json,
            data=data,
            files=files,
            headers=headers,
        )

    def get(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        filters: str | Sequence[str] | None = None,
        sort: str | Sequence[str] | None = None,
        start: int | None = None,
        count: int | None = None,
        fields: str | Sequence[str] | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send a GET request scoped to this batch transaction."""
        merged = _merge_get_params(params, filters=filters, sort=sort, start=start, count=count, fields=fields)
        return self.request("GET", endpoint, resource_id=resource_id, vdom=vdom, params=merged, headers=headers)

    def post(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        files: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send a POST request scoped to this batch transaction."""
        return self.request(
            "POST",
            endpoint,
            resource_id=resource_id,
            vdom=vdom,
            params=params,
            json=json,
            data=data,
            files=files,
            headers=headers,
        )

    def put(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send a PUT request scoped to this batch transaction."""
        return self.request(
            "PUT",
            endpoint,
            resource_id=resource_id,
            vdom=vdom,
            params=params,
            json=json,
            data=data,
            headers=headers,
        )

    def delete(
        self,
        endpoint: str,
        *,
        resource_id: PathId = None,
        vdom: str | None = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send a DELETE request scoped to this batch transaction."""
        return self.request(
            "DELETE",
            endpoint,
            resource_id=resource_id,
            vdom=vdom,
            params=params,
            json=json,
            headers=headers,
        )

    def move(
        self,
        endpoint: str,
        resource_id: PathId,
        *,
        before: str | int | None = None,
        after: str | int | None = None,
        vdom: str | None = None,
    ) -> Any:
        """Reorder an item in an ordered CMDB table within this transaction."""
        tx_id = self._require_open()
        return self._client.move(
            endpoint,
            resource_id=resource_id,
            before=before,
            after=after,
            vdom=vdom if vdom is not None else self.vdom,
            transaction_id=tx_id,
        )

    def show(self) -> Any:
        """Preview staged CLI commands for this transaction (FortiOS 7.4.1+)."""
        tx_id = self._require_open()
        return self._client.transaction_show(tx_id, vdom=self.vdom)

    def commit(self) -> Any:
        """Commit this transaction and close it."""
        tx_id = self._require_open()
        result = self._client.transaction_commit(tx_id, vdom=self.vdom)
        self._closed = True
        return result

    def abort(self) -> Any:
        """Abort this transaction and close it."""
        tx_id = self._require_open()
        result = self._client.transaction_abort(tx_id, vdom=self.vdom)
        self._closed = True
        return result


__all__ = [
    "CMDB_ROOT_PATH",
    "DEFAULT_MAX_RETRIES",
    "DEFAULT_PORT",
    "DEFAULT_TIMEOUT",
    "DEFAULT_TRANSACTION_TIMEOUT",
    "DEFAULT_VERIFY_SSL",
    "RETRY_STATUSES",
    "FortiGateClient",
    "FortiGateTransaction",
    "PathId",
    "resolve_path",
]
