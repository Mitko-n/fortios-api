# FortiOS API (`fortios-api`) — Getting Started <a id="top"></a>

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![FortiOS v8.0.2](https://img.shields.io/badge/FortiOS-v8.0.2%20(build%20251)-red.svg)](#)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)

**Docs:** [Hub](./README.md) • **Getting Started** • [API Reference](./api_reference.md) • [Architecture](./architecture.md) • [Endpoints Reference](./endpoints_reference.md)

Get up and running with **`fortios-api`** (targeting **FortiOS `v8.0.2`**, compatible with FortiOS `6.4+` REST API v2) in minutes.

**Jump to:** [Installation](#installation) • [REST API Token Setup](#fortigate-rest-api-token-setup) • [First Script](#first-script) • [Choose an API family](#choose-an-api-family) • [Next Steps](#next-steps)

---

## Installation

Requires Python 3.12 or newer. Install in editable mode from the repository:

```bash
pip install -e .
```

To include development and test dependencies (`pytest`, `ruff`):

```bash
pip install -e ".[dev]"
```

---

## FortiGate REST API Token Setup

1. Sign in to the FortiGate Web UI (`https://<fortigate-host>`).
2. Navigate to **System > Administrators** and click **Create New > REST API Admin**.
3. Assign an administrator profile with the required read/write permissions (e.g., `super_admin` or a scoped `prof_admin`), configure trusted hosts if needed, and click **OK** to generate the API token.
4. Copy `.credentials/config.ini.example` to `.credentials/config.ini` and populate your credentials:

```ini
[DEFAULT]
host = 192.168.1.99
token = your_fortigate_api_token
port = 443
verify_ssl = false
timeout = 30.0
vdom = root
```

> [!TIP]
> For production environments with trusted certificates, set `verify_ssl = true` or provide the path to your CA bundle (`verify_ssl = /etc/ssl/certs/corp-ca.pem`).

---

## First Script

```python
from fortios_api import CmdbFirewall, FortiGateClient, NotFoundError

with FortiGateClient(config_path=".credentials/config.ini") as client:
    # 1. Verify connectivity
    status = client.test_connection()
    print(f"Connected: FortiOS {status.get('version')} ({status.get('serial')})")

    # 2. List firewall policies (rules)
    policies = client.get(CmdbFirewall.POLICY).get("results", [])
    print(f"Total policies: {len(policies)}")

    # 3. List firewall addresses
    addresses = client.get(CmdbFirewall.ADDRESS).get("results", [])
    print(f"Total addresses: {len(addresses)}")

    # 4. Fetch a single address by name (mkey)
    try:
        all_obj = client.get(CmdbFirewall.ADDRESS, resource_id="all")
        print(all_obj["results"])
    except NotFoundError:
        print("Address 'all' not found in this VDOM.")
```

---

## Choose an API Family

Use the API family that matches the kind of operation you need. All four are available through the same `FortiGateClient` and generated endpoint enums:

| API family | Use it for | Example endpoint |
| --- | --- | --- |
| **Configuration (CMDB)** | Read or change persistent firewall configuration: policies, addresses, interfaces, and related objects. Use `schema()` to inspect supported fields and `transaction()` when a related set of configuration changes should commit or roll back together. | `CmdbFirewall.POLICY` |
| **Monitor** | Read live operational state, counters, and diagnostics, or invoke a documented operational action. | `MonitorSystem.STATUS`, `MonitorVpn.IPSEC` |
| **Log** | Retrieve logs by the device log source and log type, or use the archive/search endpoints documented in the endpoint reference. | `LogSource.RAW`, `LogSource.ENTRIES`, `LogSearch.STATUS` |
| **Service** | Use appliance service workflows and reports, such as security-rating reports or packet-capture lifecycle operations. | `ServiceSecurityRating.REPORT`, `ServiceSniffer.LIST` |

```python
from fortios_api import (
    CmdbFirewall,
    FortiGateClient,
    LogSource,
    LogSearch,
    MonitorVpn,
    ServiceSecurityRating,
)

with FortiGateClient(config_path=".credentials/config.ini") as client:
    # Persistent configuration (Configuration / CMDB API)
    policies = client.get(CmdbFirewall.POLICY).get("results", [])

    # Current operational state (Monitor API)
    ipsec_state = client.get(MonitorVpn.IPSEC)

    # Logs for a specific source and type (Log API)
    traffic_logs = client.get(
        LogSource.RAW,
        resource_id={"source": "disk", "type": "traffic"},
    )

    # Async log search status (Log API)
    # search_status = client.get(LogSearch.STATUS, resource_id="session-123")

    # A service-generated report (Service API)
    security_rating = client.get(ServiceSecurityRating.REPORT)
```

Treat endpoint enums as paths, not as a guarantee that every endpoint is read-only or available on every FortiGate. Before invoking an endpoint, check its HTTP method and any required parameters in the [Endpoints Reference](./endpoints_reference.md), and check device/version and API-admin permissions. In particular, some Monitor endpoints perform actions, while Service packet-capture endpoints can start, stop, or delete captures. Use `get()` for documented `GET` endpoints and `post()` for documented `POST` endpoints; do not infer the method from the enum name. Query refinement options are supported only where FortiOS and the endpoint allow them.

### Disambiguating Overlapping API Names

When endpoint names look similar across families, choose based on whether you are **configuring**, **observing/operating**, **reading logs**, or **running an appliance service**:

| Topic | Configuration API (`Cmdb*`) | Monitor API (`Monitor*`) | Log API (`Log`) | Service API (`Service*`) |
| --- | --- | --- | --- | --- |
| **Logging** | `CmdbLogSyslogd`, `CmdbLogDisk`, `CmdbLogFortianalyzer` — configure logging destinations & settings | `MonitorLog` — disk usage, FortiAnalyzer connectivity, queue & local reports | `LogSource`, `LogSearch` — read traffic/event/UTM log entries, raw logs, archives, and search status/abort | — |
| **Firewall & VPN** | `CmdbFirewall`, `CmdbVpnIpsec` — define rules, addresses, and Phase 1/2 tunnel config | `MonitorFirewall`, `MonitorVpn` — policy hit counters, active sessions (`SESSIONS`), tunnel state, clear/bounce actions | — | — |
| **System & Diagnostics** | `CmdbSystem` — interfaces, DNS, NTP, admin accounts, global settings | `MonitorSystem` — live status, CPU/memory, interface stats, HA health | — | `ServiceSniffer`, `ServiceSecurityRating`, `ServiceSystem`, `ServiceTopology`, `ServiceLdap` — packet captures, Security Rating, PSIRT CVEs, Fabric sync/topology, LDAP queries |

---

## Next Steps

- Explore the [API Reference](./api_reference.md) for all `FortiGateClient` methods, API-family compatibility, VDOM overrides, `move()`, and `schema()`.
- Browse the [Endpoints Reference](./endpoints_reference.md) for all 144 `StrEnum` domain classes, endpoint paths, and HTTP methods.
- Run [examples/scripts/quickstart.py](../examples/scripts/quickstart.py) or open [examples/firewall_policies_and_addresses.ipynb](../examples/firewall_policies_and_addresses.ipynb).
- Explore live operational telemetry with [examples/monitor_operations.ipynb](../examples/monitor_operations.ipynb), log/service workflows with [examples/log_and_service_apis.ipynb](../examples/log_and_service_apis.ipynb), and binary downloads with [examples/file_downloads.ipynb](../examples/file_downloads.ipynb).

[↑ Back to Top](#top)
