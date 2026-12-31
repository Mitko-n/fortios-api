# FortiOS API (`fortios-api`) — Architecture & UML Design Specification <a id="top"></a>

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![FortiOS v8.0.2](https://img.shields.io/badge/FortiOS-v8.0.2%20(build%20251)-red.svg)](#)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)

Architectural specification and UML modeling for `fortios-api`, a synchronous Python 3.12+ client for the **FortiOS (FortiGate) REST API v2** (`/api/v2/cmdb`, `/api/v2/monitor`, `/api/v2/service`, `/api/v2/log`).

**Docs:** [Hub](./README.md) • [Getting Started](./getting_started.md) • [API Reference](./api_reference.md) • **Architecture** • [Endpoints Reference](./endpoints_reference.md)

All endpoint enums and metadata are generated from the extracted **FortiOS `v8.0.2` (build `251`)** `?action=schema` snapshots (excluded from version control). Batch transactions target **FortiOS 6.4.0+** (`transaction-show` targets **FortiOS 7.4.1+**), and unified query refinement (`filter`, `sort`, `start`, `count`, `format`) targets **FortiOS 6.4.2+**.

---

## Navigation

- [1. Executive Architectural Overview](#1-executive-architectural-overview)
- [2. Component & Layered Architecture](#2-component--layered-architecture)
- [3. Class UML Diagram](#3-class-uml-diagram)
- [4. Request, Retry & Error Sequence Diagrams](#4-request-retry--error-sequence-diagrams)
  - [4.1 Standard CMDB Read with VDOM & Retries](#41-standard-cmdb-read-with-vdom--retries)
  - [4.2 Policy Reordering (`client.move()`)](#42-policy-reordering-clientmove)
  - [4.3 Batch Transaction Lifecycle (`client.transaction()`)](#43-batch-transaction-lifecycle-clienttransaction)
- [5. Path Resolution & VDOM Routing Flowchart](#5-path-resolution--vdom-routing-flowchart)
- [6. Client Lifecycle State Diagram](#6-client-lifecycle-state-diagram)
- [7. Security & Deployment Considerations](#7-security--deployment-considerations)
- [8. FortiOS API Family Taxonomy](#8-fortios-api-family-taxonomy)

---

<a id="1-executive-architectural-overview"></a>
## 1. Executive Architectural Overview

`fortios-api` uses a declarative `StrEnum` + `httpx` architecture:

- **Schema-Driven `StrEnum` Endpoints**: 144 domain `StrEnum` classes covering 1,249 endpoints are auto-generated from FortiOS `v8.0.2` `?action=schema` snapshots. Each member evaluates directly as a `str` path (e.g., `CmdbFirewall.POLICY == "/api/v2/cmdb/firewall/policy"`), giving zero runtime wrapper overhead and full IDE autocomplete at both `fortios_api.<Class>` and `fortios_api.endpoints.<Class>`.
- **Synchronous `httpx` + `httpx-retries`**: Firewall configuration changes (address objects -> address groups -> policies -> policy ordering) are inherently sequential. `FortiGateClient` wraps `httpx.Client` with `RetryTransport` for automatic backoff on `429, 502, 503, 504` (failing fast on `500` CLI validation errors).
- **INI Profile & Explicit Credentials**: Supports `.credentials/config.ini` profiles (`host`, `token`, `port`, `vdom`, `verify_ssl`, `timeout`) with explicit constructor overrides.
- **VDOM & `mkey` Ergonomics**: Automatically injects `?vdom=...` when configured or passed per call, and appends/substitutes `resource_id=` (`mkey` or `{placeholder}`) with RFC 3986 percent-encoding.

---

<a id="2-component--layered-architecture"></a>
## 2. Component & Layered Architecture

```mermaid
flowchart TB
    User["Caller / Automation Script / Notebook"] --> Init["fortios_api (__init__.py)"]
    Init --> Client["FortiGateClient (client.py)"]
    Init --> Enums["144 StrEnum Classes (endpoints.py)"]
    Client --> PathRes["resolve_path() & VDOM Merger"]
    Client --> IniLoader["_load_ini_credentials() (.credentials/config.ini)"]
    Client --> ErrMap["raise_for_status() (exceptions.py)"]
    Client --> Retry["RetryTransport (httpx-retries)"]
    Retry --> Http["httpx.Client (HTTPS + Bearer Auth)"]
    Http --> FGT["FortiGate REST API v2 (/api/v2/*)"]

    Schemas["FortiOS ?action=schema JSON snapshots (local, excluded from Git)"] --> Gen["scripts/generate_endpoints.py"]
    Gen --> Enums
    Gen --> Meta["_spec_metadata.py (CMDB_METADATA, DIRECTORY_METHODS)"]
```

### Layer Responsibilities

| Layer | Module | Responsibility |
| --- | --- | --- |
| **Public Facade** | `src/fortios_api/__init__.py` | Exports `FortiGateClient`, `FortiGateTransaction`, all 144 `StrEnum` classes, `endpoints`, and all exceptions. |
| **Endpoint Registry** | `src/fortios_api/endpoints.py` | Declarative `StrEnum` classes (`Cmdb*`, `Monitor*`, `Service*`, `Log*`). |
| **Schema Metadata** | `src/fortios_api/_spec_metadata.py` | Stores CMDB `category` (`table`/`complex`), `mkey`, `object_range`, and directory HTTP methods. |
| **Client & Transport** | `src/fortios_api/client.py` | INI loading, URL normalization, `resolve_path`, VDOM injection, `httpx` + `RetryTransport`, `schema()`, `move()`, `transaction()`, `test_connection()`. |
| **Error Handling** | `src/fortios_api/exceptions.py` | Maps HTTP 4xx/5xx and FortiOS `cli_error`/`error` fields to typed `FortiGateApiError` subclasses. |
| **Code Generator** | `scripts/generate_endpoints.py` | Parses local FortiOS CMDB, Monitor, Service, and Log `?action=schema` JSON snapshots. |

---

<a id="3-class-uml-diagram"></a>
## 3. Class UML Diagram

```mermaid
classDiagram
    class FortiGateClient {
        +str profile
        +str | None vdom
        +str base_url
        -httpx.Client _client
        +__init__(host, token, *, port, vdom, config_path, profile, timeout, max_retries, verify_ssl, transport, event_hooks)
        +request(method, endpoint, *, resource_id, vdom, transaction_id, params, json, data, files, headers) Any
        +get(endpoint, *, resource_id, vdom, filters, sort, start, count, fields, params, headers) Any
        +post(endpoint, *, resource_id, vdom, transaction_id, params, json, data, files, headers) Any
        +put(endpoint, *, resource_id, vdom, transaction_id, params, json, data, headers) Any
        +delete(endpoint, *, resource_id, vdom, transaction_id, params, json, headers) Any
        +download(endpoint, *, output_path, method, resource_id, vdom, params, json) bytes | Path
        +schema(endpoint, *, vdom) Any
        +move(endpoint, resource_id, *, before, after, vdom, transaction_id) Any
        +transaction(timeout, *, vdom, auto_commit) FortiGateTransaction
        +transaction_start(timeout, *, vdom) int
        +transaction_list(*, vdom) Any
        +transaction_show(transaction_id, *, vdom) Any
        +transaction_commit(transaction_id, *, vdom) Any
        +transaction_abort(transaction_id, *, vdom) Any
        +test_connection() Any
        +close() None
    }

    class FortiGateTransaction {
        +int timeout
        +str | None vdom
        +bool auto_commit
        +int | None transaction_id
        +request(method, endpoint, *, resource_id, vdom, params, json, data, files, headers) Any
        +get(endpoint, *, resource_id, vdom, filters, sort, start, count, fields, params, headers) Any
        +post(endpoint, *, resource_id, vdom, params, json, data, files, headers) Any
        +put(endpoint, *, resource_id, vdom, params, json, data, headers) Any
        +delete(endpoint, *, resource_id, vdom, params, json, headers) Any
        +move(endpoint, resource_id, *, before, after, vdom) Any
        +show() Any
        +commit() Any
        +abort() Any
    }

    class StrEnum {
        <<builtin>>
    }

    class CmdbFirewall {
        <<StrEnum>>
        +POLICY = "/api/v2/cmdb/firewall/policy"
        +ADDRESS = "/api/v2/cmdb/firewall/address"
        +ADDRGRP = "/api/v2/cmdb/firewall/addrgrp"
    }

    class MonitorSystem {
        <<StrEnum>>
        +STATUS = "/api/v2/monitor/system/status"
        +INTERFACE = "/api/v2/monitor/system/interface"
    }

    class FortiGateApiError {
        +str message
        +int | None status_code
        +Any response_body
        +str | None request_url
        +str | None error
        +int | str | None code
        +str | None cli_error
        +int | str | None error_code
    }

    class AuthenticationError
    class NotFoundError
    class RateLimitError {
        +float | None retry_after
    }
    class FortiGateConnectionError
    class FortiGateTimeoutError

    StrEnum <|-- CmdbFirewall
    StrEnum <|-- MonitorSystem
    FortiGateApiError <|-- AuthenticationError
    FortiGateApiError <|-- NotFoundError
    FortiGateApiError <|-- RateLimitError
    FortiGateApiError <|-- FortiGateConnectionError
    FortiGateApiError <|-- FortiGateTimeoutError
    FortiGateClient ..> FortiGateApiError : raises
    FortiGateClient ..> CmdbFirewall : accepts StrEnum
```

---

<a id="4-request-retry--error-sequence-diagrams"></a>
## 4. Request, Retry & Error Sequence Diagrams

### 4.1 Standard CMDB Read with VDOM & Retries

```mermaid
sequenceDiagram
    participant App as Caller
    participant Client as FortiGateClient
    participant Retry as RetryTransport
    participant FGT as FortiGate API

    App->>Client: client.get(CmdbFirewall.POLICY, vdom="root")
    Client->>Client: resolve_path(endpoint, resource_id=None)
    Client->>Client: merge params {"vdom": "root"}
    Client->>Retry: GET /api/v2/cmdb/firewall/policy?vdom=root
    Retry->>FGT: HTTP GET (Authorization: Bearer ***)
    alt Transient 429 / 503
        FGT-->>Retry: 503 Service Unavailable
        Retry->>Retry: Backoff & Retry
        Retry->>FGT: HTTP GET (retry)
    end
    FGT-->>Retry: 200 OK (JSON results)
    Retry-->>Client: httpx.Response
    Client->>Client: raise_for_status(200, payload)
    Client-->>App: parsed JSON dict
```

### 4.2 Policy Reordering (`client.move()`)

```mermaid
sequenceDiagram
    participant App as Caller
    participant Client as FortiGateClient
    participant FGT as FortiGate API

    App->>Client: client.move(CmdbFirewall.POLICY, resource_id=5, before=1)
    Client->>Client: validate exactly one of before/after
    Client->>FGT: PUT /api/v2/cmdb/firewall/policy/5?action=move&before=1
    FGT-->>Client: 200 OK {"status": "success"}
    Client-->>App: parsed JSON response
```

### 4.3 Batch Transaction Lifecycle (`client.transaction()`)

```mermaid
sequenceDiagram
    participant App as Caller
    participant Tx as FortiGateTransaction
    participant FGT as FortiGate API

    App->>Tx: with client.transaction(timeout=60) as tx:
    Tx->>FGT: POST /api/v2/cmdb?action=transaction-start {"timeout": 60}
    FGT-->>Tx: 200 OK {"results": {"transaction-id": 19}}
    App->>Tx: tx.post(CmdbSystem.INTERFACE, ...)
    Tx->>FGT: POST /api/v2/cmdb/system/interface (X-TRANSACTION-ID: 19)
    FGT-->>Tx: 200 OK
    App->>Tx: tx.post(CmdbFirewall.POLICY, ...)
    Tx->>FGT: POST /api/v2/cmdb/firewall/policy (X-TRANSACTION-ID: 19)
    alt Success
        FGT-->>Tx: 200 OK
        Tx->>FGT: POST /api/v2/cmdb?action=transaction-commit {"transaction-id": 19}
    else Validation Error (e.g. 500 cli_error -651)
        FGT-->>Tx: 500 InternalServerError
        Tx->>FGT: POST /api/v2/cmdb?action=transaction-abort {"transaction-id": 19}
    end
```

---

<a id="5-path-resolution--vdom-routing-flowchart"></a>
## 5. Path Resolution & VDOM Routing Flowchart

```mermaid
flowchart TD
    Start["resolve_path(endpoint, resource_id)"] --> Norm["Normalize :param -> {param}"]
    Norm --> HasPH{"Contains {placeholder}?"}
    HasPH -- Yes --> IdType{"Type of resource_id"}
    IdType -- "None / empty" --> Err1["Raise ValueError (missing placeholder)"]
    IdType -- "Mapping (dict)" --> SubMap["Substitute {key} with quote(resource_id[key])"]
    IdType -- "Sequence" --> SubSeq["Substitute placeholders positionally"]
    IdType -- "Scalar (str/int)" --> SinglePH{"Exactly 1 placeholder?"}
    SinglePH -- Yes --> SubScalar["Substitute placeholder with quote(resource_id)"]
    SinglePH -- No --> Err2["Raise ValueError (multiple placeholders)"]

    HasPH -- No --> IdPresent{"resource_id is None or empty?"}
    IdPresent -- Yes --> ReturnBase["Return endpoint unchanged"]
    IdPresent -- No --> Append["Return endpoint.rstrip('/') + '/' + quote(resource_id)"]
```

---

<a id="6-client-lifecycle-state-diagram"></a>
## 6. Client Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> Configured: FortiGateClient(config_path=...) or (host, token)
    Configured --> Open: httpx.Client + RetryTransport initialized
    Open --> Open: get / post / put / delete / schema / move / test_connection
    Open --> Closed: client.close() or __exit__()
    Closed --> [*]
```

---

<a id="7-security--deployment-considerations"></a>
## 7. Security & Deployment Considerations

- **HTTPS & TLS Verification**: `FortiGateClient` enforces `https://` when no scheme is provided. Lab appliances commonly use self-signed certificates (`verify_ssl = false` in `.credentials/config.ini`); production deployments should set `verify_ssl = true` or a CA bundle path.
- **Credential Isolation**: `.credentials/config.ini` is excluded via `.gitignore`. Only `.credentials/config.ini.example` should be committed to version control.
- **Bearer Token Auth**: Sends `Authorization: Bearer <token>` on every request; tokens are never logged.
- **Scoped REST API Admin**: Prefer dedicated FortiOS REST API Admin profiles with least-privilege `accprofile` permissions and `trusthost` restrictions.

---

<a id="8-fortios-api-family-taxonomy"></a>
## 8. FortiOS API Family Taxonomy

FortiOS REST API v2 is organized into four top-level families, all represented in `src/fortios_api/endpoints.py`:

| API Family | Base Path | Class Prefix | Schema Source | Count | Typical Methods & Notes |
| --- | --- | --- | --- | :---: | --- |
| **Configuration (CMDB)** | `/api/v2/cmdb/{path}/{name}` | `Cmdb*` | CMDB schema | 706 | `GET`/`POST`/`PUT`/`DELETE`, `schema()`, `move()`, `transaction()`. Configuration tables (`table`, keyed by `mkey`) and singletons (`complex`). Scoped by `vdom`, `global`, `both`, or `global-vdom`. |
| **Monitor** | `/api/v2/monitor/{path}/{name}[/{action}]` | `Monitor*` | Monitor schema | 522 | `GET` (runtime state, counters, diagnostics) and `POST` (documented operational actions such as `select`, `refresh`, `clear_counters`). |
| **Service** | `/api/v2/service/{path}/{name}` | `Service*` | Service schema | 14 | `GET` (reports/status/queries) and `POST` (`ServiceSniffer` packet capture lifecycle). |
| **Log** | `/api/v2/log/{source}/...`, `/api/v2/log/search/...` | `LogSource`, `LogSearch` | Log schema | 7 | `GET` (parsed/raw logs, archives, search status) and `POST` (`LogSearch.ABORT`). Split into two `<Family><Domain>` classes matching `Cmdb*`, `Monitor*`, and `Service*`. Uses `{source}`, `{type}`, `{session_id}` placeholders. |

[↑ Back to Top](#top)
