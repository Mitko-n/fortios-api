# FortiOS API (`fortios-api`) — Documentation Hub

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![FortiOS v8.0.2](https://img.shields.io/badge/FortiOS-v8.0.2%20(build%20251)-red.svg)](#)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)
[![Code Style: Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Welcome to the documentation suite for **`fortios-api`** — a lightweight, synchronous Python 3.12+ client for the **FortiOS REST API v2** (targeted at **FortiOS `v8.0.2`**, build `251`, with backward compatibility for FortiOS `6.4+` features).

---

## Core Documentation

| Guide | Purpose |
| --- | --- |
| **[Getting Started](./getting_started.md)** | Installation, FortiGate REST API admin/token setup, `.credentials/config.ini`, and first script |
| **[API Reference](./api_reference.md)** | Complete reference for `FortiGateClient`, methods, INI options, path resolution, and exceptions |
| **[Architecture](./architecture.md)** | Internal design, UML diagrams, VDOM routing, retry transport, and FortiOS schema taxonomy |

The [Getting Started guide](./getting_started.md#choose-an-api-family) also explains when to use the Configuration (CMDB), Monitor, Log, and Service API families, with representative endpoint examples and operational cautions.

---

## Endpoint & Example References

| Resource | Purpose |
| --- | --- |
| **[Endpoints Reference](./endpoints_reference.md)** | Catalog of all 144 `StrEnum` classes and 1,249 endpoints across Configuration (CMDB), Monitor, Service, and Log |
| **[Quickstart Script](../examples/scripts/quickstart.py)** | Runnable script listing firewall policies, addresses, and address groups |
| **[Policies & Addresses Notebook](../examples/firewall_policies_and_addresses.ipynb)** | Interactive notebook for firewall rules/policies and address objects |
| **[Filtering, Sorting, Paging & Formatting Notebook](../examples/filtering_sorting_paging_formatting.ipynb)** | Interactive notebook for `filters`, `sort`, `start`, `count`, and `fields` |
| **[Batch Transactions Notebook](../examples/batch_transactions.ipynb)** | Interactive notebook for atomic CMDB batch transactions & rollback |
| **[Monitor Operations Notebook](../examples/monitor_operations.ipynb)** | Live system/interface status, policy hit counters, sessions, routing, VPN tunnels, and operational actions (`Monitor*`) |
| **[Log & Service APIs Notebook](../examples/log_and_service_apis.ipynb)** | Parameterized log queries, async search status/abort, Security Rating, PSIRT vulnerabilities, Security Fabric topology, and packet capture (`LogSource`, `LogSearch`, `Service*`) |
| **[File Downloads Notebook](../examples/file_downloads.ipynb)** | Raw `bytes` and streaming-to-disk downloads via `client.download()` for backups, debug archives, certificates, log archives, and `.pcap` captures |

---

## Related Resources

- **[Package README](../README.md)**: Overview, feature summary, and quick start
