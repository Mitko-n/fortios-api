# fortios-api

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![FortiOS v8.0.2](https://img.shields.io/badge/FortiOS-v8.0.2%20(build%20251)-red.svg)](#fortios-version-support)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)
[![Code Style: Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Lightweight, synchronous Python 3.12+ client for the **FortiOS (FortiGate) REST API v2** — **Configuration (CMDB)** (`/api/v2/cmdb`), **Monitor** (`/api/v2/monitor`), **Log** (`/api/v2/log`), and **Service** (`/api/v2/service`) — using schema-generated `StrEnum` endpoint classes.

## API Families

See [Choose an API Family](docs/getting_started.md#choose-an-api-family) and [API Family Method Compatibility](docs/api_reference.md#api-family-method-compatibility) for full guidance and disambiguation rules.

| API Family | Base Path | Class Prefix | Routes | Use For |
| --- | --- | --- | :---: | --- |
| **Configuration (CMDB)** | `/api/v2/cmdb` | `Cmdb*` | 706 | Persistent firewall config (policies, addresses, interfaces, routing, logging settings); supports `schema()`, `move()`, `transaction()`. |
| **Monitor** | `/api/v2/monitor` | `Monitor*` | 522 | Live operational state, counters, sessions, VPN/routing status, and documented operational actions (`POST`). |
| **Service** | `/api/v2/service` | `Service*` | 14 | Appliance services & reports: Security Rating, PSIRT vulnerabilities, Security Fabric checks/topology, packet captures, LDAP queries. |
| **Log** | `/api/v2/log` | `LogSource`, `LogSearch` | 7 | Traffic/event/UTM log retrieval (parsed & raw), archive downloads, and async log search status/abort. |

## FortiOS Version Support

- **Target Schema Baseline**: Generated from **FortiOS `v8.0.2` (build `251`)** `?action=schema` snapshots (source JSONs excluded from version control).
- **Query Refinement (`filter`, `sort`, `start`, `count`, `format`)**: CMDB & Monitor `sort` + Monitor `filter`/`start`/`count`/`format` require **FortiOS 6.4.2+**.
- **Batch Transactions**: `transaction-start`, `transaction-commit`, `transaction-abort`, and `transaction-list` require **FortiOS 6.4.0+**; `transaction-show` requires **FortiOS 7.4.1+**.
- Endpoint classes can be regenerated for any FortiOS version by exporting `?action=schema` JSON snapshots from a FortiGate and running `python scripts/generate_endpoints.py`. The command also refreshes the root-level `schema_manifest.json`; run `python scripts/generate_endpoints.py --check` to verify generated files and schema hashes without modifying them.
- The source schema snapshots identify FortiOS `v8.0.2` build `251`. The original retrieval date and device revision were not preserved; the manifest leaves those fields unset rather than inferring them.
- The source schema snapshots are excluded from version control. When they are present, `--check` regenerates outputs in memory and verifies schema and output hashes; in a clean checkout, it verifies the generated-file hashes recorded in the manifest but cannot recompute the source schema hashes.

## Features

- **144 `StrEnum` Endpoint Classes (1,249 Endpoints)**: Auto-generated from FortiOS `v8.0.2` schemas and importable directly from `fortios_api` (e.g., `CmdbFirewall.POLICY`, `CmdbFirewall.ADDRESS`, `MonitorSystem.STATUS`).
- **INI Profile Configuration**: Supports `.credentials/config.ini` profiles (`host`, `token`, `port`, `vdom`, `verify_ssl`, `timeout`) as well as explicit constructor arguments.
- **Resilient `httpx` Transport**: Retries safe methods on `429`, `502`, `503`, and `504` responses (not `500` CLI validation errors) and transient transport failures, with jittered exponential backoff and `Retry-After` support; attempts are logged at DEBUG level.
- **VDOM, Query & Transaction Ergonomics**: Automatic `?vdom=...` injection, `filters`/`sort`/`start`/`count`/`fields` query helpers, `schema()`, `move()`, and context-managed `client.transaction()` batch commits/rollbacks.
- **Typed Exception Hierarchy**: Maps HTTP 4xx/5xx and FortiOS `cli_error` payloads to specific `FortiGateApiError` subclasses.

Endpoint classes are explicitly imported by `fortios_api.__init__`; tests ensure the stable package export list matches `fortios_api.endpoints.__all__`. New generated endpoint classes require an intentional package-export update.

The committed `schema_manifest.json` records the FortiOS version/build and source hashes. Its retrieval date and source URL remain `null` because the original device address and retrieval timestamp were not preserved.

To configure TLS verification or a proxy, pass a preconfigured `httpx.HTTPTransport` through `transport=`. The client wraps that transport with its retry policy without discarding its TLS or proxy settings.

## Quick Start

```python
from fortios_api import CmdbFirewall, FortiGateClient

with FortiGateClient(config_path=".credentials/config.ini") as client:
    status = client.test_connection()
    print(f"FortiOS {status.get('version')} ({status.get('serial')})")

    policies = client.get(CmdbFirewall.POLICY).get("results", [])
    addresses = client.get(CmdbFirewall.ADDRESS).get("results", [])
    print(f"Policies: {len(policies)}, Addresses: {len(addresses)}")
```

## Documentation

- **[Documentation Hub](docs/README.md)**
- **[Getting Started](docs/getting_started.md)**
- **[API Reference](docs/api_reference.md)**
- **[Architecture & UML Design](docs/architecture.md)**
- **[Endpoints Reference](docs/endpoints_reference.md)**

## Examples

- **[Quickstart Script](examples/scripts/quickstart.py)** — Configuration (CMDB) policies, addresses, and address groups
- **[Policies & Addresses Notebook](examples/firewall_policies_and_addresses.ipynb)** — Interactive Configuration (CMDB) walkthrough
- **[Filtering, Sorting, Paging & Formatting](examples/filtering_sorting_paging_formatting.ipynb)** — Query refinement on CMDB & Monitor endpoints
- **[Batch Transactions Notebook](examples/batch_transactions.ipynb)** — Atomic CMDB batch commits & rollback
- **[Monitor Operations Notebook](examples/monitor_operations.ipynb)** — Live system, interface, policy counters, sessions, routing, VPN, and log device state
- **[Log & Service APIs Notebook](examples/log_and_service_apis.ipynb)** — Parameterized log retrieval, async search status/abort, Security Rating, PSIRT, topology, and packet capture
- **[File Downloads Notebook](examples/file_downloads.ipynb)** — Raw `bytes` and streaming-to-disk downloads (`client.download()`) for backups, debug archives, certificates, log archives, and `.pcap` captures
