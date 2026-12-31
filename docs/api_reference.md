# FortiOS API (`fortios-api`) — API Reference <a id="top"></a>

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![FortiOS v8.0.2](https://img.shields.io/badge/FortiOS-v8.0.2%20(build%20251)-red.svg)](#)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)

Complete technical reference for `FortiGateClient`, `FortiGateTransaction`, configuration loading, path resolution, query refinement, and the exception hierarchy.

**Docs:** [Hub](./README.md) • [Getting Started](./getting_started.md) • **API Reference** • [Architecture](./architecture.md) • [Endpoints Reference](./endpoints_reference.md)

> **FortiOS Version Compatibility:** Endpoint enums and metadata are generated from **FortiOS `v8.0.2` (build `251`)** `?action=schema` snapshots (excluded from version control). Query refinement (`sort`, Monitor `filter`/`start`/`count`/`format`) requires **FortiOS 6.4.2+**, batch transactions require **FortiOS 6.4.0+**, and `transaction-show` requires **FortiOS 7.4.1+**.

---

## Quick Navigation <a id="quick-navigation"></a>

| Category | Method / Topic | Description | Link |
| --- | --- | --- | --- |
| **Lifecycle** | **Client Initialization** | Direct args, `config.ini` profiles, SSL, retries, context manager | [Jump to Client Init](#client-initialization) |
| **Families** | **API Family Method Compatibility** | Supported client methods & responses across Configuration (CMDB), Monitor, Log, and Service | [Jump to Compatibility](#api-family-method-compatibility) |
| **Read** | **`client.get()`** | List CMDB tables, fetch by `mkey`, query monitor/log/service endpoints ([Output Format](#output--response-format) • [Pagination](#pagination-management)) | [Jump to get()](#1-get) |
| **Create** | **`client.post()`** | Create CMDB objects or invoke monitor/service actions | [Jump to post()](#2-post) |
| **Update** | **`client.put()`** | Update CMDB objects or singletons | [Jump to put()](#3-put) |
| **Delete** | **`client.delete()`** | Delete CMDB objects by `mkey` | [Jump to delete()](#4-delete) |
| **Download** | **`client.download()`** | Download binary/file payloads as `bytes` or stream to disk | [Jump to download()](#4b-download) |
| **Schema** | **`client.schema()`** | Inspect FortiOS `?action=schema` definition | [Jump to schema()](#5-schema) |
| **Reorder** | **`client.move()`** | Reorder ordered CMDB tables (`before` / `after`) | [Jump to move()](#6-move) |
| **Transactions** | **`client.transaction()`** | CMDB batch transactions (`start`, `show`, `commit`, `abort`) | [Jump to Transactions](#7-batch-transactions) |
| **Health** | **`client.test_connection()`** | Verify auth & connectivity via `/api/v2/monitor/system/status` | [Jump to test_connection()](#8-test_connection) |
| **Low-Level** | **`client.request()`** | Raw HTTP invocation with `PathId`, `vdom`, and `transaction_id` | [Jump to request()](#9-request) |
| **Sanitization** | **Character & Filter Helpers** | `sanitize_object_name()`, `validate_object_name()`, `escape_filter_value()` | [Jump to Helpers](#character-helpers) |
| **Exceptions** | **Exception Hierarchy** | HTTP status mappings, `cli_error` extraction, network errors | [Jump to Exceptions](#exception-hierarchy) |

---

<a id="client-initialization"></a>
## Client Initialization & Lifecycle

### Explicit Credentials

```python
from fortios_api import FortiGateClient

client = FortiGateClient(
    host="192.0.2.99",
    token="your-api-token",
    port=443,
    vdom="root",
    verify_ssl=False,
    timeout=30.0,
)
```

### INI Configuration Profile (Recommended)

```python
from fortios_api import FortiGateClient

with FortiGateClient(config_path=".credentials/config.ini", profile="DEFAULT") as client:
    policies = client.get(CmdbFirewall.POLICY)
```

Supported INI keys per section: `host` (or `base_url`), `token` (or `api_token` / `auth_token`), `port`, `vdom`, `verify_ssl` (`true`/`false`/CA path), `timeout`, and `max_retries`. Explicit constructor arguments always override INI values.

### Constructor Parameters

| Parameter | Type | Default | Description |
| --- | --- | :---: | --- |
| `host` | `str \| None` | `None` | Firewall IP or FQDN (protocol optional; defaults to `https://`). Required if not in INI. |
| `token` | `str \| None` | `None` | FortiOS REST API Bearer token. Required if not in INI. |
| `port` | `int \| None` | `443` | HTTPS management port. Appended to URL when non-443 and not already in `host`. |
| `vdom` | `str \| None` | `None` | Default Virtual Domain (`?vdom=...`) applied to requests unless overridden per call. |
| `config_path` | `str \| PathLike \| None` | `None` | Path to `.credentials/config.ini`. |
| `profile` | `str` | `"DEFAULT"` | INI section name to load. |
| `timeout` | `float \| None` | `30.0` | Request timeout in seconds. |
| `max_retries` | `int \| None` | `5` | Number of retries after the initial request for safe methods on `429, 502, 503, 504` or transient transport failures (or INI `max_retries` when omitted); `0` disables retries. |
| `verify_ssl` | `bool \| str \| ssl.SSLContext \| None` | `False` | SSL verification (`True`, `False`, CA bundle path, or `ssl.SSLContext`). The default transport logs a warning when verification is disabled. |
| `transport` | `httpx.BaseTransport \| None` | `None` | Optional custom transport (e.g. `httpx.MockTransport` for tests). |
| `event_hooks` | `Mapping[str, Sequence[Callable[..., Any]]] \| None` | `None` | Optional HTTPX `request` and `response` hooks. Hooks may see the authorization header and response data; avoid logging credentials or sensitive bodies. |

The client wraps both its default HTTP transport and a supplied custom transport in the retry transport. Only `GET`, `HEAD`, `OPTIONS`, and `TRACE` are retried; mutations are not retried automatically. Safe methods retry `429`, `502`, `503`, and `504` plus transient transport failures; HTTP `500` is intentionally excluded because FortiOS uses it for deterministic configuration validation errors. Backoff uses `backoff_factor=0.5`, full jitter (`backoff_jitter=1.0`), and a 120-second cap; valid `Retry-After` values are honored. Retry attempts are emitted as DEBUG records from `fortios_api.client` with `fortios_retry_attempt`, `fortios_retry_method`, `fortios_retry_url`, and status/error fields. Enable that logger at DEBUG to inspect retries. To use a proxy or custom CA bundle, configure them on an `httpx.HTTPTransport` and pass it via `transport=`.

For VDOM routing, the precedence is **explicit `params["vdom"]` > per-call `vdom=` > client default `vdom`**. For transaction routing, an explicitly supplied `X-TRANSACTION-ID` header wins over `transaction_id=`; header names are matched case-insensitively.

For safe request/response logging without touching `client._client`, pass `event_hooks=` with `request` and/or `response` callables (track timing via `request.extensions["start_time"]` and log `url.path`, never `Authorization` headers or bodies). See [examples/event_hooks_audit.ipynb](../examples/event_hooks_audit.ipynb) and [examples/scripts/event_hooks_audit.py](../examples/scripts/event_hooks_audit.py).

---

<a id="api-family-method-compatibility"></a>
## API Family Method Compatibility

`FortiGateClient` exposes one unified HTTP interface across all four FortiOS API families, but not every helper applies to every family:

| API Family | `get()` | `post()` | `put()` / `delete()` | `schema()` / `move()` / `transaction()` | Query Refinement & Notes |
| --- | :---: | :---: | :---: | :---: | --- |
| **Configuration (CMDB)** (`Cmdb*`) | Yes | Yes (create) | Yes (update / delete by `mkey`) | Yes (CMDB only) | Full `filters`, `sort`, `start`, `count`, `fields` (6.4.2+); scoped by `vdom`, `global`, `both`, or `global-vdom`. |
| **Monitor** (`Monitor*`) | Yes (live state) | Documented actions only | No | No | `filters`/`sort`/`start`/`count`/`fields` supported where FortiOS 6.4.2+ allows. Check `DIRECTORY_METHODS` / [Endpoints Reference](./endpoints_reference.md) before calling `post()`. |
| **Log** (`LogSource`, `LogSearch`) | Yes (logs, archives, search status) | `LogSearch.ABORT` only | No | No | Use `resource_id=` for `{source}`, `{type}`, and `{session_id}`. Pass log query parameters (`rows`, `start`, `filter`) via `params=` / `filters=`. |
| **Service** (`Service*`) | Yes (reports, status, queries) | `ServiceSniffer` (`start`, `stop`, `download`, `delete`) | No | No | Report endpoints return JSON; download endpoints (e.g., `ServiceSniffer.DOWNLOAD`) return binary files — use `client.download()`. |

---

## Core HTTP Methods

<a id="1-get"></a>
### 1. `client.get()`

```python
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
) -> Any
```

- List all firewall policies: `client.get(CmdbFirewall.POLICY)`
- Fetch policy `10`: `client.get(CmdbFirewall.POLICY, resource_id=10)`
- Fetch address with spaces in name: `client.get(CmdbFirewall.ADDRESS, resource_id="LAN Net")` (percent-encoded automatically)
- Query parameterized log endpoint: `client.get(LogSource.RAW, resource_id={"source": "disk", "type": "traffic"})`
- Query log search session status: `client.get(LogSearch.STATUS, resource_id="session-123")`

#### Query Refinement Parameters (`filters`, `sort`, `start`, `count`, `fields`)

FortiOS 6.4.2+ applies query refinement parameters in the order **Filtering -> Sorting -> Paging -> Formatting** (regardless of URL parameter order; legacy Monitor endpoints that supported `start`/`count` prior to 6.4.2 apply paging before filtering/sorting).

| Parameter | Type | Encoding & Behavior |
| --- | --- | --- |
| `filters` | `str \| Sequence[str] \| None` | Encoded as `?filter=...`. Syntax: `[key][operator][pattern]`. Comma-separate same-key/operator conditions for **OR** (`"schedule==always,schedule==once"`). Pass a sequence for **AND** (`["schedule==always", "action==accept"]` -> `?filter=...&filter=...`). Escape literal `.` as `\\.` and `\\` as `\\\\`. |
| `sort` | `str \| Sequence[str] \| None` | `"[key]"` or `"[key],dsc"` (`asc` default). Pass a sequence for multi-key priority (`["version,dsc", "name,asc"]`). |
| `start` | `int \| None` | 0-based starting index. **Note:** FortiOS returns an error if `start > total_entries`. |
| `count` | `int \| None` | Maximum entries to return. **Note:** FortiOS returns an error if `count > total_entries`. |
| `fields` | `str \| Sequence[str] \| None` | Encoded as `?format=...`. Pipe-delimited fields (`"policyid\|srcintf"` or `["policyid", "srcintf"]`). Monitor endpoints accept `parent.child.value` dot-notation. |

Supported `filters` operators: `==` (exact, case-sensitive), `=*` (exact, case-insensitive), `!=` (not equal, case-sensitive), `!*` (not equal, case-insensitive), `=@` (contains, case-insensitive), `!@` (not contains, case-insensitive), `<=`, `<`, `>=`, `>`.

#### Output / Response Format

`FortiGateClient` returns the parsed JSON `dict` (or `str` for non-JSON responses, or `None` on HTTP `204` / empty body) directly from FortiOS:

- **CMDB `GET` Response**:
  ```json
  {
    "http_method": "GET",
    "results": [
      {"policyid": 1, "name": "Internet Access", "action": "accept"}
    ],
    "vdom": "root",
    "path": "firewall",
    "name": "policy",
    "status": "success",
    "http_status": 200,
    "serial": "FGVM000000000000",
    "version": "v7.6.7",
    "build": 3704,
    "revision": "..."
  }
  ```
  When `fields=` is passed, each item in `results` includes only the requested properties (plus `q_origin_key` where applicable).
- **CMDB `POST` / `PUT` / `DELETE` Response**: Includes `"status": "success"`, `"http_status": 200`, `"mkey"` (the created/modified object key), and `"revision_changed"`.
- **Monitor / Service / Log JSON Responses**: Usually return a JSON `dict` containing `"results"` (a `dict` or `list` depending on the endpoint), `"status"`, `"http_status"`, `"serial"`, `"version"`, and `"build"`.
- **Raw / Non-JSON Responses**: For text endpoints such as `LogSource.RAW`, `FortiGateClient.request()` falls back to `response.text` (`str`) when JSON decoding fails, or returns `None` for HTTP `204` / empty bodies. For binary downloads (`.conf`, `.pcap`, `.pdf`, archives), use `client.download()`.
- **Error Response**: Raises a typed `FortiGateApiError` (for both HTTP 4xx/5xx and HTTP `200` logical error bodies where `status == "error"` or `http_status >= 400`) carrying `status_code`, `request_url`, and `response_body` (which includes FortiOS `"error"` and `"cli_error"` details). `None` query parameter values are automatically stripped before sending.

#### Pagination Management

Unlike APIs that enforce fixed page sizes, **FortiOS returns all matching results in a single response by default** when `start` and `count` are omitted:

- **No Automatic Paging**: `fortios-api` intentionally does **not** inject default `start`/`count` parameters or auto-paginate behind the scenes, because FortiOS returns an **error** whenever `start > total_entries` or `count > total_entries`.
- **Explicit Slicing (`start=`, `count=`)**: Pass `start` (0-based index) and `count` (max entries) to `client.get()` when you want a specific slice (e.g., `client.get(CmdbFirewall.POLICY, start=0, count=10)`).
- **Edge Cases in FortiOS**:
  - `start > total_entries` or `count > total_entries` → **Error** from FortiOS.
  - `start + count > total_entries`, negative `start`/`count`, or `start=0, count=0` → **Returns all entries**.

<a id="2-post"></a>
### 2. `client.post()`

```python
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
) -> Any
```

<a id="3-put"></a>
### 3. `client.put()`

```python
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
) -> Any
```

<a id="4-delete"></a>
### 4. `client.delete()`

```python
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
) -> Any
```

<a id="4b-download"></a>
### 4b. `client.download()`

Downloads binary/file content without UTF-8 decoding (returning raw `bytes`) or streams chunks atomically via a temporary `.part` file into `output_path` (returning `Path`), cleaning up the temp file on failure. HTTP method defaults to `_spec_metadata.DIRECTORY_METHODS.get(endpoint, "GET")`, so `POST` downloads like `MonitorSystem.CONFIG_BACKUP` and `ServiceSniffer.DOWNLOAD` work automatically.

```python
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
) -> bytes | Path
```

```python
backup_path = client.download(
    MonitorSystem.CONFIG_BACKUP,
    json={"scope": "global", "destination": "file"},
    output_path="backups/fgt_backup.conf",
)
pcap_bytes = client.download(ServiceSniffer.DOWNLOAD, json={"mkey": "cap1"})
archive_path = client.download(
    LogSource.ARCHIVE_DOWNLOAD,
    resource_id={"source": "disk", "type": "traffic"},
    params={"mkey": 12345},
    output_path="downloads/archive.pcap",
)
```

See [examples/file_downloads.ipynb](../examples/file_downloads.ipynb) for runnable raw-`bytes`, streaming-to-disk, and error-handling examples.

---

## Convenience Helpers

<a id="5-schema"></a>
### 5. `client.schema()`

Fetches the FortiOS JSON schema (`?action=schema`) for any CMDB or directory endpoint:

```python
policy_schema = client.schema(CmdbFirewall.POLICY)
```

<a id="6-move"></a>
### 6. `client.move()`

Reorders an entry in an ordered CMDB table (such as `CmdbFirewall.POLICY`) using `?action=move`:

```python
client.move(CmdbFirewall.POLICY, resource_id=5, before=1)
# or
client.move(CmdbFirewall.POLICY, resource_id=5, after=2)
```

Exactly one of `before` or `after` must be provided; otherwise `ValueError` is raised.

<a id="7-batch-transactions"></a>
### 7. Batch Transactions (`client.transaction()` & `transaction_*`)

FortiOS 6.4.0+ supports atomic CMDB batch transactions (`tx.show()` requires FortiOS 7.4.1+):

```python
with client.transaction(timeout=60, vdom="root") as tx:
    tx.post(CmdbSystem.INTERFACE, json={"name": "officeNetwork", "vlanid": 10, ...})
    tx.post(CmdbFirewall.POLICY, json={"policyid": 0, "srcintf": [{"name": "officeNetwork"}], ...})
    staged = tx.show()  # preview staged CLI commands
# Commits automatically on clean exit; aborts automatically on any exception.
```

- `client.transaction(timeout=60, *, vdom=None, auto_commit=True) -> FortiGateTransaction`
- `client.transaction_start(timeout=60, *, vdom=None) -> int`
- `client.transaction_list(*, vdom=None)`
- `client.transaction_show(transaction_id, *, vdom=None)`
- `client.transaction_commit(transaction_id, *, vdom=None)`
- `client.transaction_abort(transaction_id, *, vdom=None)`
- `post()`, `put()`, `delete()`, `move()`, and `request()` also accept `transaction_id=` to inject `X-TRANSACTION-ID`.
- If an explicit `X-TRANSACTION-ID` header is supplied alongside `transaction_id=`, the explicit header takes precedence, regardless of header-name casing.
- A failed automatic commit triggers a best-effort abort; the original commit error is re-raised if the abort also fails.

<a id="8-test_connection"></a>
### 8. `client.test_connection()`

Sends `GET /api/v2/monitor/system/status` to verify authentication and reachability.

<a id="9-request"></a>
### 9. `client.request()`

Low-level dispatch method used by `get`, `post`, `put`, and `delete`. Resolves `resource_id` (`PathId`), merges `vdom` into `params`, executes the `httpx` request, parses JSON/text, and calls `raise_for_status()`.

Endpoint classes are re-exported from `fortios_api.endpoints` according to that generated module's explicit `__all__`. Use this as the supported endpoint-class list; regenerate and review it alongside schema changes.

---

<a id="character-helpers"></a>
## Character Sanitization & Filter Escaping

Exported directly from `fortios_api`:

- `sanitize_object_name(name, *, max_length=79, replacement="_") -> str`: Strips leading/trailing whitespace, replaces FortiOS-forbidden characters (`"`, `'`, `<`, `>`, `?`, `&`, `\`, control chars `\x00`–`\x1f`) with `replacement`, and truncates to `max_length`.
- `validate_object_name(name, *, max_length=79) -> str`: Strict validator that raises `ValueError` if `name` has leading/trailing whitespace, forbidden characters, or exceeds `max_length`.
- `escape_filter_value(value) -> str`: Escapes literal `\` (`\\`) and `.` (`\.`) for FortiOS `filter=` query patterns.

---

<a id="exception-hierarchy"></a>
## Exception Hierarchy

All exceptions inherit from `FortiGateApiError` and expose common `status_code`, `response_body`, `request_url`, `error`, and `code` metadata, plus FortiOS-specific `cli_error` and `error_code`. `RateLimitError` additionally exposes `retry_after: float | None` parsed from the `Retry-After` response header.

| Exception | HTTP Status / Condition |
| --- | --- |
| `BadRequestError` | `400` |
| `AuthenticationError` | `401` |
| `AuthorizationError` | `403` |
| `NotFoundError` | `404` |
| `MethodNotAllowedError` | `405` |
| `ConflictError` | `409` |
| `UnprocessableEntityError` | `422` |
| `RateLimitError` | `429` |
| `InternalServerError` | `500` |
| `BadGatewayError` | `502` |
| `ServiceUnavailableError` | `503` |
| `GatewayTimeoutError` | `504` |
| `FortiGateConnectionError` | Network / TLS / socket failure |
| `FortiGateTimeoutError` | Request timeout |

[↑ Back to Top](#top)
