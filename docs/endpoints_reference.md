# FortiOS API (`fortios-api`) — Endpoints Reference <a id="top"></a>

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![FortiOS v8.0.2](https://img.shields.io/badge/FortiOS-v8.0.2%20(build%20251)-red.svg)](#)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)

Auto-generated catalog of all **144 `StrEnum` classes** and **1249 endpoint constants** in `fortios-api`, generated from FortiOS `v8.0.2` (build `251`) schemas via `scripts/generate_endpoints.py`.

**Docs:** [Hub](./README.md) • [Getting Started](./getting_started.md) • [API Reference](./api_reference.md) • [Architecture](./architecture.md) • **Endpoints Reference**

---

## Quick Navigation

| API Family | Classes | Endpoints | Jump Link |
| --- | :---: | :---: | --- |
| **Configuration / CMDB (`Cmdb*`)** | 105 | 706 | [Configuration (CMDB) Endpoints](#cmdb-endpoints) |
| **Monitor (`Monitor*`)** | 32 | 522 | [Monitor Endpoints](#monitor-endpoints) |
| **Service (`Service*`)** | 5 | 14 | [Service Endpoints](#service-endpoints) |
| **Log (`Log*`)** | 2 | 7 | [Log Endpoints](#log-endpoints) |
| **Total** | **144** | **1249** | |

---

<a id="cmdb-endpoints"></a>
## Configuration (CMDB) Endpoints

| Class | Endpoints | Quick Import |
| --- | :---: | --- |
| [`CmdbAlertemail`](#cmdbalertemail) | 1 | `from fortios_api import CmdbAlertemail` |
| [`CmdbAntivirus`](#cmdbantivirus) | 4 | `from fortios_api import CmdbAntivirus` |
| [`CmdbApplication`](#cmdbapplication) | 9 | `from fortios_api import CmdbApplication` |
| [`CmdbAuthentication`](#cmdbauthentication) | 3 | `from fortios_api import CmdbAuthentication` |
| [`CmdbAutomation`](#cmdbautomation) | 1 | `from fortios_api import CmdbAutomation` |
| [`CmdbCasb`](#cmdbcasb) | 4 | `from fortios_api import CmdbCasb` |
| [`CmdbCertificate`](#cmdbcertificate) | 5 | `from fortios_api import CmdbCertificate` |
| [`CmdbDiameterFilter`](#cmdbdiameterfilter) | 1 | `from fortios_api import CmdbDiameterFilter` |
| [`CmdbDlp`](#cmdbdlp) | 10 | `from fortios_api import CmdbDlp` |
| [`CmdbDnsfilter`](#cmdbdnsfilter) | 2 | `from fortios_api import CmdbDnsfilter` |
| [`CmdbDpdk`](#cmdbdpdk) | 2 | `from fortios_api import CmdbDpdk` |
| [`CmdbEmailfilter`](#cmdbemailfilter) | 8 | `from fortios_api import CmdbEmailfilter` |
| [`CmdbEndpointControl`](#cmdbendpointcontrol) | 3 | `from fortios_api import CmdbEndpointControl` |
| [`CmdbExtender`](#cmdbextender) | 14 | `from fortios_api import CmdbExtender` |
| [`CmdbExtensionController`](#cmdbextensioncontroller) | 6 | `from fortios_api import CmdbExtensionController` |
| [`CmdbFileFilter`](#cmdbfilefilter) | 1 | `from fortios_api import CmdbFileFilter` |
| [`CmdbFirewall`](#cmdbfirewall) | 76 | `from fortios_api import CmdbFirewall` |
| [`CmdbFirewallIpmacbinding`](#cmdbfirewallipmacbinding) | 2 | `from fortios_api import CmdbFirewallIpmacbinding` |
| [`CmdbFirewallIprope`](#cmdbfirewalliprope) | 1 | `from fortios_api import CmdbFirewallIprope` |
| [`CmdbFirewallIpropeAppctrl`](#cmdbfirewallipropeappctrl) | 2 | `from fortios_api import CmdbFirewallIpropeAppctrl` |
| [`CmdbFirewallSchedule`](#cmdbfirewallschedule) | 3 | `from fortios_api import CmdbFirewallSchedule` |
| [`CmdbFirewallService`](#cmdbfirewallservice) | 3 | `from fortios_api import CmdbFirewallService` |
| [`CmdbFirewallShaper`](#cmdbfirewallshaper) | 4 | `from fortios_api import CmdbFirewallShaper` |
| [`CmdbFirewallSsh`](#cmdbfirewallssh) | 4 | `from fortios_api import CmdbFirewallSsh` |
| [`CmdbFirewallSsl`](#cmdbfirewallssl) | 1 | `from fortios_api import CmdbFirewallSsl` |
| [`CmdbFirewallWildcardFqdn`](#cmdbfirewallwildcardfqdn) | 2 | `from fortios_api import CmdbFirewallWildcardFqdn` |
| [`CmdbFtpProxy`](#cmdbftpproxy) | 1 | `from fortios_api import CmdbFtpProxy` |
| [`CmdbGuiNotifications`](#cmdbguinotifications) | 2 | `from fortios_api import CmdbGuiNotifications` |
| [`CmdbHardware`](#cmdbhardware) | 4 | `from fortios_api import CmdbHardware` |
| [`CmdbIcap`](#cmdbicap) | 4 | `from fortios_api import CmdbIcap` |
| [`CmdbIps`](#cmdbips) | 9 | `from fortios_api import CmdbIps` |
| [`CmdbIpsec`](#cmdbipsec) | 1 | `from fortios_api import CmdbIpsec` |
| [`CmdbL2vpnEvpn`](#cmdbl2vpnevpn) | 3 | `from fortios_api import CmdbL2vpnEvpn` |
| [`CmdbLog`](#cmdblog) | 6 | `from fortios_api import CmdbLog` |
| [`CmdbLogDisk`](#cmdblogdisk) | 2 | `from fortios_api import CmdbLogDisk` |
| [`CmdbLogFortianalyzer`](#cmdblogfortianalyzer) | 4 | `from fortios_api import CmdbLogFortianalyzer` |
| [`CmdbLogFortianalyzer2`](#cmdblogfortianalyzer2) | 4 | `from fortios_api import CmdbLogFortianalyzer2` |
| [`CmdbLogFortianalyzer3`](#cmdblogfortianalyzer3) | 4 | `from fortios_api import CmdbLogFortianalyzer3` |
| [`CmdbLogFortianalyzerCloud`](#cmdblogfortianalyzercloud) | 4 | `from fortios_api import CmdbLogFortianalyzerCloud` |
| [`CmdbLogFortiguard`](#cmdblogfortiguard) | 4 | `from fortios_api import CmdbLogFortiguard` |
| [`CmdbLogMemory`](#cmdblogmemory) | 3 | `from fortios_api import CmdbLogMemory` |
| [`CmdbLogNullDevice`](#cmdblognulldevice) | 2 | `from fortios_api import CmdbLogNullDevice` |
| [`CmdbLogSyslogd`](#cmdblogsyslogd) | 4 | `from fortios_api import CmdbLogSyslogd` |
| [`CmdbLogSyslogd2`](#cmdblogsyslogd2) | 4 | `from fortios_api import CmdbLogSyslogd2` |
| [`CmdbLogSyslogd3`](#cmdblogsyslogd3) | 4 | `from fortios_api import CmdbLogSyslogd3` |
| [`CmdbLogSyslogd4`](#cmdblogsyslogd4) | 4 | `from fortios_api import CmdbLogSyslogd4` |
| [`CmdbLogTacacsAccounting`](#cmdblogtacacsaccounting) | 2 | `from fortios_api import CmdbLogTacacsAccounting` |
| [`CmdbLogTacacsAccounting2`](#cmdblogtacacsaccounting2) | 2 | `from fortios_api import CmdbLogTacacsAccounting2` |
| [`CmdbLogTacacsAccounting3`](#cmdblogtacacsaccounting3) | 2 | `from fortios_api import CmdbLogTacacsAccounting3` |
| [`CmdbLogWebtrends`](#cmdblogwebtrends) | 2 | `from fortios_api import CmdbLogWebtrends` |
| [`CmdbMgmtData`](#cmdbmgmtdata) | 1 | `from fortios_api import CmdbMgmtData` |
| [`CmdbNsxt`](#cmdbnsxt) | 2 | `from fortios_api import CmdbNsxt` |
| [`CmdbOaas`](#cmdboaas) | 1 | `from fortios_api import CmdbOaas` |
| [`CmdbReport`](#cmdbreport) | 2 | `from fortios_api import CmdbReport` |
| [`CmdbReportSql`](#cmdbreportsql) | 1 | `from fortios_api import CmdbReportSql` |
| [`CmdbRouter`](#cmdbrouter) | 30 | `from fortios_api import CmdbRouter` |
| [`CmdbRouterInfo`](#cmdbrouterinfo) | 11 | `from fortios_api import CmdbRouterInfo` |
| [`CmdbRule`](#cmdbrule) | 4 | `from fortios_api import CmdbRule` |
| [`CmdbSctpFilter`](#cmdbsctpfilter) | 1 | `from fortios_api import CmdbSctpFilter` |
| [`CmdbSshFilter`](#cmdbsshfilter) | 1 | `from fortios_api import CmdbSshFilter` |
| [`CmdbSwitchController`](#cmdbswitchcontroller) | 35 | `from fortios_api import CmdbSwitchController` |
| [`CmdbSwitchControllerAcl`](#cmdbswitchcontrolleracl) | 2 | `from fortios_api import CmdbSwitchControllerAcl` |
| [`CmdbSwitchControllerAutoConfig`](#cmdbswitchcontrollerautoconfig) | 3 | `from fortios_api import CmdbSwitchControllerAutoConfig` |
| [`CmdbSwitchControllerInitialConfig`](#cmdbswitchcontrollerinitialconfig) | 2 | `from fortios_api import CmdbSwitchControllerInitialConfig` |
| [`CmdbSwitchControllerPtp`](#cmdbswitchcontrollerptp) | 2 | `from fortios_api import CmdbSwitchControllerPtp` |
| [`CmdbSwitchControllerQos`](#cmdbswitchcontrollerqos) | 4 | `from fortios_api import CmdbSwitchControllerQos` |
| [`CmdbSwitchControllerSecurityPolicy`](#cmdbswitchcontrollersecuritypolicy) | 3 | `from fortios_api import CmdbSwitchControllerSecurityPolicy` |
| [`CmdbSystem`](#cmdbsystem) | 136 | `from fortios_api import CmdbSystem` |
| [`CmdbSystemAutoUpdate`](#cmdbsystemautoupdate) | 2 | `from fortios_api import CmdbSystemAutoUpdate` |
| [`CmdbSystemAutoupdate`](#cmdbsystemautoupdate-2) | 1 | `from fortios_api import CmdbSystemAutoupdate` |
| [`CmdbSystemChecksum`](#cmdbsystemchecksum) | 1 | `from fortios_api import CmdbSystemChecksum` |
| [`CmdbSystemDhcp`](#cmdbsystemdhcp) | 2 | `from fortios_api import CmdbSystemDhcp` |
| [`CmdbSystemDhcp6`](#cmdbsystemdhcp6) | 1 | `from fortios_api import CmdbSystemDhcp6` |
| [`CmdbSystemInfoAdmin`](#cmdbsysteminfoadmin) | 2 | `from fortios_api import CmdbSystemInfoAdmin` |
| [`CmdbSystemIpConflict`](#cmdbsystemipconflict) | 1 | `from fortios_api import CmdbSystemIpConflict` |
| [`CmdbSystemLldp`](#cmdbsystemlldp) | 1 | `from fortios_api import CmdbSystemLldp` |
| [`CmdbSystemPerformance`](#cmdbsystemperformance) | 2 | `from fortios_api import CmdbSystemPerformance` |
| [`CmdbSystemPerformanceFirewall`](#cmdbsystemperformancefirewall) | 2 | `from fortios_api import CmdbSystemPerformanceFirewall` |
| [`CmdbSystemReplacemsg`](#cmdbsystemreplacemsg) | 16 | `from fortios_api import CmdbSystemReplacemsg` |
| [`CmdbSystemSecurityRating`](#cmdbsystemsecurityrating) | 2 | `from fortios_api import CmdbSystemSecurityRating` |
| [`CmdbSystemSessionHelperInfo`](#cmdbsystemsessionhelperinfo) | 1 | `from fortios_api import CmdbSystemSessionHelperInfo` |
| [`CmdbSystemSessionInfo`](#cmdbsystemsessioninfo) | 5 | `from fortios_api import CmdbSystemSessionInfo` |
| [`CmdbSystemSnmp`](#cmdbsystemsnmp) | 5 | `from fortios_api import CmdbSystemSnmp` |
| [`CmdbSystemSourceIp`](#cmdbsystemsourceip) | 1 | `from fortios_api import CmdbSystemSourceIp` |
| [`CmdbUser`](#cmdbuser) | 25 | `from fortios_api import CmdbUser` |
| [`CmdbVideofilter`](#cmdbvideofilter) | 3 | `from fortios_api import CmdbVideofilter` |
| [`CmdbVirtualPatch`](#cmdbvirtualpatch) | 1 | `from fortios_api import CmdbVirtualPatch` |
| [`CmdbVoip`](#cmdbvoip) | 1 | `from fortios_api import CmdbVoip` |
| [`CmdbVpn`](#cmdbvpn) | 4 | `from fortios_api import CmdbVpn` |
| [`CmdbVpnCertificate`](#cmdbvpncertificate) | 7 | `from fortios_api import CmdbVpnCertificate` |
| [`CmdbVpnIke`](#cmdbvpnike) | 2 | `from fortios_api import CmdbVpnIke` |
| [`CmdbVpnIpsec`](#cmdbvpnipsec) | 8 | `from fortios_api import CmdbVpnIpsec` |
| [`CmdbVpnIpsecStats`](#cmdbvpnipsecstats) | 2 | `from fortios_api import CmdbVpnIpsecStats` |
| [`CmdbVpnIpsecTunnel`](#cmdbvpnipsectunnel) | 3 | `from fortios_api import CmdbVpnIpsecTunnel` |
| [`CmdbVpnSsl`](#cmdbvpnssl) | 2 | `from fortios_api import CmdbVpnSsl` |
| [`CmdbVpnSslWeb`](#cmdbvpnsslweb) | 4 | `from fortios_api import CmdbVpnSslWeb` |
| [`CmdbVpnStatus`](#cmdbvpnstatus) | 2 | `from fortios_api import CmdbVpnStatus` |
| [`CmdbVpnStatusSsl`](#cmdbvpnstatusssl) | 1 | `from fortios_api import CmdbVpnStatusSsl` |
| [`CmdbWaf`](#cmdbwaf) | 4 | `from fortios_api import CmdbWaf` |
| [`CmdbWanopt`](#cmdbwanopt) | 8 | `from fortios_api import CmdbWanopt` |
| [`CmdbWebProxy`](#cmdbwebproxy) | 10 | `from fortios_api import CmdbWebProxy` |
| [`CmdbWebfilter`](#cmdbwebfilter) | 19 | `from fortios_api import CmdbWebfilter` |
| [`CmdbWirelessController`](#cmdbwirelesscontroller) | 36 | `from fortios_api import CmdbWirelessController` |
| [`CmdbWirelessControllerHotspot20`](#cmdbwirelesscontrollerhotspot20) | 17 | `from fortios_api import CmdbWirelessControllerHotspot20` |
| [`CmdbZtna`](#cmdbztna) | 8 | `from fortios_api import CmdbZtna` |

### <a id="cmdbalertemail"></a>`CmdbAlertemail`

Configuration API (CMDB) endpoints for alertemail (/api/v2/cmdb/alertemail/*).

Import: `from fortios_api import CmdbAlertemail`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SETTING` | `/api/v2/cmdb/alertemail/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdbantivirus"></a>`CmdbAntivirus`

Configuration API (CMDB) endpoints for antivirus (/api/v2/cmdb/antivirus/*).

Import: `from fortios_api import CmdbAntivirus`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `EXEMPT_LIST` | `/api/v2/cmdb/antivirus/exempt-list` | `table` | `name` | `vdom` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/antivirus/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `QUARANTINE` | `/api/v2/cmdb/antivirus/quarantine` | `complex` | `-` | `vdom` | `utmgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/antivirus/settings` | `complex` | `-` | `vdom` | `utmgrp` | - |

### <a id="cmdbapplication"></a>`CmdbApplication`

Configuration API (CMDB) endpoints for application (/api/v2/cmdb/application/*).

Import: `from fortios_api import CmdbApplication`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CLASSIFICATION` | `/api/v2/cmdb/application/classification` | `table` | `name` | `vdom` | `utmgrp` | - |
| `CLASSIFICATION_RULE` | `/api/v2/cmdb/application/classification-rule` | `table` | `id` | `vdom` | `utmgrp` | - |
| `CLASSIFICATION_SCOPE` | `/api/v2/cmdb/application/classification-scope` | `table` | `name` | `vdom` | `utmgrp` | - |
| `CLASSIFICATION_SETTINGS` | `/api/v2/cmdb/application/classification-settings` | `complex` | `-` | `vdom` | `utmgrp` | - |
| `CUSTOM` | `/api/v2/cmdb/application/custom` | `table` | `tag` | `vdom` | `utmgrp` | - |
| `GROUP` | `/api/v2/cmdb/application/group` | `table` | `name` | `vdom` | `utmgrp` | - |
| `LIST` | `/api/v2/cmdb/application/list` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `NAME` | `/api/v2/cmdb/application/name` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `RULE_SETTINGS` | `/api/v2/cmdb/application/rule-settings` | `table` | `id` | `vdom` | `utmgrp` | `readonly` |

### <a id="cmdbauthentication"></a>`CmdbAuthentication`

Configuration API (CMDB) endpoints for authentication (/api/v2/cmdb/authentication/*).

Import: `from fortios_api import CmdbAuthentication`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `RULE` | `/api/v2/cmdb/authentication/rule` | `table` | `name` | `vdom` | `authgrp` | - |
| `SCHEME` | `/api/v2/cmdb/authentication/scheme` | `table` | `name` | `vdom` | `authgrp` | - |
| `SETTING` | `/api/v2/cmdb/authentication/setting` | `complex` | `-` | `vdom` | `authgrp` | - |

### <a id="cmdbautomation"></a>`CmdbAutomation`

Configuration API (CMDB) endpoints for automation (/api/v2/cmdb/automation/*).

Import: `from fortios_api import CmdbAutomation`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SETTING` | `/api/v2/cmdb/automation/setting` | `complex` | `-` | `global` | `sysgrp` | - |

### <a id="cmdbcasb"></a>`CmdbCasb`

Configuration API (CMDB) endpoints for casb (/api/v2/cmdb/casb/*).

Import: `from fortios_api import CmdbCasb`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ATTRIBUTE_MATCH` | `/api/v2/cmdb/casb/attribute-match` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROFILE` | `/api/v2/cmdb/casb/profile` | `table` | `name` | `vdom` | `fwgrp` | - |
| `SAAS_APPLICATION` | `/api/v2/cmdb/casb/saas-application` | `table` | `name` | `global-vdom` | `fwgrp` | - |
| `USER_ACTIVITY` | `/api/v2/cmdb/casb/user-activity` | `table` | `name` | `global-vdom` | `fwgrp` | - |

### <a id="cmdbcertificate"></a>`CmdbCertificate`

Configuration API (CMDB) endpoints for certificate (/api/v2/cmdb/certificate/*).

Import: `from fortios_api import CmdbCertificate`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CA` | `/api/v2/cmdb/certificate/ca` | `table` | `name` | `global` | `vpngrp` | - |
| `CRL` | `/api/v2/cmdb/certificate/crl` | `table` | `name` | `global` | `vpngrp` | - |
| `HSM_LOCAL` | `/api/v2/cmdb/certificate/hsm-local` | `table` | `name` | `global` | `vpngrp` | - |
| `LOCAL` | `/api/v2/cmdb/certificate/local` | `table` | `name` | `global` | `vpngrp` | - |
| `REMOTE` | `/api/v2/cmdb/certificate/remote` | `table` | `name` | `global` | `vpngrp` | - |

### <a id="cmdbdiameterfilter"></a>`CmdbDiameterFilter`

Configuration API (CMDB) endpoints for diameter-filter (/api/v2/cmdb/diameter-filter/*).

Import: `from fortios_api import CmdbDiameterFilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PROFILE` | `/api/v2/cmdb/diameter-filter/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |

### <a id="cmdbdlp"></a>`CmdbDlp`

Configuration API (CMDB) endpoints for dlp (/api/v2/cmdb/dlp/*).

Import: `from fortios_api import CmdbDlp`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DATA_TYPE` | `/api/v2/cmdb/dlp/data-type` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `DICTIONARY` | `/api/v2/cmdb/dlp/dictionary` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `EXACT_DATA_MATCH` | `/api/v2/cmdb/dlp/exact-data-match` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `FILEPATTERN` | `/api/v2/cmdb/dlp/filepattern` | `table` | `id` | `vdom` | `utmgrp` | - |
| `FP_DOC_SOURCE` | `/api/v2/cmdb/dlp/fp-doc-source` | `table` | `name` | `vdom` | `utmgrp` | - |
| `LABEL` | `/api/v2/cmdb/dlp/label` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/dlp/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `SENSITIVITY` | `/api/v2/cmdb/dlp/sensitivity` | `table` | `name` | `vdom` | `utmgrp` | - |
| `SENSOR` | `/api/v2/cmdb/dlp/sensor` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/dlp/settings` | `complex` | `-` | `global` | `utmgrp` | - |

### <a id="cmdbdnsfilter"></a>`CmdbDnsfilter`

Configuration API (CMDB) endpoints for dnsfilter (/api/v2/cmdb/dnsfilter/*).

Import: `from fortios_api import CmdbDnsfilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DOMAIN_FILTER` | `/api/v2/cmdb/dnsfilter/domain-filter` | `table` | `id` | `vdom` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/dnsfilter/profile` | `table` | `name` | `vdom` | `utmgrp` | - |

### <a id="cmdbdpdk"></a>`CmdbDpdk`

Configuration API (CMDB) endpoints for dpdk (/api/v2/cmdb/dpdk/*).

Import: `from fortios_api import CmdbDpdk`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CPUS` | `/api/v2/cmdb/dpdk/cpus` | `complex` | `-` | `global` | `secfabgrp` | - |
| `GLOBAL` | `/api/v2/cmdb/dpdk/global` | `complex` | `-` | `global` | `secfabgrp` | - |

### <a id="cmdbemailfilter"></a>`CmdbEmailfilter`

Configuration API (CMDB) endpoints for emailfilter (/api/v2/cmdb/emailfilter/*).

Import: `from fortios_api import CmdbEmailfilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `BLOCK_ALLOW_LIST` | `/api/v2/cmdb/emailfilter/block-allow-list` | `table` | `id` | `vdom` | `utmgrp` | - |
| `BWORD` | `/api/v2/cmdb/emailfilter/bword` | `table` | `id` | `vdom` | `utmgrp` | - |
| `DNSBL` | `/api/v2/cmdb/emailfilter/dnsbl` | `table` | `id` | `vdom` | `utmgrp` | - |
| `FORTISHIELD` | `/api/v2/cmdb/emailfilter/fortishield` | `complex` | `-` | `global` | `utmgrp` | - |
| `IPTRUST` | `/api/v2/cmdb/emailfilter/iptrust` | `table` | `id` | `vdom` | `utmgrp` | - |
| `MHEADER` | `/api/v2/cmdb/emailfilter/mheader` | `table` | `id` | `vdom` | `utmgrp` | - |
| `OPTIONS` | `/api/v2/cmdb/emailfilter/options` | `complex` | `-` | `global` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/emailfilter/profile` | `table` | `name` | `vdom` | `utmgrp` | - |

### <a id="cmdbendpointcontrol"></a>`CmdbEndpointControl`

Configuration API (CMDB) endpoints for endpoint-control (/api/v2/cmdb/endpoint-control/*).

Import: `from fortios_api import CmdbEndpointControl`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FCTEMS` | `/api/v2/cmdb/endpoint-control/fctems` | `table` | `ems-id` | `global` | `utmgrp` | - |
| `FCTEMS_OVERRIDE` | `/api/v2/cmdb/endpoint-control/fctems-override` | `table` | `ems-id` | `vdom` | `utmgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/endpoint-control/settings` | `complex` | `-` | `vdom` | `utmgrp` | - |

### <a id="cmdbextender"></a>`CmdbExtender`

Configuration API (CMDB) endpoints for extender (/api/v2/cmdb/extender/*).

Import: `from fortios_api import CmdbExtender`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `AUTHORIED_NO_RUNNING` | `/api/v2/cmdb/extender/authoried-no-running` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `DATACHANNEL_INFO` | `/api/v2/cmdb/extender/datachannel-info` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `EXTENDER_INFO` | `/api/v2/cmdb/extender/extender-info` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `FEXWAN` | `/api/v2/cmdb/extender/fexwan` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `LANEXTENSION_VDOM_STATUS` | `/api/v2/cmdb/extender/lanextension-vdom-status` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `LTE_CARRIER_BY_MCC_MNC` | `/api/v2/cmdb/extender/lte-carrier-by-mcc-mnc` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `LTE_CARRIER_LIST` | `/api/v2/cmdb/extender/lte-carrier-list` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `MODEM_STATUS` | `/api/v2/cmdb/extender/modem-status` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SESSION_DETAIL` | `/api/v2/cmdb/extender/session-detail` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SESSION_LIST_ALL` | `/api/v2/cmdb/extender/session-list-all` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SESSION_LIST_UNHEALTHY` | `/api/v2/cmdb/extender/session-list-unhealthy` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SESSION_SUMMARY` | `/api/v2/cmdb/extender/session-summary` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `STAGING_STATUS` | `/api/v2/cmdb/extender/staging-status` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SYS_INFO` | `/api/v2/cmdb/extender/sys-info` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |

### <a id="cmdbextensioncontroller"></a>`CmdbExtensionController`

Configuration API (CMDB) endpoints for extension-controller (/api/v2/cmdb/extension-controller/*).

Import: `from fortios_api import CmdbExtensionController`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DATAPLAN` | `/api/v2/cmdb/extension-controller/dataplan` | `table` | `name` | `vdom` | `sysgrp` | - |
| `EXTENDER` | `/api/v2/cmdb/extension-controller/extender` | `table` | `name` | `vdom` | `sysgrp` | - |
| `EXTENDER_PROFILE` | `/api/v2/cmdb/extension-controller/extender-profile` | `table` | `name` | `vdom` | `sysgrp` | - |
| `EXTENDER_VAP` | `/api/v2/cmdb/extension-controller/extender-vap` | `table` | `name` | `vdom` | `sysgrp` | - |
| `FORTIGATE` | `/api/v2/cmdb/extension-controller/fortigate` | `table` | `name` | `vdom` | `sysgrp` | - |
| `FORTIGATE_PROFILE` | `/api/v2/cmdb/extension-controller/fortigate-profile` | `table` | `name` | `vdom` | `sysgrp` | - |

### <a id="cmdbfilefilter"></a>`CmdbFileFilter`

Configuration API (CMDB) endpoints for file-filter (/api/v2/cmdb/file-filter/*).

Import: `from fortios_api import CmdbFileFilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PROFILE` | `/api/v2/cmdb/file-filter/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |

### <a id="cmdbfirewall"></a>`CmdbFirewall`

Configuration API (CMDB) endpoints for firewall (/api/v2/cmdb/firewall/*).

Import: `from fortios_api import CmdbFirewall`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ACCESS_PROXY_SSH_CLIENT_CERT` | `/api/v2/cmdb/firewall/access-proxy-ssh-client-cert` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ACCESS_PROXY_VIRTUAL_HOST` | `/api/v2/cmdb/firewall/access-proxy-virtual-host` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ADDRESS` | `/api/v2/cmdb/firewall/address` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ADDRESS6` | `/api/v2/cmdb/firewall/address6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ADDRESS6_TEMPLATE` | `/api/v2/cmdb/firewall/address6-template` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ADDRGRP` | `/api/v2/cmdb/firewall/addrgrp` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ADDRGRP6` | `/api/v2/cmdb/firewall/addrgrp6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `AUTH_PORTAL` | `/api/v2/cmdb/firewall/auth-portal` | `complex` | `-` | `vdom` | `fwgrp` | - |
| `CENTRAL_SNAT_MAP` | `/api/v2/cmdb/firewall/central-snat-map` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `CITY` | `/api/v2/cmdb/firewall/city` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `COUNTRY` | `/api/v2/cmdb/firewall/country` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `CUSTOM_TAG` | `/api/v2/cmdb/firewall/custom-tag` | `table` | `name` | `vdom` | `fwgrp` | - |
| `DECRYPTED_TRAFFIC_MIRROR` | `/api/v2/cmdb/firewall/decrypted-traffic-mirror` | `table` | `name` | `vdom` | `fwgrp` | - |
| `DNSTRANSLATION` | `/api/v2/cmdb/firewall/dnstranslation` | `table` | `id` | `vdom` | `fwgrp` | - |
| `DO_S_POLICY` | `/api/v2/cmdb/firewall/DoS-policy` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `DO_S_POLICY6` | `/api/v2/cmdb/firewall/DoS-policy6` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `GLOBAL` | `/api/v2/cmdb/firewall/global` | `complex` | `-` | `global` | `fwgrp` | - |
| `IDENTITY_BASED_ROUTE` | `/api/v2/cmdb/firewall/identity-based-route` | `table` | `name` | `vdom` | `fwgrp` | - |
| `INTERFACE_POLICY` | `/api/v2/cmdb/firewall/interface-policy` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `INTERFACE_POLICY6` | `/api/v2/cmdb/firewall/interface-policy6` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `INTERNET_SERVICE` | `/api/v2/cmdb/firewall/internet-service` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_ADDITION` | `/api/v2/cmdb/firewall/internet-service-addition` | `table` | `id` | `global` | `fwgrp` | - |
| `INTERNET_SERVICE_APPEND` | `/api/v2/cmdb/firewall/internet-service-append` | `complex` | `-` | `global` | `fwgrp` | - |
| `INTERNET_SERVICE_BOTNET` | `/api/v2/cmdb/firewall/internet-service-botnet` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_CUSTOM` | `/api/v2/cmdb/firewall/internet-service-custom` | `table` | `name` | `vdom` | `fwgrp` | - |
| `INTERNET_SERVICE_CUSTOM_GROUP` | `/api/v2/cmdb/firewall/internet-service-custom-group` | `table` | `name` | `vdom` | `fwgrp` | - |
| `INTERNET_SERVICE_DEFINITION` | `/api/v2/cmdb/firewall/internet-service-definition` | `table` | `id` | `global` | `fwgrp` | - |
| `INTERNET_SERVICE_EXTENSION` | `/api/v2/cmdb/firewall/internet-service-extension` | `table` | `id` | `vdom` | `fwgrp` | - |
| `INTERNET_SERVICE_FORTIGUARD` | `/api/v2/cmdb/firewall/internet-service-fortiguard` | `table` | `name` | `global` | `fwgrp` | - |
| `INTERNET_SERVICE_GROUP` | `/api/v2/cmdb/firewall/internet-service-group` | `table` | `name` | `vdom` | `fwgrp` | - |
| `INTERNET_SERVICE_IPBL_REASON` | `/api/v2/cmdb/firewall/internet-service-ipbl-reason` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_IPBL_VENDOR` | `/api/v2/cmdb/firewall/internet-service-ipbl-vendor` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_LIST` | `/api/v2/cmdb/firewall/internet-service-list` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_NAME` | `/api/v2/cmdb/firewall/internet-service-name` | `table` | `name` | `both` | `fwgrp` | - |
| `INTERNET_SERVICE_OWNER` | `/api/v2/cmdb/firewall/internet-service-owner` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_REPUTATION` | `/api/v2/cmdb/firewall/internet-service-reputation` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_SLD` | `/api/v2/cmdb/firewall/internet-service-sld` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `INTERNET_SERVICE_SUBAPP` | `/api/v2/cmdb/firewall/internet-service-subapp` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `IPPOOL` | `/api/v2/cmdb/firewall/ippool` | `table` | `name` | `vdom` | `fwgrp` | - |
| `IPPOOL6` | `/api/v2/cmdb/firewall/ippool6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `IPV6_EH_FILTER` | `/api/v2/cmdb/firewall/ipv6-eh-filter` | `complex` | `-` | `global` | `fwgrp` | - |
| `IP_TRANSLATION` | `/api/v2/cmdb/firewall/ip-translation` | `table` | `transid` | `vdom` | `fwgrp` | - |
| `LDB_MONITOR` | `/api/v2/cmdb/firewall/ldb-monitor` | `table` | `name` | `vdom` | `fwgrp` | - |
| `LOCAL_IN_POLICY` | `/api/v2/cmdb/firewall/local-in-policy` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `LOCAL_IN_POLICY6` | `/api/v2/cmdb/firewall/local-in-policy6` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `MULTICAST_ADDRESS` | `/api/v2/cmdb/firewall/multicast-address` | `table` | `name` | `vdom` | `fwgrp` | - |
| `MULTICAST_ADDRESS6` | `/api/v2/cmdb/firewall/multicast-address6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `MULTICAST_POLICY` | `/api/v2/cmdb/firewall/multicast-policy` | `table` | `id` | `vdom` | `fwgrp` | - |
| `MULTICAST_POLICY6` | `/api/v2/cmdb/firewall/multicast-policy6` | `table` | `id` | `vdom` | `fwgrp` | - |
| `NETWORK_SERVICE_DYNAMIC` | `/api/v2/cmdb/firewall/network-service-dynamic` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ON_DEMAND_SNIFFER` | `/api/v2/cmdb/firewall/on-demand-sniffer` | `table` | `name` | `vdom` | `netgrp` | - |
| `POLICY` | `/api/v2/cmdb/firewall/policy` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `PROFILE_GROUP` | `/api/v2/cmdb/firewall/profile-group` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROFILE_PROTOCOL_OPTIONS` | `/api/v2/cmdb/firewall/profile-protocol-options` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROUTE` | `/api/v2/cmdb/firewall/proute` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |
| `PROUTE6` | `/api/v2/cmdb/firewall/proute6` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |
| `PROXY_ADDRESS` | `/api/v2/cmdb/firewall/proxy-address` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROXY_ADDRESS6` | `/api/v2/cmdb/firewall/proxy-address6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROXY_ADDRGRP` | `/api/v2/cmdb/firewall/proxy-addrgrp` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROXY_ADDRGRP6` | `/api/v2/cmdb/firewall/proxy-addrgrp6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `PROXY_POLICY` | `/api/v2/cmdb/firewall/proxy-policy` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `REGION` | `/api/v2/cmdb/firewall/region` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `SECURITY_POLICY` | `/api/v2/cmdb/firewall/security-policy` | `table` | `policyid` | `vdom` | `fwgrp` | - |
| `SHAPING_POLICY` | `/api/v2/cmdb/firewall/shaping-policy` | `table` | `id` | `vdom` | `fwgrp` | - |
| `SHAPING_PROFILE` | `/api/v2/cmdb/firewall/shaping-profile` | `table` | `profile-name` | `vdom` | `fwgrp` | - |
| `SNIFFER` | `/api/v2/cmdb/firewall/sniffer` | `table` | `id` | `vdom` | `netgrp` | - |
| `SSL_SERVER` | `/api/v2/cmdb/firewall/ssl-server` | `table` | `name` | `vdom` | `fwgrp` | - |
| `SSL_SSH_PROFILE` | `/api/v2/cmdb/firewall/ssl-ssh-profile` | `table` | `name` | `vdom` | `fwgrp` | - |
| `TRAFFIC_CLASS` | `/api/v2/cmdb/firewall/traffic-class` | `table` | `class-id` | `vdom` | `fwgrp` | - |
| `TTL_POLICY` | `/api/v2/cmdb/firewall/ttl-policy` | `table` | `id` | `vdom` | `fwgrp` | - |
| `VENDOR_MAC` | `/api/v2/cmdb/firewall/vendor-mac` | `table` | `id` | `global` | `fwgrp` | `readonly` |
| `VENDOR_MAC_SUMMARY` | `/api/v2/cmdb/firewall/vendor-mac-summary` | `complex` | `-` | `global` | `fwgrp` | `readonly` |
| `VIP` | `/api/v2/cmdb/firewall/vip` | `table` | `name` | `vdom` | `fwgrp` | - |
| `VIP6` | `/api/v2/cmdb/firewall/vip6` | `table` | `name` | `vdom` | `fwgrp` | - |
| `VIPGRP` | `/api/v2/cmdb/firewall/vipgrp` | `table` | `name` | `vdom` | `fwgrp` | - |
| `VIPGRP6` | `/api/v2/cmdb/firewall/vipgrp6` | `table` | `name` | `vdom` | `fwgrp` | - |

### <a id="cmdbfirewallipmacbinding"></a>`CmdbFirewallIpmacbinding`

Configuration API (CMDB) endpoints for firewall.ipmacbinding (/api/v2/cmdb/firewall.ipmacbinding/*).

Import: `from fortios_api import CmdbFirewallIpmacbinding`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SETTING` | `/api/v2/cmdb/firewall.ipmacbinding/setting` | `complex` | `-` | `vdom` | `fwgrp` | - |
| `TABLE` | `/api/v2/cmdb/firewall.ipmacbinding/table` | `table` | `seq-num` | `vdom` | `fwgrp` | - |

### <a id="cmdbfirewalliprope"></a>`CmdbFirewallIprope`

Configuration API (CMDB) endpoints for firewall.iprope (/api/v2/cmdb/firewall.iprope/*).

Import: `from fortios_api import CmdbFirewallIprope`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LIST` | `/api/v2/cmdb/firewall.iprope/list` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |

### <a id="cmdbfirewallipropeappctrl"></a>`CmdbFirewallIpropeAppctrl`

Configuration API (CMDB) endpoints for firewall.iprope.appctrl (/api/v2/cmdb/firewall.iprope.appctrl/*).

Import: `from fortios_api import CmdbFirewallIpropeAppctrl`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LIST` | `/api/v2/cmdb/firewall.iprope.appctrl/list` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |
| `STATUS` | `/api/v2/cmdb/firewall.iprope.appctrl/status` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |

### <a id="cmdbfirewallschedule"></a>`CmdbFirewallSchedule`

Configuration API (CMDB) endpoints for firewall.schedule (/api/v2/cmdb/firewall.schedule/*).

Import: `from fortios_api import CmdbFirewallSchedule`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `GROUP` | `/api/v2/cmdb/firewall.schedule/group` | `table` | `name` | `vdom` | `fwgrp` | - |
| `ONETIME` | `/api/v2/cmdb/firewall.schedule/onetime` | `table` | `name` | `vdom` | `fwgrp` | - |
| `RECURRING` | `/api/v2/cmdb/firewall.schedule/recurring` | `table` | `name` | `vdom` | `fwgrp` | - |

### <a id="cmdbfirewallservice"></a>`CmdbFirewallService`

Configuration API (CMDB) endpoints for firewall.service (/api/v2/cmdb/firewall.service/*).

Import: `from fortios_api import CmdbFirewallService`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CATEGORY` | `/api/v2/cmdb/firewall.service/category` | `table` | `name` | `vdom` | `fwgrp` | - |
| `CUSTOM` | `/api/v2/cmdb/firewall.service/custom` | `table` | `name` | `vdom` | `fwgrp` | - |
| `GROUP` | `/api/v2/cmdb/firewall.service/group` | `table` | `name` | `vdom` | `fwgrp` | - |

### <a id="cmdbfirewallshaper"></a>`CmdbFirewallShaper`

Configuration API (CMDB) endpoints for firewall.shaper (/api/v2/cmdb/firewall.shaper/*).

Import: `from fortios_api import CmdbFirewallShaper`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PER_IP` | `/api/v2/cmdb/firewall.shaper/per-ip` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |
| `PER_IP_SHAPER` | `/api/v2/cmdb/firewall.shaper/per-ip-shaper` | `table` | `name` | `vdom` | `fwgrp` | - |
| `TRAFFIC` | `/api/v2/cmdb/firewall.shaper/traffic` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |
| `TRAFFIC_SHAPER` | `/api/v2/cmdb/firewall.shaper/traffic-shaper` | `table` | `name` | `vdom` | `fwgrp` | - |

### <a id="cmdbfirewallssh"></a>`CmdbFirewallSsh`

Configuration API (CMDB) endpoints for firewall.ssh (/api/v2/cmdb/firewall.ssh/*).

Import: `from fortios_api import CmdbFirewallSsh`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `HOST_KEY` | `/api/v2/cmdb/firewall.ssh/host-key` | `table` | `name` | `vdom` | `fwgrp` | - |
| `LOCAL_CA` | `/api/v2/cmdb/firewall.ssh/local-ca` | `table` | `name` | `global-vdom` | `fwgrp` | - |
| `LOCAL_KEY` | `/api/v2/cmdb/firewall.ssh/local-key` | `table` | `name` | `global-vdom` | `fwgrp` | - |
| `SETTING` | `/api/v2/cmdb/firewall.ssh/setting` | `complex` | `-` | `vdom` | `fwgrp` | - |

### <a id="cmdbfirewallssl"></a>`CmdbFirewallSsl`

Configuration API (CMDB) endpoints for firewall.ssl (/api/v2/cmdb/firewall.ssl/*).

Import: `from fortios_api import CmdbFirewallSsl`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SETTING` | `/api/v2/cmdb/firewall.ssl/setting` | `complex` | `-` | `global` | `fwgrp` | - |

### <a id="cmdbfirewallwildcardfqdn"></a>`CmdbFirewallWildcardFqdn`

Configuration API (CMDB) endpoints for firewall.wildcard-fqdn (/api/v2/cmdb/firewall.wildcard-fqdn/*).

Import: `from fortios_api import CmdbFirewallWildcardFqdn`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CUSTOM` | `/api/v2/cmdb/firewall.wildcard-fqdn/custom` | `table` | `name` | `global-vdom` | `fwgrp` | - |
| `GROUP` | `/api/v2/cmdb/firewall.wildcard-fqdn/group` | `table` | `name` | `vdom` | `fwgrp` | - |

### <a id="cmdbftpproxy"></a>`CmdbFtpProxy`

Configuration API (CMDB) endpoints for ftp-proxy (/api/v2/cmdb/ftp-proxy/*).

Import: `from fortios_api import CmdbFtpProxy`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `EXPLICIT` | `/api/v2/cmdb/ftp-proxy/explicit` | `complex` | `-` | `vdom` | `netgrp` | - |

### <a id="cmdbguinotifications"></a>`CmdbGuiNotifications`

Configuration API (CMDB) endpoints for gui-notifications (/api/v2/cmdb/gui-notifications/*).

Import: `from fortios_api import CmdbGuiNotifications`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `EVENT_ALERTS` | `/api/v2/cmdb/gui-notifications/event-alerts` | `table` | `name` | `global` | `sysgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/gui-notifications/settings` | `complex` | `-` | `global` | `sysgrp` | - |

### <a id="cmdbhardware"></a>`CmdbHardware`

Configuration API (CMDB) endpoints for hardware (/api/v2/cmdb/hardware/*).

Import: `from fortios_api import CmdbHardware`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CPU` | `/api/v2/cmdb/hardware/cpu` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `MEMORY` | `/api/v2/cmdb/hardware/memory` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `NIC` | `/api/v2/cmdb/hardware/nic` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `STATUS` | `/api/v2/cmdb/hardware/status` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbicap"></a>`CmdbIcap`

Configuration API (CMDB) endpoints for icap (/api/v2/cmdb/icap/*).

Import: `from fortios_api import CmdbIcap`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LOCAL_SERVER` | `/api/v2/cmdb/icap/local-server` | `table` | `icap-server-id` | `vdom` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/icap/profile` | `table` | `name` | `vdom` | `utmgrp` | - |
| `SERVER` | `/api/v2/cmdb/icap/server` | `table` | `name` | `vdom` | `utmgrp` | - |
| `SERVER_GROUP` | `/api/v2/cmdb/icap/server-group` | `table` | `name` | `vdom` | `utmgrp` | - |

### <a id="cmdbips"></a>`CmdbIps`

Configuration API (CMDB) endpoints for ips (/api/v2/cmdb/ips/*).

Import: `from fortios_api import CmdbIps`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CUSTOM` | `/api/v2/cmdb/ips/custom` | `table` | `tag` | `vdom` | `utmgrp` | - |
| `DECODER` | `/api/v2/cmdb/ips/decoder` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `GLOBAL` | `/api/v2/cmdb/ips/global` | `complex` | `-` | `global` | `utmgrp` | - |
| `RULE` | `/api/v2/cmdb/ips/rule` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `RULE_SETTINGS` | `/api/v2/cmdb/ips/rule-settings` | `table` | `id` | `vdom` | `utmgrp` | `readonly` |
| `SENSOR` | `/api/v2/cmdb/ips/sensor` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `SESSION` | `/api/v2/cmdb/ips/session` | `complex` | `-` | `vdom` | `utmgrp` | `readonly` |
| `SETTINGS` | `/api/v2/cmdb/ips/settings` | `complex` | `-` | `vdom` | `utmgrp` | - |
| `VIEW_MAP` | `/api/v2/cmdb/ips/view-map` | `table` | `id` | `both` | `utmgrp` | `readonly` |

### <a id="cmdbipsec"></a>`CmdbIpsec`

Configuration API (CMDB) endpoints for ipsec (/api/v2/cmdb/ipsec/*).

Import: `from fortios_api import CmdbIpsec`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `TUNNEL` | `/api/v2/cmdb/ipsec/tunnel` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbl2vpnevpn"></a>`CmdbL2vpnEvpn`

Configuration API (CMDB) endpoints for l2vpn.evpn (/api/v2/cmdb/l2vpn.evpn/*).

Import: `from fortios_api import CmdbL2vpnEvpn`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DEFAULT_GATEWAY` | `/api/v2/cmdb/l2vpn.evpn/default-gateway` | `complex` | `-` | `vdom` | `secfabgrp` | `readonly` |
| `INSTANCE` | `/api/v2/cmdb/l2vpn.evpn/instance` | `complex` | `-` | `vdom` | `secfabgrp` | `readonly` |
| `TABLE` | `/api/v2/cmdb/l2vpn.evpn/table` | `complex` | `-` | `vdom` | `secfabgrp` | `readonly` |

### <a id="cmdblog"></a>`CmdbLog`

Configuration API (CMDB) endpoints for log (/api/v2/cmdb/log/*).

Import: `from fortios_api import CmdbLog`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CUSTOM_FIELD` | `/api/v2/cmdb/log/custom-field` | `table` | `id` | `vdom` | `loggrp` | - |
| `CUSTOM_FORMAT` | `/api/v2/cmdb/log/custom-format` | `table` | `name` | `global` | `loggrp` | - |
| `EVENTFILTER` | `/api/v2/cmdb/log/eventfilter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `GUI_DISPLAY` | `/api/v2/cmdb/log/gui-display` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log/setting` | `complex` | `-` | `vdom` | `loggrp` | - |
| `THREAT_WEIGHT` | `/api/v2/cmdb/log/threat-weight` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblogdisk"></a>`CmdbLogDisk`

Configuration API (CMDB) endpoints for log.disk (/api/v2/cmdb/log.disk/*).

Import: `from fortios_api import CmdbLogDisk`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.disk/filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.disk/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblogfortianalyzer"></a>`CmdbLogFortianalyzer`

Configuration API (CMDB) endpoints for log.fortianalyzer (/api/v2/cmdb/log.fortianalyzer/*).

Import: `from fortios_api import CmdbLogFortianalyzer`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.fortianalyzer/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.fortianalyzer/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.fortianalyzer/override-setting` | `complex` | `-` | `vdom` | `secfabgrp` | - |
| `SETTING` | `/api/v2/cmdb/log.fortianalyzer/setting` | `complex` | `-` | `global` | `secfabgrp` | - |

### <a id="cmdblogfortianalyzer2"></a>`CmdbLogFortianalyzer2`

Configuration API (CMDB) endpoints for log.fortianalyzer2 (/api/v2/cmdb/log.fortianalyzer2/*).

Import: `from fortios_api import CmdbLogFortianalyzer2`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.fortianalyzer2/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.fortianalyzer2/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.fortianalyzer2/override-setting` | `complex` | `-` | `vdom` | `secfabgrp` | - |
| `SETTING` | `/api/v2/cmdb/log.fortianalyzer2/setting` | `complex` | `-` | `global` | `secfabgrp` | - |

### <a id="cmdblogfortianalyzer3"></a>`CmdbLogFortianalyzer3`

Configuration API (CMDB) endpoints for log.fortianalyzer3 (/api/v2/cmdb/log.fortianalyzer3/*).

Import: `from fortios_api import CmdbLogFortianalyzer3`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.fortianalyzer3/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.fortianalyzer3/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.fortianalyzer3/override-setting` | `complex` | `-` | `vdom` | `secfabgrp` | - |
| `SETTING` | `/api/v2/cmdb/log.fortianalyzer3/setting` | `complex` | `-` | `global` | `secfabgrp` | - |

### <a id="cmdblogfortianalyzercloud"></a>`CmdbLogFortianalyzerCloud`

Configuration API (CMDB) endpoints for log.fortianalyzer-cloud (/api/v2/cmdb/log.fortianalyzer-cloud/*).

Import: `from fortios_api import CmdbLogFortianalyzerCloud`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.fortianalyzer-cloud/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.fortianalyzer-cloud/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.fortianalyzer-cloud/override-setting` | `complex` | `-` | `vdom` | `secfabgrp` | - |
| `SETTING` | `/api/v2/cmdb/log.fortianalyzer-cloud/setting` | `complex` | `-` | `global` | `secfabgrp` | - |

### <a id="cmdblogfortiguard"></a>`CmdbLogFortiguard`

Configuration API (CMDB) endpoints for log.fortiguard (/api/v2/cmdb/log.fortiguard/*).

Import: `from fortios_api import CmdbLogFortiguard`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.fortiguard/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.fortiguard/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.fortiguard/override-setting` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.fortiguard/setting` | `complex` | `-` | `global` | `loggrp` | - |

### <a id="cmdblogmemory"></a>`CmdbLogMemory`

Configuration API (CMDB) endpoints for log.memory (/api/v2/cmdb/log.memory/*).

Import: `from fortios_api import CmdbLogMemory`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.memory/filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `GLOBAL_SETTING` | `/api/v2/cmdb/log.memory/global-setting` | `complex` | `-` | `global` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.memory/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblognulldevice"></a>`CmdbLogNullDevice`

Configuration API (CMDB) endpoints for log.null-device (/api/v2/cmdb/log.null-device/*).

Import: `from fortios_api import CmdbLogNullDevice`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.null-device/filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.null-device/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblogsyslogd"></a>`CmdbLogSyslogd`

Configuration API (CMDB) endpoints for log.syslogd (/api/v2/cmdb/log.syslogd/*).

Import: `from fortios_api import CmdbLogSyslogd`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.syslogd/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.syslogd/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.syslogd/override-setting` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.syslogd/setting` | `complex` | `-` | `global` | `loggrp` | - |

### <a id="cmdblogsyslogd2"></a>`CmdbLogSyslogd2`

Configuration API (CMDB) endpoints for log.syslogd2 (/api/v2/cmdb/log.syslogd2/*).

Import: `from fortios_api import CmdbLogSyslogd2`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.syslogd2/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.syslogd2/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.syslogd2/override-setting` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.syslogd2/setting` | `complex` | `-` | `global` | `loggrp` | - |

### <a id="cmdblogsyslogd3"></a>`CmdbLogSyslogd3`

Configuration API (CMDB) endpoints for log.syslogd3 (/api/v2/cmdb/log.syslogd3/*).

Import: `from fortios_api import CmdbLogSyslogd3`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.syslogd3/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.syslogd3/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.syslogd3/override-setting` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.syslogd3/setting` | `complex` | `-` | `global` | `loggrp` | - |

### <a id="cmdblogsyslogd4"></a>`CmdbLogSyslogd4`

Configuration API (CMDB) endpoints for log.syslogd4 (/api/v2/cmdb/log.syslogd4/*).

Import: `from fortios_api import CmdbLogSyslogd4`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.syslogd4/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `OVERRIDE_FILTER` | `/api/v2/cmdb/log.syslogd4/override-filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `OVERRIDE_SETTING` | `/api/v2/cmdb/log.syslogd4/override-setting` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.syslogd4/setting` | `complex` | `-` | `global` | `loggrp` | - |

### <a id="cmdblogtacacsaccounting"></a>`CmdbLogTacacsAccounting`

Configuration API (CMDB) endpoints for log.tacacs+accounting (/api/v2/cmdb/log.tacacs+accounting/*).

Import: `from fortios_api import CmdbLogTacacsAccounting`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.tacacs+accounting/filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.tacacs+accounting/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblogtacacsaccounting2"></a>`CmdbLogTacacsAccounting2`

Configuration API (CMDB) endpoints for log.tacacs+accounting2 (/api/v2/cmdb/log.tacacs+accounting2/*).

Import: `from fortios_api import CmdbLogTacacsAccounting2`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.tacacs+accounting2/filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.tacacs+accounting2/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblogtacacsaccounting3"></a>`CmdbLogTacacsAccounting3`

Configuration API (CMDB) endpoints for log.tacacs+accounting3 (/api/v2/cmdb/log.tacacs+accounting3/*).

Import: `from fortios_api import CmdbLogTacacsAccounting3`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.tacacs+accounting3/filter` | `complex` | `-` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.tacacs+accounting3/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdblogwebtrends"></a>`CmdbLogWebtrends`

Configuration API (CMDB) endpoints for log.webtrends (/api/v2/cmdb/log.webtrends/*).

Import: `from fortios_api import CmdbLogWebtrends`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FILTER` | `/api/v2/cmdb/log.webtrends/filter` | `complex` | `-` | `global` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/log.webtrends/setting` | `complex` | `-` | `global` | `loggrp` | - |

### <a id="cmdbmgmtdata"></a>`CmdbMgmtData`

Configuration API (CMDB) endpoints for mgmt-data (/api/v2/cmdb/mgmt-data/*).

Import: `from fortios_api import CmdbMgmtData`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/mgmt-data/status` | `complex` | `-` | `both` | `sysgrp` | `readonly` |

### <a id="cmdbnsxt"></a>`CmdbNsxt`

Configuration API (CMDB) endpoints for nsxt (/api/v2/cmdb/nsxt/*).

Import: `from fortios_api import CmdbNsxt`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SERVICE_CHAIN` | `/api/v2/cmdb/nsxt/service-chain` | `table` | `id` | `global` | `sysgrp` | - |
| `SETTING` | `/api/v2/cmdb/nsxt/setting` | `complex` | `-` | `global` | `sysgrp` | - |

### <a id="cmdboaas"></a>`CmdbOaas`

Configuration API (CMDB) endpoints for oaas (/api/v2/cmdb/oaas/*).

Import: `from fortios_api import CmdbOaas`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/oaas/status` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |

### <a id="cmdbreport"></a>`CmdbReport`

Configuration API (CMDB) endpoints for report (/api/v2/cmdb/report/*).

Import: `from fortios_api import CmdbReport`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LAYOUT` | `/api/v2/cmdb/report/layout` | `table` | `name` | `vdom` | `loggrp` | - |
| `SETTING` | `/api/v2/cmdb/report/setting` | `complex` | `-` | `vdom` | `loggrp` | - |

### <a id="cmdbreportsql"></a>`CmdbReportSql`

Configuration API (CMDB) endpoints for report.sql (/api/v2/cmdb/report.sql/*).

Import: `from fortios_api import CmdbReportSql`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/report.sql/status` | `complex` | `-` | `vdom` | `loggrp` | `readonly` |

### <a id="cmdbrouter"></a>`CmdbRouter`

Configuration API (CMDB) endpoints for router (/api/v2/cmdb/router/*).

Import: `from fortios_api import CmdbRouter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ACCESS_LIST` | `/api/v2/cmdb/router/access-list` | `table` | `name` | `vdom` | `netgrp` | - |
| `ACCESS_LIST6` | `/api/v2/cmdb/router/access-list6` | `table` | `name` | `vdom` | `netgrp` | - |
| `ASPATH_LIST` | `/api/v2/cmdb/router/aspath-list` | `table` | `name` | `vdom` | `netgrp` | - |
| `AUTH_PATH` | `/api/v2/cmdb/router/auth-path` | `table` | `name` | `vdom` | `netgrp` | - |
| `BFD` | `/api/v2/cmdb/router/bfd` | `complex` | `-` | `vdom` | `netgrp` | - |
| `BFD6` | `/api/v2/cmdb/router/bfd6` | `complex` | `-` | `vdom` | `netgrp` | - |
| `BGP` | `/api/v2/cmdb/router/bgp` | `complex` | `-` | `vdom` | `netgrp` | - |
| `COMMUNITY_LIST` | `/api/v2/cmdb/router/community-list` | `table` | `name` | `vdom` | `netgrp` | - |
| `EXTCOMMUNITY_LIST` | `/api/v2/cmdb/router/extcommunity-list` | `table` | `name` | `vdom` | `netgrp` | - |
| `INFO6` | `/api/v2/cmdb/router/info6` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `ISIS` | `/api/v2/cmdb/router/isis` | `complex` | `-` | `vdom` | `netgrp` | - |
| `KEY_CHAIN` | `/api/v2/cmdb/router/key-chain` | `table` | `name` | `vdom` | `netgrp` | - |
| `LARGECOMMUNITY_LIST` | `/api/v2/cmdb/router/largecommunity-list` | `table` | `name` | `vdom` | `netgrp` | - |
| `MULTICAST` | `/api/v2/cmdb/router/multicast` | `complex` | `-` | `vdom` | `netgrp` | - |
| `MULTICAST6` | `/api/v2/cmdb/router/multicast6` | `complex` | `-` | `vdom` | `netgrp` | - |
| `MULTICAST6_FLOW` | `/api/v2/cmdb/router/multicast6-flow` | `table` | `name` | `vdom` | `netgrp` | - |
| `MULTICAST_FLOW` | `/api/v2/cmdb/router/multicast-flow` | `table` | `name` | `vdom` | `netgrp` | - |
| `OSPF` | `/api/v2/cmdb/router/ospf` | `complex` | `-` | `vdom` | `netgrp` | - |
| `OSPF6` | `/api/v2/cmdb/router/ospf6` | `complex` | `-` | `vdom` | `netgrp` | - |
| `POLICY` | `/api/v2/cmdb/router/policy` | `table` | `seq-num` | `vdom` | `netgrp` | - |
| `POLICY6` | `/api/v2/cmdb/router/policy6` | `table` | `seq-num` | `vdom` | `netgrp` | - |
| `PREFIX_LIST` | `/api/v2/cmdb/router/prefix-list` | `table` | `name` | `vdom` | `netgrp` | - |
| `PREFIX_LIST6` | `/api/v2/cmdb/router/prefix-list6` | `table` | `name` | `vdom` | `netgrp` | - |
| `RIP` | `/api/v2/cmdb/router/rip` | `complex` | `-` | `vdom` | `netgrp` | - |
| `RIPNG` | `/api/v2/cmdb/router/ripng` | `complex` | `-` | `vdom` | `netgrp` | - |
| `ROUTE_MAP` | `/api/v2/cmdb/router/route-map` | `table` | `name` | `vdom` | `netgrp` | - |
| `SETTING` | `/api/v2/cmdb/router/setting` | `complex` | `-` | `vdom` | `netgrp` | - |
| `STATIC` | `/api/v2/cmdb/router/static` | `table` | `seq-num` | `vdom` | `netgrp` | - |
| `STATIC6` | `/api/v2/cmdb/router/static6` | `table` | `seq-num` | `vdom` | `netgrp` | - |
| `VRF` | `/api/v2/cmdb/router/vrf` | `table` | `id` | `vdom` | `netgrp` | - |

### <a id="cmdbrouterinfo"></a>`CmdbRouterInfo`

Configuration API (CMDB) endpoints for router.info (/api/v2/cmdb/router.info/*).

Import: `from fortios_api import CmdbRouterInfo`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `BFD` | `/api/v2/cmdb/router.info/bfd` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `BGP` | `/api/v2/cmdb/router.info/bgp` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `FILTER` | `/api/v2/cmdb/router.info/filter` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `ISIS` | `/api/v2/cmdb/router.info/isis` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `KERNEL` | `/api/v2/cmdb/router.info/kernel` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `MULTICAST` | `/api/v2/cmdb/router.info/multicast` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `OSPF` | `/api/v2/cmdb/router.info/ospf` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `PROTOCOLS` | `/api/v2/cmdb/router.info/protocols` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `RIP` | `/api/v2/cmdb/router.info/rip` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `ROUTING_TABLE` | `/api/v2/cmdb/router.info/routing-table` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `VRRP` | `/api/v2/cmdb/router.info/vrrp` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |

### <a id="cmdbrule"></a>`CmdbRule`

Configuration API (CMDB) endpoints for rule (/api/v2/cmdb/rule/*).

Import: `from fortios_api import CmdbRule`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `FMWP` | `/api/v2/cmdb/rule/fmwp` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `IOTD` | `/api/v2/cmdb/rule/iotd` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `OTDT` | `/api/v2/cmdb/rule/otdt` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `OTVP` | `/api/v2/cmdb/rule/otvp` | `table` | `name` | `global` | `utmgrp` | `readonly` |

### <a id="cmdbsctpfilter"></a>`CmdbSctpFilter`

Configuration API (CMDB) endpoints for sctp-filter (/api/v2/cmdb/sctp-filter/*).

Import: `from fortios_api import CmdbSctpFilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PROFILE` | `/api/v2/cmdb/sctp-filter/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |

### <a id="cmdbsshfilter"></a>`CmdbSshFilter`

Configuration API (CMDB) endpoints for ssh-filter (/api/v2/cmdb/ssh-filter/*).

Import: `from fortios_api import CmdbSshFilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PROFILE` | `/api/v2/cmdb/ssh-filter/profile` | `table` | `name` | `vdom` | `utmgrp` | - |

### <a id="cmdbswitchcontroller"></a>`CmdbSwitchController`

Configuration API (CMDB) endpoints for switch-controller (/api/v2/cmdb/switch-controller/*).

Import: `from fortios_api import CmdbSwitchController`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CUSTOM_COMMAND` | `/api/v2/cmdb/switch-controller/custom-command` | `table` | `command-name` | `vdom` | `wifi` | - |
| `DYNAMIC_PORT_POLICY` | `/api/v2/cmdb/switch-controller/dynamic-port-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `EP_802_1_X_SETTINGS` | `/api/v2/cmdb/switch-controller/802-1X-settings` | `complex` | `-` | `vdom` | `wifi` | - |
| `FLOW_TRACKING` | `/api/v2/cmdb/switch-controller/flow-tracking` | `complex` | `-` | `vdom` | `wifi` | - |
| `FORTILINK_SETTINGS` | `/api/v2/cmdb/switch-controller/fortilink-settings` | `table` | `name` | `vdom` | `wifi` | - |
| `GLOBAL` | `/api/v2/cmdb/switch-controller/global` | `complex` | `-` | `vdom` | `wifi` | - |
| `IGMP_SNOOPING` | `/api/v2/cmdb/switch-controller/igmp-snooping` | `complex` | `-` | `vdom` | `wifi` | - |
| `IGMP_SNOOPING_STATIC_GROUP` | `/api/v2/cmdb/switch-controller/igmp-snooping-static-group` | `table` | `name` | `vdom` | `wifi` | - |
| `IP_SOURCE_GUARD_LOG` | `/api/v2/cmdb/switch-controller/ip-source-guard-log` | `complex` | `-` | `vdom` | `wifi` | - |
| `LLDP_PROFILE` | `/api/v2/cmdb/switch-controller/lldp-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `LLDP_SETTINGS` | `/api/v2/cmdb/switch-controller/lldp-settings` | `complex` | `-` | `vdom` | `wifi` | - |
| `LOCATION` | `/api/v2/cmdb/switch-controller/location` | `table` | `name` | `vdom` | `wifi` | - |
| `MAC_POLICY` | `/api/v2/cmdb/switch-controller/mac-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `MANAGED_SWITCH` | `/api/v2/cmdb/switch-controller/managed-switch` | `table` | `switch-id` | `vdom` | `wifi` | - |
| `NETWORK_MONITOR_SETTINGS` | `/api/v2/cmdb/switch-controller/network-monitor-settings` | `complex` | `-` | `vdom` | `wifi` | - |
| `QUARANTINE` | `/api/v2/cmdb/switch-controller/quarantine` | `complex` | `-` | `vdom` | `wifi` | - |
| `REMOTE_LOG` | `/api/v2/cmdb/switch-controller/remote-log` | `table` | `name` | `vdom` | `wifi` | - |
| `SFLOW` | `/api/v2/cmdb/switch-controller/sflow` | `complex` | `-` | `vdom` | `wifi` | - |
| `SNMP_COMMUNITY` | `/api/v2/cmdb/switch-controller/snmp-community` | `table` | `id` | `vdom` | `wifi` | - |
| `SNMP_SYSINFO` | `/api/v2/cmdb/switch-controller/snmp-sysinfo` | `complex` | `-` | `vdom` | `wifi` | - |
| `SNMP_TRAP_THRESHOLD` | `/api/v2/cmdb/switch-controller/snmp-trap-threshold` | `complex` | `-` | `vdom` | `wifi` | - |
| `SNMP_USER` | `/api/v2/cmdb/switch-controller/snmp-user` | `table` | `name` | `vdom` | `wifi` | - |
| `STORM_CONTROL` | `/api/v2/cmdb/switch-controller/storm-control` | `complex` | `-` | `vdom` | `wifi` | - |
| `STORM_CONTROL_POLICY` | `/api/v2/cmdb/switch-controller/storm-control-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `STP_INSTANCE` | `/api/v2/cmdb/switch-controller/stp-instance` | `table` | `id` | `vdom` | `wifi` | - |
| `STP_SETTINGS` | `/api/v2/cmdb/switch-controller/stp-settings` | `complex` | `-` | `vdom` | `wifi` | - |
| `SWITCH_GROUP` | `/api/v2/cmdb/switch-controller/switch-group` | `table` | `name` | `vdom` | `wifi` | - |
| `SWITCH_INTERFACE_TAG` | `/api/v2/cmdb/switch-controller/switch-interface-tag` | `table` | `name` | `vdom` | `wifi` | - |
| `SWITCH_LOG` | `/api/v2/cmdb/switch-controller/switch-log` | `complex` | `-` | `vdom` | `wifi` | - |
| `SWITCH_PROFILE` | `/api/v2/cmdb/switch-controller/switch-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `SYSTEM` | `/api/v2/cmdb/switch-controller/system` | `complex` | `-` | `global` | `wifi` | - |
| `TRAFFIC_POLICY` | `/api/v2/cmdb/switch-controller/traffic-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `TRAFFIC_SNIFFER` | `/api/v2/cmdb/switch-controller/traffic-sniffer` | `table` | `name` | `vdom` | `wifi` | - |
| `VIRTUAL_PORT_POOL` | `/api/v2/cmdb/switch-controller/virtual-port-pool` | `table` | `name` | `vdom` | `wifi` | - |
| `VLAN_POLICY` | `/api/v2/cmdb/switch-controller/vlan-policy` | `table` | `name` | `vdom` | `wifi` | - |

### <a id="cmdbswitchcontrolleracl"></a>`CmdbSwitchControllerAcl`

Configuration API (CMDB) endpoints for switch-controller.acl (/api/v2/cmdb/switch-controller.acl/*).

Import: `from fortios_api import CmdbSwitchControllerAcl`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `GROUP` | `/api/v2/cmdb/switch-controller.acl/group` | `table` | `name` | `vdom` | `wifi` | - |
| `INGRESS` | `/api/v2/cmdb/switch-controller.acl/ingress` | `table` | `id` | `vdom` | `wifi` | - |

### <a id="cmdbswitchcontrollerautoconfig"></a>`CmdbSwitchControllerAutoConfig`

Configuration API (CMDB) endpoints for switch-controller.auto-config (/api/v2/cmdb/switch-controller.auto-config/*).

Import: `from fortios_api import CmdbSwitchControllerAutoConfig`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CUSTOM` | `/api/v2/cmdb/switch-controller.auto-config/custom` | `table` | `name` | `vdom` | `wifi` | - |
| `DEFAULT` | `/api/v2/cmdb/switch-controller.auto-config/default` | `complex` | `-` | `vdom` | `wifi` | - |
| `POLICY` | `/api/v2/cmdb/switch-controller.auto-config/policy` | `table` | `name` | `vdom` | `wifi` | - |

### <a id="cmdbswitchcontrollerinitialconfig"></a>`CmdbSwitchControllerInitialConfig`

Configuration API (CMDB) endpoints for switch-controller.initial-config (/api/v2/cmdb/switch-controller.initial-config/*).

Import: `from fortios_api import CmdbSwitchControllerInitialConfig`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `TEMPLATE` | `/api/v2/cmdb/switch-controller.initial-config/template` | `table` | `name` | `vdom` | `wifi` | - |
| `VLANS` | `/api/v2/cmdb/switch-controller.initial-config/vlans` | `complex` | `-` | `vdom` | `wifi` | - |

### <a id="cmdbswitchcontrollerptp"></a>`CmdbSwitchControllerPtp`

Configuration API (CMDB) endpoints for switch-controller.ptp (/api/v2/cmdb/switch-controller.ptp/*).

Import: `from fortios_api import CmdbSwitchControllerPtp`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `INTERFACE_POLICY` | `/api/v2/cmdb/switch-controller.ptp/interface-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `PROFILE` | `/api/v2/cmdb/switch-controller.ptp/profile` | `table` | `name` | `vdom` | `wifi` | - |

### <a id="cmdbswitchcontrollerqos"></a>`CmdbSwitchControllerQos`

Configuration API (CMDB) endpoints for switch-controller.qos (/api/v2/cmdb/switch-controller.qos/*).

Import: `from fortios_api import CmdbSwitchControllerQos`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DOT1P_MAP` | `/api/v2/cmdb/switch-controller.qos/dot1p-map` | `table` | `name` | `vdom` | `wifi` | - |
| `IP_DSCP_MAP` | `/api/v2/cmdb/switch-controller.qos/ip-dscp-map` | `table` | `name` | `vdom` | `wifi` | - |
| `QOS_POLICY` | `/api/v2/cmdb/switch-controller.qos/qos-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `QUEUE_POLICY` | `/api/v2/cmdb/switch-controller.qos/queue-policy` | `table` | `name` | `vdom` | `wifi` | - |

### <a id="cmdbswitchcontrollersecuritypolicy"></a>`CmdbSwitchControllerSecurityPolicy`

Configuration API (CMDB) endpoints for switch-controller.security-policy (/api/v2/cmdb/switch-controller.security-policy/*).

Import: `from fortios_api import CmdbSwitchControllerSecurityPolicy`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ADMIN` | `/api/v2/cmdb/switch-controller.security-policy/admin` | `table` | `name` | `vdom` | `wifi` | - |
| `EP_802_1_X` | `/api/v2/cmdb/switch-controller.security-policy/802-1X` | `table` | `name` | `vdom` | `wifi` | - |
| `LOCAL_ACCESS` | `/api/v2/cmdb/switch-controller.security-policy/local-access` | `table` | `name` | `vdom` | `wifi` | - |

### <a id="cmdbsystem"></a>`CmdbSystem`

Configuration API (CMDB) endpoints for system (/api/v2/cmdb/system/*).

Import: `from fortios_api import CmdbSystem`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ACCPROFILE` | `/api/v2/cmdb/system/accprofile` | `table` | `name` | `global` | `sysgrp` | - |
| `ACME` | `/api/v2/cmdb/system/acme` | `complex` | `-` | `global` | `sysgrp` | - |
| `ADMIN` | `/api/v2/cmdb/system/admin` | `table` | `name` | `both` | `sysgrp` | - |
| `AFFINITY_INTERRUPT` | `/api/v2/cmdb/system/affinity-interrupt` | `table` | `id` | `global` | `sysgrp` | - |
| `AFFINITY_PACKET_REDISTRIBUTION` | `/api/v2/cmdb/system/affinity-packet-redistribution` | `table` | `id` | `global` | `sysgrp` | - |
| `ALARM` | `/api/v2/cmdb/system/alarm` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `ALIAS` | `/api/v2/cmdb/system/alias` | `table` | `name` | `global` | `sysgrp` | - |
| `API_USER` | `/api/v2/cmdb/system/api-user` | `table` | `name` | `both` | `sysgrp` | - |
| `APP` | `/api/v2/cmdb/system/app` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `ARP` | `/api/v2/cmdb/system/arp` | `complex` | `-` | `vdom` | `netgrp` | `readonly` |
| `ARP_TABLE` | `/api/v2/cmdb/system/arp-table` | `table` | `id` | `vdom` | `netgrp` | - |
| `AUTOMATION_ACTION` | `/api/v2/cmdb/system/automation-action` | `table` | `name` | `global` | `sysgrp` | - |
| `AUTOMATION_CONDITION` | `/api/v2/cmdb/system/automation-condition` | `table` | `name` | `global` | `sysgrp` | - |
| `AUTOMATION_DESTINATION` | `/api/v2/cmdb/system/automation-destination` | `table` | `name` | `global` | `sysgrp` | - |
| `AUTOMATION_STITCH` | `/api/v2/cmdb/system/automation-stitch` | `table` | `name` | `global` | `sysgrp` | - |
| `AUTOMATION_TRIGGER` | `/api/v2/cmdb/system/automation-trigger` | `table` | `name` | `global` | `sysgrp` | - |
| `AUTO_INSTALL` | `/api/v2/cmdb/system/auto-install` | `complex` | `-` | `global` | `sysgrp` | - |
| `AUTO_SCRIPT` | `/api/v2/cmdb/system/auto-script` | `table` | `name` | `global` | `sysgrp` | - |
| `CENTRAL_MANAGEMENT` | `/api/v2/cmdb/system/central-management` | `complex` | `-` | `global` | `sysgrp` | - |
| `CENTRAL_MGMT` | `/api/v2/cmdb/system/central-mgmt` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `CLOUD_SERVICE` | `/api/v2/cmdb/system/cloud-service` | `table` | `name` | `global` | `sysgrp` | - |
| `CMDB` | `/api/v2/cmdb/system/cmdb` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `CONSOLE` | `/api/v2/cmdb/system/console` | `complex` | `-` | `global` | `sysgrp` | - |
| `CSF` | `/api/v2/cmdb/system/csf` | `complex` | `-` | `global` | `secfabgrp` | - |
| `CUSTOM_LANGUAGE` | `/api/v2/cmdb/system/custom-language` | `table` | `name` | `global` | `sysgrp` | - |
| `DDNS` | `/api/v2/cmdb/system/ddns` | `table` | `ddnsid` | `global` | `sysgrp` | - |
| `DEDICATED_MGMT` | `/api/v2/cmdb/system/dedicated-mgmt` | `complex` | `-` | `global` | `sysgrp` | - |
| `DEVICE_MONITOR_MACLIST` | `/api/v2/cmdb/system/device-monitor-maclist` | `table` | `name` | `vdom` | `fwgrp` | - |
| `DEVICE_STATUS_MONITOR` | `/api/v2/cmdb/system/device-status-monitor` | `table` | `name` | `vdom` | `fwgrp` | - |
| `DEVICE_UPGRADE` | `/api/v2/cmdb/system/device-upgrade` | `table` | `serial` | `both` | `secfabgrp` | - |
| `DEVICE_UPGRADE_EXEMPTIONS` | `/api/v2/cmdb/system/device-upgrade-exemptions` | `table` | `id` | `global` | `sysgrp` | - |
| `DNS` | `/api/v2/cmdb/system/dns` | `complex` | `-` | `global` | `sysgrp` | - |
| `DNS64` | `/api/v2/cmdb/system/dns64` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `DNS_DATABASE` | `/api/v2/cmdb/system/dns-database` | `table` | `name` | `vdom` | `sysgrp` | - |
| `DNS_SERVER` | `/api/v2/cmdb/system/dns-server` | `table` | `name` | `vdom` | `sysgrp` | - |
| `DSCP_BASED_PRIORITY` | `/api/v2/cmdb/system/dscp-based-priority` | `table` | `id` | `global` | `sysgrp` | - |
| `EMAIL_SERVER` | `/api/v2/cmdb/system/email-server` | `complex` | `-` | `global` | `loggrp` | - |
| `EVPN` | `/api/v2/cmdb/system/evpn` | `table` | `id` | `vdom` | `netgrp` | - |
| `EXTERNAL_RESOURCE` | `/api/v2/cmdb/system/external-resource` | `table` | `name` | `global-vdom` | `sysgrp` | - |
| `FABRIC_VPN` | `/api/v2/cmdb/system/fabric-vpn` | `complex` | `-` | `global` | `secfabgrp` | - |
| `FEDERATED_UPGRADE` | `/api/v2/cmdb/system/federated-upgrade` | `complex` | `-` | `global` | `secfabgrp` | - |
| `FIPS_CC` | `/api/v2/cmdb/system/fips-cc` | `complex` | `-` | `global` | `sysgrp` | - |
| `FORTIANALYZER_CONNECTIVITY` | `/api/v2/cmdb/system/fortianalyzer-connectivity` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `FORTIDATA` | `/api/v2/cmdb/system/fortidata` | `complex` | `-` | `global` | `secfabgrp` | - |
| `FORTIGUARD` | `/api/v2/cmdb/system/fortiguard` | `complex` | `-` | `global` | `sysgrp` | - |
| `FORTIGUARD_LOG_SERVICE` | `/api/v2/cmdb/system/fortiguard-log-service` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `FORTIGUARD_SERVICE` | `/api/v2/cmdb/system/fortiguard-service` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `FORTIMQ` | `/api/v2/cmdb/system/fortimq` | `complex` | `-` | `global` | `sysgrp` | - |
| `FORTINDR` | `/api/v2/cmdb/system/fortindr` | `complex` | `-` | `global` | `secfabgrp` | - |
| `FORTISANDBOX` | `/api/v2/cmdb/system/fortisandbox` | `table` | `device` | `global` | `secfabgrp` | - |
| `FSSO_POLLING` | `/api/v2/cmdb/system/fsso-polling` | `complex` | `-` | `global` | `sysgrp` | - |
| `FTM_PUSH` | `/api/v2/cmdb/system/ftm-push` | `complex` | `-` | `global` | `sysgrp` | - |
| `GENEVE` | `/api/v2/cmdb/system/geneve` | `table` | `name` | `vdom` | `netgrp` | - |
| `GEOIP_COUNTRY` | `/api/v2/cmdb/system/geoip-country` | `table` | `id` | `global` | `sysgrp` | `readonly` |
| `GEOIP_OVERRIDE` | `/api/v2/cmdb/system/geoip-override` | `table` | `name` | `global` | `sysgrp` | - |
| `GLOBAL` | `/api/v2/cmdb/system/global` | `complex` | `-` | `global` | `sysgrp` | - |
| `GRE_TUNNEL` | `/api/v2/cmdb/system/gre-tunnel` | `table` | `name` | `vdom` | `netgrp` | - |
| `HA` | `/api/v2/cmdb/system/ha` | `complex` | `-` | `global` | `sysgrp` | - |
| `HA_MONITOR` | `/api/v2/cmdb/system/ha-monitor` | `complex` | `-` | `global` | `sysgrp` | - |
| `HA_NONSYNC_CSUM` | `/api/v2/cmdb/system/ha-nonsync-csum` | `complex` | `-` | `both` | `netgrp` | `readonly` |
| `HEALTH_CHECK_FORTIGUARD` | `/api/v2/cmdb/system/health-check-fortiguard` | `table` | `name` | `global` | `sysgrp` | - |
| `IKE` | `/api/v2/cmdb/system/ike` | `complex` | `-` | `global` | `sysgrp` | - |
| `INTERFACE` | `/api/v2/cmdb/system/interface` | `table` | `name` | `both` | `netgrp` | - |
| `IPAM` | `/api/v2/cmdb/system/ipam` | `complex` | `-` | `global` | `sysgrp` | - |
| `IPIP_TUNNEL` | `/api/v2/cmdb/system/ipip-tunnel` | `table` | `name` | `vdom` | `netgrp` | - |
| `IPS` | `/api/v2/cmdb/system/ips` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `IPSEC_AGGREGATE` | `/api/v2/cmdb/system/ipsec-aggregate` | `table` | `name` | `vdom` | `netgrp` | - |
| `IPS_URLFILTER_DNS` | `/api/v2/cmdb/system/ips-urlfilter-dns` | `table` | `address` | `global` | `sysgrp` | - |
| `IPS_URLFILTER_DNS6` | `/api/v2/cmdb/system/ips-urlfilter-dns6` | `table` | `address6` | `global` | `sysgrp` | - |
| `IPV6_NEIGHBOR_CACHE` | `/api/v2/cmdb/system/ipv6-neighbor-cache` | `table` | `id` | `vdom` | `netgrp` | - |
| `IPV6_TUNNEL` | `/api/v2/cmdb/system/ipv6-tunnel` | `table` | `name` | `vdom` | `sysgrp` | - |
| `LINK_MONITOR` | `/api/v2/cmdb/system/link-monitor` | `table` | `name` | `vdom` | `netgrp` | - |
| `LINK_SYNC_GROUP` | `/api/v2/cmdb/system/link-sync-group` | `table` | `name` | `global` | `netgrp` | - |
| `MAC_ADDRESS_TABLE` | `/api/v2/cmdb/system/mac-address-table` | `table` | `mac` | `vdom` | `sysgrp` | - |
| `MANAGEMENT_TUNNEL` | `/api/v2/cmdb/system/management-tunnel` | `complex` | `-` | `global` | `sysgrp` | - |
| `MGMT_CSUM` | `/api/v2/cmdb/system/mgmt-csum` | `complex` | `-` | `both` | `netgrp` | `readonly` |
| `MOBILE_TUNNEL` | `/api/v2/cmdb/system/mobile-tunnel` | `table` | `name` | `vdom` | `netgrp` | - |
| `ND_PROXY` | `/api/v2/cmdb/system/nd-proxy` | `complex` | `-` | `vdom` | `netgrp` | - |
| `NETFLOW` | `/api/v2/cmdb/system/netflow` | `complex` | `-` | `global` | `sysgrp` | - |
| `NETWORK_VISIBILITY` | `/api/v2/cmdb/system/network-visibility` | `complex` | `-` | `vdom` | `loggrp` | - |
| `NGFW_SETTINGS` | `/api/v2/cmdb/system/ngfw-settings` | `complex` | `-` | `vdom` | `fwgrp` | - |
| `NTP` | `/api/v2/cmdb/system/ntp` | `complex` | `-` | `global` | `sysgrp` | - |
| `OBJECT_TAGGING` | `/api/v2/cmdb/system/object-tagging` | `table` | `category` | `vdom` | `sysgrp` | - |
| `OPENID_CONNECT` | `/api/v2/cmdb/system/openid-connect` | `complex` | `-` | `vdom` | `authgrp` | - |
| `PASSWORD_POLICY` | `/api/v2/cmdb/system/password-policy` | `complex` | `-` | `global` | `sysgrp` | - |
| `PASSWORD_POLICY_GUEST_ADMIN` | `/api/v2/cmdb/system/password-policy-guest-admin` | `complex` | `-` | `global` | `sysgrp` | - |
| `PCP_SERVER` | `/api/v2/cmdb/system/pcp-server` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `PPPOE_INTERFACE` | `/api/v2/cmdb/system/pppoe-interface` | `table` | `name` | `vdom` | `netgrp` | - |
| `PROBE_RESPONSE` | `/api/v2/cmdb/system/probe-response` | `complex` | `-` | `global` | `sysgrp` | - |
| `PROXY_ARP` | `/api/v2/cmdb/system/proxy-arp` | `table` | `id` | `vdom` | `netgrp` | - |
| `PTP` | `/api/v2/cmdb/system/ptp` | `complex` | `-` | `global` | `sysgrp` | - |
| `REPLACEMSG_GROUP` | `/api/v2/cmdb/system/replacemsg-group` | `table` | `name` | `global-vdom` | `sysgrp` | - |
| `REPLACEMSG_IMAGE` | `/api/v2/cmdb/system/replacemsg-image` | `table` | `name` | `global-vdom` | `sysgrp` | - |
| `RESOURCE_LIMITS` | `/api/v2/cmdb/system/resource-limits` | `complex` | `-` | `global` | `sysgrp` | - |
| `SAML` | `/api/v2/cmdb/system/saml` | `complex` | `-` | `global` | `sysgrp` | - |
| `SDN_CONNECTOR` | `/api/v2/cmdb/system/sdn-connector` | `table` | `name` | `global` | `sysgrp` | - |
| `SDN_PROXY` | `/api/v2/cmdb/system/sdn-proxy` | `table` | `name` | `global` | `sysgrp` | - |
| `SDN_VPN` | `/api/v2/cmdb/system/sdn-vpn` | `table` | `name` | `global` | `sysgrp` | - |
| `SDWAN` | `/api/v2/cmdb/system/sdwan` | `complex` | `-` | `vdom` | `netgrp` | - |
| `SESSION` | `/api/v2/cmdb/system/session` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SESSION6` | `/api/v2/cmdb/system/session6` | `complex` | `-` | `vdom` | `sysgrp` | `readonly` |
| `SESSION_HELPER` | `/api/v2/cmdb/system/session-helper` | `table` | `id` | `global` | `sysgrp` | - |
| `SESSION_TTL` | `/api/v2/cmdb/system/session-ttl` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/system/settings` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `SFLOW` | `/api/v2/cmdb/system/sflow` | `complex` | `-` | `global` | `sysgrp` | - |
| `SIT_TUNNEL` | `/api/v2/cmdb/system/sit-tunnel` | `table` | `name` | `vdom` | `sysgrp` | - |
| `SMS_SERVER` | `/api/v2/cmdb/system/sms-server` | `table` | `name` | `global` | `authgrp` | - |
| `SOV_SASE` | `/api/v2/cmdb/system/sov-sase` | `complex` | `-` | `global` | `sysgrp` | - |
| `SPEED_TEST_SCHEDULE` | `/api/v2/cmdb/system/speed-test-schedule` | `table` | `interface` | `vdom` | `netgrp` | - |
| `SPEED_TEST_SERVER` | `/api/v2/cmdb/system/speed-test-server` | `table` | `name` | `vdom` | `sysgrp` | - |
| `SPEED_TEST_SETTING` | `/api/v2/cmdb/system/speed-test-setting` | `complex` | `-` | `global` | `sysgrp` | - |
| `SSH_CONFIG` | `/api/v2/cmdb/system/ssh-config` | `complex` | `-` | `global` | `sysgrp` | - |
| `SSO_ADMIN` | `/api/v2/cmdb/system/sso-admin` | `table` | `name` | `both` | `sysgrp` | - |
| `SSO_FORTICLOUD_ADMIN` | `/api/v2/cmdb/system/sso-forticloud-admin` | `table` | `name` | `both` | `sysgrp` | - |
| `SSO_FORTIGATE_CLOUD_ADMIN` | `/api/v2/cmdb/system/sso-fortigate-cloud-admin` | `table` | `name` | `both` | `sysgrp` | - |
| `STANDALONE_CLUSTER` | `/api/v2/cmdb/system/standalone-cluster` | `complex` | `-` | `global` | `sysgrp` | - |
| `STARTUP_ERROR_LOG` | `/api/v2/cmdb/system/startup-error-log` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `STATUS` | `/api/v2/cmdb/system/status` | `complex` | `-` | `both` | `netgrp` | `readonly` |
| `STORAGE` | `/api/v2/cmdb/system/storage` | `table` | `name` | `global` | `sysgrp` | - |
| `SWITCH_INTERFACE` | `/api/v2/cmdb/system/switch-interface` | `table` | `name` | `both` | `sysgrp` | - |
| `THEME` | `/api/v2/cmdb/system/theme` | `table` | `name` | `both` | `sysgrp` | - |
| `TIMEZONE` | `/api/v2/cmdb/system/timezone` | `table` | `name` | `global` | `sysgrp` | `readonly` |
| `TOS_BASED_PRIORITY` | `/api/v2/cmdb/system/tos-based-priority` | `table` | `id` | `global` | `sysgrp` | - |
| `VDOM` | `/api/v2/cmdb/system/vdom` | `table` | `name` | `global` | `sysgrp` | - |
| `VDOM_DNS` | `/api/v2/cmdb/system/vdom-dns` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `VDOM_EXCEPTION` | `/api/v2/cmdb/system/vdom-exception` | `table` | `id` | `global` | `sysgrp` | - |
| `VDOM_LINK` | `/api/v2/cmdb/system/vdom-link` | `table` | `name` | `global` | `netgrp` | - |
| `VDOM_NETFLOW` | `/api/v2/cmdb/system/vdom-netflow` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `VDOM_PROPERTY` | `/api/v2/cmdb/system/vdom-property` | `table` | `name` | `global` | `sysgrp` | - |
| `VDOM_RADIUS_SERVER` | `/api/v2/cmdb/system/vdom-radius-server` | `table` | `name` | `global` | `authgrp` | - |
| `VDOM_SFLOW` | `/api/v2/cmdb/system/vdom-sflow` | `complex` | `-` | `vdom` | `sysgrp` | - |
| `VIRTUAL_WIRE_PAIR` | `/api/v2/cmdb/system/virtual-wire-pair` | `table` | `name` | `vdom` | `netgrp` | - |
| `VNE_INTERFACE` | `/api/v2/cmdb/system/vne-interface` | `table` | `name` | `vdom` | `netgrp` | - |
| `VXLAN` | `/api/v2/cmdb/system/vxlan` | `table` | `name` | `vdom` | `netgrp` | - |
| `WCCP` | `/api/v2/cmdb/system/wccp` | `table` | `service-id` | `vdom` | `secfabgrp` | - |
| `ZONE` | `/api/v2/cmdb/system/zone` | `table` | `name` | `vdom` | `netgrp` | - |

### <a id="cmdbsystemautoupdate"></a>`CmdbSystemAutoUpdate`

Configuration API (CMDB) endpoints for system.auto-update (/api/v2/cmdb/system.auto-update/*).

Import: `from fortios_api import CmdbSystemAutoUpdate`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/system.auto-update/status` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `VERSIONS` | `/api/v2/cmdb/system.auto-update/versions` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemautoupdate-2"></a>`CmdbSystemAutoupdate`

Configuration API (CMDB) endpoints for system.autoupdate (/api/v2/cmdb/system.autoupdate/*).

Import: `from fortios_api import CmdbSystemAutoupdate`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SCHEDULE` | `/api/v2/cmdb/system.autoupdate/schedule` | `complex` | `-` | `global` | `sysgrp` | - |

### <a id="cmdbsystemchecksum"></a>`CmdbSystemChecksum`

Configuration API (CMDB) endpoints for system.checksum (/api/v2/cmdb/system.checksum/*).

Import: `from fortios_api import CmdbSystemChecksum`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/system.checksum/status` | `complex` | `-` | `both` | `netgrp` | `readonly` |

### <a id="cmdbsystemdhcp"></a>`CmdbSystemDhcp`

Configuration API (CMDB) endpoints for system.dhcp (/api/v2/cmdb/system.dhcp/*).

Import: `from fortios_api import CmdbSystemDhcp`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SERVER` | `/api/v2/cmdb/system.dhcp/server` | `table` | `id` | `vdom` | `netgrp` | - |
| `TEMPLATE` | `/api/v2/cmdb/system.dhcp/template` | `table` | `name` | `global` | `netgrp` | - |

### <a id="cmdbsystemdhcp6"></a>`CmdbSystemDhcp6`

Configuration API (CMDB) endpoints for system.dhcp6 (/api/v2/cmdb/system.dhcp6/*).

Import: `from fortios_api import CmdbSystemDhcp6`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SERVER` | `/api/v2/cmdb/system.dhcp6/server` | `table` | `id` | `vdom` | `netgrp` | - |

### <a id="cmdbsysteminfoadmin"></a>`CmdbSystemInfoAdmin`

Configuration API (CMDB) endpoints for system.info.admin (/api/v2/cmdb/system.info.admin/*).

Import: `from fortios_api import CmdbSystemInfoAdmin`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `SSH` | `/api/v2/cmdb/system.info.admin/ssh` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `STATUS` | `/api/v2/cmdb/system.info.admin/status` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemipconflict"></a>`CmdbSystemIpConflict`

Configuration API (CMDB) endpoints for system.ip-conflict (/api/v2/cmdb/system.ip-conflict/*).

Import: `from fortios_api import CmdbSystemIpConflict`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/system.ip-conflict/status` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemlldp"></a>`CmdbSystemLldp`

Configuration API (CMDB) endpoints for system.lldp (/api/v2/cmdb/system.lldp/*).

Import: `from fortios_api import CmdbSystemLldp`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `NETWORK_POLICY` | `/api/v2/cmdb/system.lldp/network-policy` | `table` | `name` | `vdom` | `sysgrp` | - |

### <a id="cmdbsystemperformance"></a>`CmdbSystemPerformance`

Configuration API (CMDB) endpoints for system.performance (/api/v2/cmdb/system.performance/*).

Import: `from fortios_api import CmdbSystemPerformance`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/system.performance/status` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `TOP` | `/api/v2/cmdb/system.performance/top` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemperformancefirewall"></a>`CmdbSystemPerformanceFirewall`

Configuration API (CMDB) endpoints for system.performance.firewall (/api/v2/cmdb/system.performance.firewall/*).

Import: `from fortios_api import CmdbSystemPerformanceFirewall`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PACKET_DISTRIBUTION` | `/api/v2/cmdb/system.performance.firewall/packet-distribution` | `complex` | `-` | `vdom` | `fwgrp` | `readonly` |
| `STATISTICS` | `/api/v2/cmdb/system.performance.firewall/statistics` | `complex` | `-` | `global` | `fwgrp` | `readonly` |

### <a id="cmdbsystemreplacemsg"></a>`CmdbSystemReplacemsg`

Configuration API (CMDB) endpoints for system.replacemsg (/api/v2/cmdb/system.replacemsg/*).

Import: `from fortios_api import CmdbSystemReplacemsg`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ADMIN` | `/api/v2/cmdb/system.replacemsg/admin` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `ALERTMAIL` | `/api/v2/cmdb/system.replacemsg/alertmail` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `AUTH` | `/api/v2/cmdb/system.replacemsg/auth` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `AUTOMATION` | `/api/v2/cmdb/system.replacemsg/automation` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `CUSTOM_MESSAGE` | `/api/v2/cmdb/system.replacemsg/custom-message` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `FORTIGUARD_WF` | `/api/v2/cmdb/system.replacemsg/fortiguard-wf` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `FTP` | `/api/v2/cmdb/system.replacemsg/ftp` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `HTTP` | `/api/v2/cmdb/system.replacemsg/http` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `ICAP` | `/api/v2/cmdb/system.replacemsg/icap` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `MAIL` | `/api/v2/cmdb/system.replacemsg/mail` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `NAC_QUAR` | `/api/v2/cmdb/system.replacemsg/nac-quar` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `SPAM` | `/api/v2/cmdb/system.replacemsg/spam` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `SSLVPN` | `/api/v2/cmdb/system.replacemsg/sslvpn` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `TRAFFIC_QUOTA` | `/api/v2/cmdb/system.replacemsg/traffic-quota` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `UTM` | `/api/v2/cmdb/system.replacemsg/utm` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |
| `WEBPROXY` | `/api/v2/cmdb/system.replacemsg/webproxy` | `table` | `msg-type` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemsecurityrating"></a>`CmdbSystemSecurityRating`

Configuration API (CMDB) endpoints for system.security-rating (/api/v2/cmdb/system.security-rating/*).

Import: `from fortios_api import CmdbSystemSecurityRating`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CONTROLS` | `/api/v2/cmdb/system.security-rating/controls` | `table` | `name` | `global` | `secfabgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/system.security-rating/settings` | `complex` | `-` | `global` | `secfabgrp` | - |

### <a id="cmdbsystemsessionhelperinfo"></a>`CmdbSystemSessionHelperInfo`

Configuration API (CMDB) endpoints for system.session-helper-info (/api/v2/cmdb/system.session-helper-info/*).

Import: `from fortios_api import CmdbSystemSessionHelperInfo`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LIST` | `/api/v2/cmdb/system.session-helper-info/list` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemsessioninfo"></a>`CmdbSystemSessionInfo`

Configuration API (CMDB) endpoints for system.session-info (/api/v2/cmdb/system.session-info/*).

Import: `from fortios_api import CmdbSystemSessionInfo`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `EXPECTATION` | `/api/v2/cmdb/system.session-info/expectation` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `FULL_STAT` | `/api/v2/cmdb/system.session-info/full-stat` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `LIST` | `/api/v2/cmdb/system.session-info/list` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `STATISTICS` | `/api/v2/cmdb/system.session-info/statistics` | `complex` | `-` | `global` | `sysgrp` | `readonly` |
| `TTL` | `/api/v2/cmdb/system.session-info/ttl` | `complex` | `-` | `global` | `sysgrp` | `readonly` |

### <a id="cmdbsystemsnmp"></a>`CmdbSystemSnmp`

Configuration API (CMDB) endpoints for system.snmp (/api/v2/cmdb/system.snmp/*).

Import: `from fortios_api import CmdbSystemSnmp`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `COMMUNITY` | `/api/v2/cmdb/system.snmp/community` | `table` | `id` | `global` | `sysgrp` | - |
| `MIB_VIEW` | `/api/v2/cmdb/system.snmp/mib-view` | `table` | `name` | `global` | `sysgrp` | - |
| `RMON_STAT` | `/api/v2/cmdb/system.snmp/rmon-stat` | `table` | `id` | `global` | `sysgrp` | - |
| `SYSINFO` | `/api/v2/cmdb/system.snmp/sysinfo` | `complex` | `-` | `global` | `sysgrp` | - |
| `USER` | `/api/v2/cmdb/system.snmp/user` | `table` | `name` | `global` | `sysgrp` | - |

### <a id="cmdbsystemsourceip"></a>`CmdbSystemSourceIp`

Configuration API (CMDB) endpoints for system.source-ip (/api/v2/cmdb/system.source-ip/*).

Import: `from fortios_api import CmdbSystemSourceIp`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `STATUS` | `/api/v2/cmdb/system.source-ip/status` | `complex` | `-` | `both` | `sysgrp` | `readonly` |

### <a id="cmdbuser"></a>`CmdbUser`

Configuration API (CMDB) endpoints for user (/api/v2/cmdb/user/*).

Import: `from fortios_api import CmdbUser`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ADGRP` | `/api/v2/cmdb/user/adgrp` | `table` | `name` | `vdom` | `authgrp` | - |
| `CERTIFICATE` | `/api/v2/cmdb/user/certificate` | `table` | `name` | `vdom` | `utmgrp` | - |
| `DOMAIN_CONTROLLER` | `/api/v2/cmdb/user/domain-controller` | `table` | `name` | `vdom` | `authgrp` | - |
| `EXCHANGE` | `/api/v2/cmdb/user/exchange` | `table` | `name` | `vdom` | `authgrp` | - |
| `EXTERNAL_IDENTITY_PROVIDER` | `/api/v2/cmdb/user/external-identity-provider` | `table` | `name` | `vdom` | `authgrp` | - |
| `FORTITOKEN` | `/api/v2/cmdb/user/fortitoken` | `table` | `serial-number` | `vdom` | `authgrp` | - |
| `FSSO` | `/api/v2/cmdb/user/fsso` | `table` | `name` | `vdom` | `authgrp` | - |
| `FSSO_POLLING` | `/api/v2/cmdb/user/fsso-polling` | `table` | `id` | `vdom` | `authgrp` | - |
| `GROUP` | `/api/v2/cmdb/user/group` | `table` | `name` | `vdom` | `authgrp` | - |
| `KRB_KEYTAB` | `/api/v2/cmdb/user/krb-keytab` | `table` | `name` | `vdom` | `authgrp` | - |
| `LDAP` | `/api/v2/cmdb/user/ldap` | `table` | `name` | `vdom` | `authgrp` | - |
| `LOCAL` | `/api/v2/cmdb/user/local` | `table` | `name` | `vdom` | `authgrp` | - |
| `NAC_POLICY` | `/api/v2/cmdb/user/nac-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `OIDC` | `/api/v2/cmdb/user/oidc` | `table` | `name` | `vdom` | `authgrp` | - |
| `PASSWORD_POLICY` | `/api/v2/cmdb/user/password-policy` | `table` | `name` | `vdom` | `authgrp` | - |
| `PEER` | `/api/v2/cmdb/user/peer` | `table` | `name` | `vdom` | `authgrp` | - |
| `PEERGRP` | `/api/v2/cmdb/user/peergrp` | `table` | `name` | `vdom` | `authgrp` | - |
| `POP3` | `/api/v2/cmdb/user/pop3` | `table` | `name` | `vdom` | `authgrp` | - |
| `QUARANTINE` | `/api/v2/cmdb/user/quarantine` | `complex` | `-` | `vdom` | `wifi` | - |
| `RADIUS` | `/api/v2/cmdb/user/radius` | `table` | `name` | `vdom` | `authgrp` | - |
| `SAML` | `/api/v2/cmdb/user/saml` | `table` | `name` | `vdom` | `authgrp` | - |
| `SCIM` | `/api/v2/cmdb/user/scim` | `table` | `name` | `vdom` | `authgrp` | - |
| `SECURITY_EXEMPT_LIST` | `/api/v2/cmdb/user/security-exempt-list` | `table` | `name` | `vdom` | `authgrp` | - |
| `SETTING` | `/api/v2/cmdb/user/setting` | `complex` | `-` | `vdom` | `authgrp` | - |
| `TACACS` | `/api/v2/cmdb/user/tacacs+` | `table` | `name` | `vdom` | `authgrp` | - |

### <a id="cmdbvideofilter"></a>`CmdbVideofilter`

Configuration API (CMDB) endpoints for videofilter (/api/v2/cmdb/videofilter/*).

Import: `from fortios_api import CmdbVideofilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `KEYWORD` | `/api/v2/cmdb/videofilter/keyword` | `table` | `id` | `vdom` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/videofilter/profile` | `table` | `name` | `vdom` | `utmgrp` | - |
| `YOUTUBE_KEY` | `/api/v2/cmdb/videofilter/youtube-key` | `table` | `id` | `vdom` | `utmgrp` | - |

### <a id="cmdbvirtualpatch"></a>`CmdbVirtualPatch`

Configuration API (CMDB) endpoints for virtual-patch (/api/v2/cmdb/virtual-patch/*).

Import: `from fortios_api import CmdbVirtualPatch`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PROFILE` | `/api/v2/cmdb/virtual-patch/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |

### <a id="cmdbvoip"></a>`CmdbVoip`

Configuration API (CMDB) endpoints for voip (/api/v2/cmdb/voip/*).

Import: `from fortios_api import CmdbVoip`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PROFILE` | `/api/v2/cmdb/voip/profile` | `table` | `name` | `vdom` | `utmgrp` | - |

### <a id="cmdbvpn"></a>`CmdbVpn`

Configuration API (CMDB) endpoints for vpn (/api/v2/cmdb/vpn/*).

Import: `from fortios_api import CmdbVpn`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `KMIP_SERVER` | `/api/v2/cmdb/vpn/kmip-server` | `table` | `name` | `vdom` | `vpngrp` | - |
| `L2TP` | `/api/v2/cmdb/vpn/l2tp` | `complex` | `-` | `vdom` | `vpngrp` | - |
| `PPTP` | `/api/v2/cmdb/vpn/pptp` | `complex` | `-` | `vdom` | `vpngrp` | - |
| `QKD` | `/api/v2/cmdb/vpn/qkd` | `table` | `name` | `vdom` | `vpngrp` | - |

### <a id="cmdbvpncertificate"></a>`CmdbVpnCertificate`

Configuration API (CMDB) endpoints for vpn.certificate (/api/v2/cmdb/vpn.certificate/*).

Import: `from fortios_api import CmdbVpnCertificate`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CA` | `/api/v2/cmdb/vpn.certificate/ca` | `table` | `name` | `vdom` | `vpngrp` | - |
| `CRL` | `/api/v2/cmdb/vpn.certificate/crl` | `table` | `name` | `vdom` | `vpngrp` | - |
| `HSM_LOCAL` | `/api/v2/cmdb/vpn.certificate/hsm-local` | `table` | `name` | `vdom` | `vpngrp` | - |
| `LOCAL` | `/api/v2/cmdb/vpn.certificate/local` | `table` | `name` | `vdom` | `vpngrp` | - |
| `OCSP_SERVER` | `/api/v2/cmdb/vpn.certificate/ocsp-server` | `table` | `name` | `vdom` | `vpngrp` | - |
| `REMOTE` | `/api/v2/cmdb/vpn.certificate/remote` | `table` | `name` | `vdom` | `vpngrp` | - |
| `SETTING` | `/api/v2/cmdb/vpn.certificate/setting` | `complex` | `-` | `vdom` | `vpngrp` | - |

### <a id="cmdbvpnike"></a>`CmdbVpnIke`

Configuration API (CMDB) endpoints for vpn.ike (/api/v2/cmdb/vpn.ike/*).

Import: `from fortios_api import CmdbVpnIke`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `GATEWAY` | `/api/v2/cmdb/vpn.ike/gateway` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |
| `KMS_KEYS` | `/api/v2/cmdb/vpn.ike/kms-keys` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |

### <a id="cmdbvpnipsec"></a>`CmdbVpnIpsec`

Configuration API (CMDB) endpoints for vpn.ipsec (/api/v2/cmdb/vpn.ipsec/*).

Import: `from fortios_api import CmdbVpnIpsec`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CONCENTRATOR` | `/api/v2/cmdb/vpn.ipsec/concentrator` | `table` | `id` | `vdom` | `vpngrp` | - |
| `FEC` | `/api/v2/cmdb/vpn.ipsec/fec` | `table` | `name` | `vdom` | `fwgrp` | - |
| `MANUALKEY` | `/api/v2/cmdb/vpn.ipsec/manualkey` | `table` | `name` | `vdom` | `vpngrp` | - |
| `MANUALKEY_INTERFACE` | `/api/v2/cmdb/vpn.ipsec/manualkey-interface` | `table` | `name` | `vdom` | `vpngrp` | - |
| `PHASE1` | `/api/v2/cmdb/vpn.ipsec/phase1` | `table` | `name` | `vdom` | `vpngrp` | - |
| `PHASE1_INTERFACE` | `/api/v2/cmdb/vpn.ipsec/phase1-interface` | `table` | `name` | `vdom` | `vpngrp` | - |
| `PHASE2` | `/api/v2/cmdb/vpn.ipsec/phase2` | `table` | `name` | `vdom` | `vpngrp` | - |
| `PHASE2_INTERFACE` | `/api/v2/cmdb/vpn.ipsec/phase2-interface` | `table` | `name` | `vdom` | `vpngrp` | - |

### <a id="cmdbvpnipsecstats"></a>`CmdbVpnIpsecStats`

Configuration API (CMDB) endpoints for vpn.ipsec.stats (/api/v2/cmdb/vpn.ipsec.stats/*).

Import: `from fortios_api import CmdbVpnIpsecStats`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CRYPTO` | `/api/v2/cmdb/vpn.ipsec.stats/crypto` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |
| `TUNNEL` | `/api/v2/cmdb/vpn.ipsec.stats/tunnel` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |

### <a id="cmdbvpnipsectunnel"></a>`CmdbVpnIpsecTunnel`

Configuration API (CMDB) endpoints for vpn.ipsec.tunnel (/api/v2/cmdb/vpn.ipsec.tunnel/*).

Import: `from fortios_api import CmdbVpnIpsecTunnel`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DETAILS` | `/api/v2/cmdb/vpn.ipsec.tunnel/details` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |
| `NAME` | `/api/v2/cmdb/vpn.ipsec.tunnel/name` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |
| `SUMMARY` | `/api/v2/cmdb/vpn.ipsec.tunnel/summary` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |

### <a id="cmdbvpnssl"></a>`CmdbVpnSsl`

Configuration API (CMDB) endpoints for vpn.ssl (/api/v2/cmdb/vpn.ssl/*).

Import: `from fortios_api import CmdbVpnSsl`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `MONITOR` | `/api/v2/cmdb/vpn.ssl/monitor` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |
| `SETTINGS` | `/api/v2/cmdb/vpn.ssl/settings` | `complex` | `-` | `vdom` | `vpngrp` | - |

### <a id="cmdbvpnsslweb"></a>`CmdbVpnSslWeb`

Configuration API (CMDB) endpoints for vpn.ssl.web (/api/v2/cmdb/vpn.ssl.web/*).

Import: `from fortios_api import CmdbVpnSslWeb`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `PORTAL` | `/api/v2/cmdb/vpn.ssl.web/portal` | `table` | `name` | `vdom` | `vpngrp` | - |
| `REALM` | `/api/v2/cmdb/vpn.ssl.web/realm` | `table` | `url-path` | `vdom` | `vpngrp` | - |
| `USER_BOOKMARK` | `/api/v2/cmdb/vpn.ssl.web/user-bookmark` | `table` | `name` | `vdom` | `vpngrp` | - |
| `USER_GROUP_BOOKMARK` | `/api/v2/cmdb/vpn.ssl.web/user-group-bookmark` | `table` | `name` | `vdom` | `vpngrp` | - |

### <a id="cmdbvpnstatus"></a>`CmdbVpnStatus`

Configuration API (CMDB) endpoints for vpn.status (/api/v2/cmdb/vpn.status/*).

Import: `from fortios_api import CmdbVpnStatus`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `L2TP` | `/api/v2/cmdb/vpn.status/l2tp` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |
| `PPTP` | `/api/v2/cmdb/vpn.status/pptp` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |

### <a id="cmdbvpnstatusssl"></a>`CmdbVpnStatusSsl`

Configuration API (CMDB) endpoints for vpn.status.ssl (/api/v2/cmdb/vpn.status.ssl/*).

Import: `from fortios_api import CmdbVpnStatusSsl`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `LIST` | `/api/v2/cmdb/vpn.status.ssl/list` | `complex` | `-` | `vdom` | `vpngrp` | `readonly` |

### <a id="cmdbwaf"></a>`CmdbWaf`

Configuration API (CMDB) endpoints for waf (/api/v2/cmdb/waf/*).

Import: `from fortios_api import CmdbWaf`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `MAIN_CLASS` | `/api/v2/cmdb/waf/main-class` | `table` | `id` | `global` | `utmgrp` | - |
| `PROFILE` | `/api/v2/cmdb/waf/profile` | `table` | `name` | `vdom` | `utmgrp` | - |
| `SIGNATURE` | `/api/v2/cmdb/waf/signature` | `table` | `id` | `global` | `utmgrp` | - |
| `SUB_CLASS` | `/api/v2/cmdb/waf/sub-class` | `table` | `id` | `global` | `utmgrp` | - |

### <a id="cmdbwanopt"></a>`CmdbWanopt`

Configuration API (CMDB) endpoints for wanopt (/api/v2/cmdb/wanopt/*).

Import: `from fortios_api import CmdbWanopt`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `AUTH_GROUP` | `/api/v2/cmdb/wanopt/auth-group` | `table` | `name` | `vdom` | `wanoptgrp` | - |
| `CACHE_SERVICE` | `/api/v2/cmdb/wanopt/cache-service` | `complex` | `-` | `global` | `wanoptgrp` | - |
| `CONTENT_DELIVERY_NETWORK_RULE` | `/api/v2/cmdb/wanopt/content-delivery-network-rule` | `table` | `name` | `both` | `wanoptgrp` | - |
| `PEER` | `/api/v2/cmdb/wanopt/peer` | `table` | `peer-host-id` | `vdom` | `wanoptgrp` | - |
| `PROFILE` | `/api/v2/cmdb/wanopt/profile` | `table` | `name` | `vdom` | `wanoptgrp` | - |
| `REMOTE_STORAGE` | `/api/v2/cmdb/wanopt/remote-storage` | `complex` | `-` | `global` | `wanoptgrp` | - |
| `SETTINGS` | `/api/v2/cmdb/wanopt/settings` | `complex` | `-` | `vdom` | `wanoptgrp` | - |
| `WEBCACHE` | `/api/v2/cmdb/wanopt/webcache` | `complex` | `-` | `vdom` | `wanoptgrp` | - |

### <a id="cmdbwebproxy"></a>`CmdbWebProxy`

Configuration API (CMDB) endpoints for web-proxy (/api/v2/cmdb/web-proxy/*).

Import: `from fortios_api import CmdbWebProxy`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `DEBUG_URL` | `/api/v2/cmdb/web-proxy/debug-url` | `table` | `name` | `vdom` | `netgrp` | - |
| `EXPLICIT` | `/api/v2/cmdb/web-proxy/explicit` | `complex` | `-` | `vdom` | `netgrp` | - |
| `FAST_FALLBACK` | `/api/v2/cmdb/web-proxy/fast-fallback` | `table` | `name` | `vdom` | `netgrp` | - |
| `FORWARD_SERVER` | `/api/v2/cmdb/web-proxy/forward-server` | `table` | `name` | `vdom` | `netgrp` | - |
| `FORWARD_SERVER_GROUP` | `/api/v2/cmdb/web-proxy/forward-server-group` | `table` | `name` | `vdom` | `netgrp` | - |
| `GLOBAL` | `/api/v2/cmdb/web-proxy/global` | `complex` | `-` | `vdom` | `netgrp` | - |
| `ISOLATOR_SERVER` | `/api/v2/cmdb/web-proxy/isolator-server` | `table` | `name` | `vdom` | `netgrp` | - |
| `PROFILE` | `/api/v2/cmdb/web-proxy/profile` | `table` | `name` | `vdom` | `netgrp` | - |
| `URL_MATCH` | `/api/v2/cmdb/web-proxy/url-match` | `table` | `name` | `vdom` | `netgrp` | - |
| `WISP` | `/api/v2/cmdb/web-proxy/wisp` | `table` | `name` | `vdom` | `netgrp` | - |

### <a id="cmdbwebfilter"></a>`CmdbWebfilter`

Configuration API (CMDB) endpoints for webfilter (/api/v2/cmdb/webfilter/*).

Import: `from fortios_api import CmdbWebfilter`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CATEGORIES` | `/api/v2/cmdb/webfilter/categories` | `complex` | `-` | `vdom` | `utmgrp` | `readonly` |
| `CONTENT` | `/api/v2/cmdb/webfilter/content` | `table` | `id` | `vdom` | `utmgrp` | - |
| `CONTENT_HEADER` | `/api/v2/cmdb/webfilter/content-header` | `table` | `id` | `vdom` | `utmgrp` | - |
| `FORTIGUARD` | `/api/v2/cmdb/webfilter/fortiguard` | `complex` | `-` | `global` | `utmgrp` | - |
| `FORTIGUARD_IMAGE_TAGS` | `/api/v2/cmdb/webfilter/fortiguard-image-tags` | `table` | `name` | `global` | `utmgrp` | `readonly` |
| `FTGD_LOCAL_CAT` | `/api/v2/cmdb/webfilter/ftgd-local-cat` | `table` | `desc` | `vdom` | `utmgrp` | - |
| `FTGD_LOCAL_RATING` | `/api/v2/cmdb/webfilter/ftgd-local-rating` | `table` | `url` | `vdom` | `utmgrp` | - |
| `FTGD_LOCAL_RISK` | `/api/v2/cmdb/webfilter/ftgd-local-risk` | `table` | `url` | `vdom` | `utmgrp` | - |
| `FTGD_RISK_LEVEL` | `/api/v2/cmdb/webfilter/ftgd-risk-level` | `table` | `name` | `vdom` | `fwgrp` | - |
| `FTGD_STATISTICS` | `/api/v2/cmdb/webfilter/ftgd-statistics` | `complex` | `-` | `global` | `utmgrp` | `readonly` |
| `IPS_URLFILTER_CACHE_SETTING` | `/api/v2/cmdb/webfilter/ips-urlfilter-cache-setting` | `complex` | `-` | `global` | `utmgrp` | - |
| `IPS_URLFILTER_SETTING` | `/api/v2/cmdb/webfilter/ips-urlfilter-setting` | `complex` | `-` | `vdom` | `utmgrp` | - |
| `IPS_URLFILTER_SETTING6` | `/api/v2/cmdb/webfilter/ips-urlfilter-setting6` | `complex` | `-` | `vdom` | `utmgrp` | - |
| `OVERRIDE` | `/api/v2/cmdb/webfilter/override` | `table` | `id` | `vdom` | `utmgrp` | - |
| `OVERRIDE_USR` | `/api/v2/cmdb/webfilter/override-usr` | `complex` | `-` | `vdom` | `utmgrp` | `readonly` |
| `PROFILE` | `/api/v2/cmdb/webfilter/profile` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `SEARCH_ENGINE` | `/api/v2/cmdb/webfilter/search-engine` | `table` | `name` | `global-vdom` | `utmgrp` | - |
| `STATUS` | `/api/v2/cmdb/webfilter/status` | `complex` | `-` | `both` | `utmgrp` | `readonly` |
| `URLFILTER` | `/api/v2/cmdb/webfilter/urlfilter` | `table` | `id` | `vdom` | `utmgrp` | - |

### <a id="cmdbwirelesscontroller"></a>`CmdbWirelessController`

Configuration API (CMDB) endpoints for wireless-controller (/api/v2/cmdb/wireless-controller/*).

Import: `from fortios_api import CmdbWirelessController`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ACCESS_CONTROL_LIST` | `/api/v2/cmdb/wireless-controller/access-control-list` | `table` | `name` | `vdom` | `wifi` | - |
| `APCFG_PROFILE` | `/api/v2/cmdb/wireless-controller/apcfg-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `AP_STATUS` | `/api/v2/cmdb/wireless-controller/ap-status` | `table` | `id` | `vdom` | `wifi` | - |
| `ARRP_PROFILE` | `/api/v2/cmdb/wireless-controller/arrp-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `BLE_PROFILE` | `/api/v2/cmdb/wireless-controller/ble-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `BONJOUR_PROFILE` | `/api/v2/cmdb/wireless-controller/bonjour-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `CLIENT_INFO` | `/api/v2/cmdb/wireless-controller/client-info` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `GLOBAL` | `/api/v2/cmdb/wireless-controller/global` | `complex` | `-` | `global` | `wifi` | - |
| `INTER_CONTROLLER` | `/api/v2/cmdb/wireless-controller/inter-controller` | `complex` | `-` | `global` | `wifi` | - |
| `LOG` | `/api/v2/cmdb/wireless-controller/log` | `complex` | `-` | `vdom` | `wifi` | - |
| `LW_PROFILE` | `/api/v2/cmdb/wireless-controller/lw-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `MPSK_PROFILE` | `/api/v2/cmdb/wireless-controller/mpsk-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `NAC_PROFILE` | `/api/v2/cmdb/wireless-controller/nac-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `QOS_PROFILE` | `/api/v2/cmdb/wireless-controller/qos-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `REGION` | `/api/v2/cmdb/wireless-controller/region` | `table` | `name` | `vdom` | `wifi` | - |
| `RF_ANALYSIS` | `/api/v2/cmdb/wireless-controller/rf-analysis` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `SCAN` | `/api/v2/cmdb/wireless-controller/scan` | `complex` | `-` | `both` | `wifi` | `readonly` |
| `SETTING` | `/api/v2/cmdb/wireless-controller/setting` | `complex` | `-` | `vdom` | `wifi` | - |
| `SNMP` | `/api/v2/cmdb/wireless-controller/snmp` | `complex` | `-` | `vdom` | `wifi` | - |
| `SPECTRAL_INFO` | `/api/v2/cmdb/wireless-controller/spectral-info` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `SSID_POLICY` | `/api/v2/cmdb/wireless-controller/ssid-policy` | `table` | `name` | `vdom` | `wifi` | - |
| `STATISTICS` | `/api/v2/cmdb/wireless-controller/statistics` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `STATUS` | `/api/v2/cmdb/wireless-controller/status` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `SYSLOG_PROFILE` | `/api/v2/cmdb/wireless-controller/syslog-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `TIMERS` | `/api/v2/cmdb/wireless-controller/timers` | `complex` | `-` | `global` | `wifi` | - |
| `UTM_PROFILE` | `/api/v2/cmdb/wireless-controller/utm-profile` | `table` | `name` | `global-vdom` | `wifi` | - |
| `VAP` | `/api/v2/cmdb/wireless-controller/vap` | `table` | `name` | `vdom` | `wifi` | - |
| `VAP_GROUP` | `/api/v2/cmdb/wireless-controller/vap-group` | `table` | `name` | `vdom` | `wifi` | - |
| `VAP_STATUS` | `/api/v2/cmdb/wireless-controller/vap-status` | `complex` | `-` | `both` | `sysgrp` | `readonly` |
| `WAG_PROFILE` | `/api/v2/cmdb/wireless-controller/wag-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `WIDS_PROFILE` | `/api/v2/cmdb/wireless-controller/wids-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `WLCHANLISTLIC` | `/api/v2/cmdb/wireless-controller/wlchanlistlic` | `complex` | `-` | `vdom` | `wifi` | `readonly` |
| `WTP` | `/api/v2/cmdb/wireless-controller/wtp` | `table` | `wtp-id` | `vdom` | `wifi` | - |
| `WTP_GROUP` | `/api/v2/cmdb/wireless-controller/wtp-group` | `table` | `name` | `vdom` | `wifi` | - |
| `WTP_PROFILE` | `/api/v2/cmdb/wireless-controller/wtp-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `WTP_STATUS` | `/api/v2/cmdb/wireless-controller/wtp-status` | `complex` | `-` | `both` | `sysgrp` | `readonly` |

### <a id="cmdbwirelesscontrollerhotspot20"></a>`CmdbWirelessControllerHotspot20`

Configuration API (CMDB) endpoints for wireless-controller.hotspot20 (/api/v2/cmdb/wireless-controller.hotspot20/*).

Import: `from fortios_api import CmdbWirelessControllerHotspot20`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `ANQP_3GPP_CELLULAR` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-3gpp-cellular` | `table` | `name` | `vdom` | `wifi` | - |
| `ANQP_IP_ADDRESS_TYPE` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-ip-address-type` | `table` | `name` | `vdom` | `wifi` | - |
| `ANQP_NAI_REALM` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-nai-realm` | `table` | `name` | `vdom` | `wifi` | - |
| `ANQP_NETWORK_AUTH_TYPE` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-network-auth-type` | `table` | `name` | `vdom` | `wifi` | - |
| `ANQP_ROAMING_CONSORTIUM` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-roaming-consortium` | `table` | `name` | `vdom` | `wifi` | - |
| `ANQP_VENUE_NAME` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-venue-name` | `table` | `name` | `vdom` | `wifi` | - |
| `ANQP_VENUE_URL` | `/api/v2/cmdb/wireless-controller.hotspot20/anqp-venue-url` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_ADVICE_OF_CHARGE` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-advice-of-charge` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_CONN_CAPABILITY` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-conn-capability` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_OPERATOR_NAME` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-operator-name` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_OSU_PROVIDER` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-osu-provider` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_OSU_PROVIDER_NAI` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-osu-provider-nai` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_TERMS_AND_CONDITIONS` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-terms-and-conditions` | `table` | `name` | `vdom` | `wifi` | - |
| `H2QP_WAN_METRIC` | `/api/v2/cmdb/wireless-controller.hotspot20/h2qp-wan-metric` | `table` | `name` | `vdom` | `wifi` | - |
| `HS_PROFILE` | `/api/v2/cmdb/wireless-controller.hotspot20/hs-profile` | `table` | `name` | `vdom` | `wifi` | - |
| `ICON` | `/api/v2/cmdb/wireless-controller.hotspot20/icon` | `table` | `name` | `vdom` | `wifi` | - |
| `QOS_MAP` | `/api/v2/cmdb/wireless-controller.hotspot20/qos-map` | `table` | `name` | `vdom` | `wifi` | - |

### <a id="cmdbztna"></a>`CmdbZtna`

Configuration API (CMDB) endpoints for ztna (/api/v2/cmdb/ztna/*).

Import: `from fortios_api import CmdbZtna`

| Member | Path | Category | `mkey` | Scope | Access Group | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `CONNECTOR_EDGE` | `/api/v2/cmdb/ztna/connector-edge` | `complex` | `-` | `vdom` | `fwgrp` | - |
| `DESTINATION` | `/api/v2/cmdb/ztna/destination` | `table` | `name` | `vdom` | `fwgrp` | - |
| `REVERSE_CONNECTOR` | `/api/v2/cmdb/ztna/reverse-connector` | `table` | `name` | `vdom` | `fwgrp` | - |
| `SERVICE_CONNECTOR` | `/api/v2/cmdb/ztna/service-connector` | `table` | `name` | `vdom` | `fwgrp` | - |
| `TRAFFIC_FORWARD_PROXY` | `/api/v2/cmdb/ztna/traffic-forward-proxy` | `table` | `name` | `vdom` | `fwgrp` | - |
| `WEB_PORTAL` | `/api/v2/cmdb/ztna/web-portal` | `table` | `name` | `vdom` | `vpngrp` | - |
| `WEB_PORTAL_BOOKMARK` | `/api/v2/cmdb/ztna/web-portal-bookmark` | `table` | `name` | `vdom` | `vpngrp` | - |
| `WEB_PROXY` | `/api/v2/cmdb/ztna/web-proxy` | `table` | `name` | `vdom` | `fwgrp` | - |

<a id="monitor-endpoints"></a>
## Monitor Endpoints

| Class | Endpoints | Quick Import |
| --- | :---: | --- |
| [`MonitorApp`](#monitorapp) | 1 | `from fortios_api import MonitorApp` |
| [`MonitorAzure`](#monitorazure) | 2 | `from fortios_api import MonitorAzure` |
| [`MonitorEndpointControl`](#monitorendpointcontrol) | 11 | `from fortios_api import MonitorEndpointControl` |
| [`MonitorExtenderController`](#monitorextendercontroller) | 5 | `from fortios_api import MonitorExtenderController` |
| [`MonitorExtensionController`](#monitorextensioncontroller) | 2 | `from fortios_api import MonitorExtensionController` |
| [`MonitorFirewall`](#monitorfirewall) | 68 | `from fortios_api import MonitorFirewall` |
| [`MonitorFirmware`](#monitorfirmware) | 7 | `from fortios_api import MonitorFirmware` |
| [`MonitorFortiguard`](#monitorfortiguard) | 3 | `from fortios_api import MonitorFortiguard` |
| [`MonitorFortiview`](#monitorfortiview) | 4 | `from fortios_api import MonitorFortiview` |
| [`MonitorGeoip`](#monitorgeoip) | 1 | `from fortios_api import MonitorGeoip` |
| [`MonitorIps`](#monitorips) | 5 | `from fortios_api import MonitorIps` |
| [`MonitorKeyringList`](#monitorkeyringlist) | 1 | `from fortios_api import MonitorKeyringList` |
| [`MonitorLicense`](#monitorlicense) | 5 | `from fortios_api import MonitorLicense` |
| [`MonitorLog`](#monitorlog) | 18 | `from fortios_api import MonitorLog` |
| [`MonitorNetwork`](#monitornetwork) | 10 | `from fortios_api import MonitorNetwork` |
| [`MonitorRegistration`](#monitorregistration) | 14 | `from fortios_api import MonitorRegistration` |
| [`MonitorRouter`](#monitorrouter) | 22 | `from fortios_api import MonitorRouter` |
| [`MonitorSdwan`](#monitorsdwan) | 1 | `from fortios_api import MonitorSdwan` |
| [`MonitorSwitchController`](#monitorswitchcontroller) | 33 | `from fortios_api import MonitorSwitchController` |
| [`MonitorSystem`](#monitorsystem) | 166 | `from fortios_api import MonitorSystem` |
| [`MonitorUser`](#monitoruser) | 48 | `from fortios_api import MonitorUser` |
| [`MonitorUtm`](#monitorutm) | 7 | `from fortios_api import MonitorUtm` |
| [`MonitorVideofilter`](#monitorvideofilter) | 1 | `from fortios_api import MonitorVideofilter` |
| [`MonitorVirtualWan`](#monitorvirtualwan) | 5 | `from fortios_api import MonitorVirtualWan` |
| [`MonitorVpn`](#monitorvpn) | 14 | `from fortios_api import MonitorVpn` |
| [`MonitorVpnCertificate`](#monitorvpncertificate) | 7 | `from fortios_api import MonitorVpnCertificate` |
| [`MonitorWanopt`](#monitorwanopt) | 6 | `from fortios_api import MonitorWanopt` |
| [`MonitorWebUi`](#monitorwebui) | 3 | `from fortios_api import MonitorWebUi` |
| [`MonitorWebcache`](#monitorwebcache) | 2 | `from fortios_api import MonitorWebcache` |
| [`MonitorWebfilter`](#monitorwebfilter) | 8 | `from fortios_api import MonitorWebfilter` |
| [`MonitorWebproxy`](#monitorwebproxy) | 2 | `from fortios_api import MonitorWebproxy` |
| [`MonitorWifi`](#monitorwifi) | 40 | `from fortios_api import MonitorWifi` |

### <a id="monitorapp"></a>`MonitorApp`

Monitor API endpoints for app (/api/v2/monitor/app/*) — live state and actions.

Import: `from fortios_api import MonitorApp`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `HOLD_SIGNATURES` | `/api/v2/monitor/app/hold-signatures` | `GET` | `utmgrp.application-control` | - |

### <a id="monitorazure"></a>`MonitorAzure`

Monitor API endpoints for azure (/api/v2/monitor/azure/*) — live state and actions.

Import: `from fortios_api import MonitorAzure`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `APPLICATION_LIST` | `/api/v2/monitor/azure/application-list` | `GET` | `sysgrp.cfg` | - |
| `APPLICATION_LIST_REFRESH` | `/api/v2/monitor/azure/application-list/refresh` | `POST` | `sysgrp.cfg` | - |

### <a id="monitorendpointcontrol"></a>`MonitorEndpointControl`

Monitor API endpoints for endpoint-control (/api/v2/monitor/endpoint-control/*) — live state and actions.

Import: `from fortios_api import MonitorEndpointControl`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `AVATAR_DOWNLOAD` | `/api/v2/monitor/endpoint-control/avatar/download` | `GET` | `utmgrp.endpoint-control` | `file_download` |
| `EMS_CERT_STATUS` | `/api/v2/monitor/endpoint-control/ems/cert-status` | `GET` | `utmgrp.endpoint-control` | - |
| `EMS_MALWARE_HASH` | `/api/v2/monitor/endpoint-control/ems/malware-hash` | `GET` | `utmgrp.endpoint-control` | - |
| `EMS_STATUS` | `/api/v2/monitor/endpoint-control/ems/status` | `GET` | `utmgrp.endpoint-control` | - |
| `EMS_STATUS_SUMMARY` | `/api/v2/monitor/endpoint-control/ems/status-summary` | `GET` | `utmgrp.endpoint-control` | - |
| `EMS_UNVERIFY_CERT` | `/api/v2/monitor/endpoint-control/ems/unverify-cert` | `POST` | `utmgrp.endpoint-control` | - |
| `EMS_VERIFY_CERT` | `/api/v2/monitor/endpoint-control/ems/verify-cert` | `POST` | `utmgrp.endpoint-control` | - |
| `INSTALLER` | `/api/v2/monitor/endpoint-control/installer` | `GET` | `utmgrp.endpoint-control` | - |
| `INSTALLER_DOWNLOAD` | `/api/v2/monitor/endpoint-control/installer/download` | `GET` | `utmgrp.endpoint-control` | `file_download` |
| `RECORD_LIST` | `/api/v2/monitor/endpoint-control/record-list` | `GET` | `utmgrp.endpoint-control` | - |
| `SUMMARY` | `/api/v2/monitor/endpoint-control/summary` | `GET` | `utmgrp.endpoint-control` | - |

### <a id="monitorextendercontroller"></a>`MonitorExtenderController`

Monitor API endpoints for extender-controller (/api/v2/monitor/extender-controller/*) — live state and actions.

Import: `from fortios_api import MonitorExtenderController`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `EXTENDER` | `/api/v2/monitor/extender-controller/extender` | `GET` | `netgrp.cfg` | - |
| `EXTENDER_DIAGNOSE` | `/api/v2/monitor/extender-controller/extender/diagnose` | `POST` | `netgrp.cfg` | - |
| `EXTENDER_MODEM_FIRMWARE` | `/api/v2/monitor/extender-controller/extender/modem-firmware` | `GET` | `netgrp.cfg` | - |
| `EXTENDER_RESET` | `/api/v2/monitor/extender-controller/extender/reset` | `POST` | `netgrp.cfg` | - |
| `EXTENDER_UPGRADE` | `/api/v2/monitor/extender-controller/extender/upgrade` | `POST` | `sysgrp.mnt` | `file_upload` |

### <a id="monitorextensioncontroller"></a>`MonitorExtensionController`

Monitor API endpoints for extension-controller (/api/v2/monitor/extension-controller/*) — live state and actions.

Import: `from fortios_api import MonitorExtensionController`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `FORTIGATE` | `/api/v2/monitor/extension-controller/fortigate` | `GET` | `netgrp.cfg` | - |
| `LAN_EXTENSION_VDOM_STATUS` | `/api/v2/monitor/extension-controller/lan-extension-vdom-status` | `GET` | `netgrp.cfg` | - |

### <a id="monitorfirewall"></a>`MonitorFirewall`

Monitor API endpoints for firewall (/api/v2/monitor/firewall/*) — live state and actions.

Import: `from fortios_api import MonitorFirewall`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ACL` | `/api/v2/monitor/firewall/acl` | `GET` | `fwgrp.policy` | - |
| `ACL6` | `/api/v2/monitor/firewall/acl6` | `GET` | `fwgrp.policy` | - |
| `ACL6_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/acl6/clear_counters` | `POST` | `fwgrp.policy` | - |
| `ACL_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/acl/clear_counters` | `POST` | `fwgrp.policy` | - |
| `ADDRESS6_DYNAMIC` | `/api/v2/monitor/firewall/address6-dynamic` | `GET` | `fwgrp.address` | - |
| `ADDRESS_DYNAMIC` | `/api/v2/monitor/firewall/address-dynamic` | `GET` | `fwgrp.address` | - |
| `ADDRESS_FQDNS` | `/api/v2/monitor/firewall/address-fqdns` | `GET` | `fwgrp.address` | - |
| `ADDRESS_FQDNS6` | `/api/v2/monitor/firewall/address-fqdns6` | `GET` | `fwgrp.address` | - |
| `CENTRAL_SNAT_MAP` | `/api/v2/monitor/firewall/central-snat-map` | `GET` | `fwgrp.policy` | - |
| `CENTRAL_SNAT_MAP_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/central-snat-map/clear-counters` | `POST` | `fwgrp.policy` | - |
| `CENTRAL_SNAT_MAP_RESET` | `/api/v2/monitor/firewall/central-snat-map/reset` | `POST` | `fwgrp.policy` | - |
| `CHECK_ADDRGRP_EXCLUDE_MAC_MEMBER` | `/api/v2/monitor/firewall/check-addrgrp-exclude-mac-member` | `GET` | `fwgrp.address` | - |
| `CLEARPASS_ADDRESS_ADD` | `/api/v2/monitor/firewall/clearpass-address/add` | `POST` | `fwgrp.address` | - |
| `CLEARPASS_ADDRESS_DELETE` | `/api/v2/monitor/firewall/clearpass-address/delete` | `POST` | `fwgrp.address` | - |
| `DNAT` | `/api/v2/monitor/firewall/dnat` | `GET` | `fwgrp.address` | - |
| `DNAT_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/dnat/clear-counters` | `POST` | `fwgrp.address` | - |
| `DNAT_RESET` | `/api/v2/monitor/firewall/dnat/reset` | `POST` | `fwgrp.address` | - |
| `GTP` | `/api/v2/monitor/firewall/gtp` | `GET` | `utmgrp.mmsgtp` | - |
| `GTP_FLUSH` | `/api/v2/monitor/firewall/gtp/flush` | `POST` | `utmgrp.mmsgtp` | - |
| `GTP_RUNTIME_STATISTICS` | `/api/v2/monitor/firewall/gtp-runtime-statistics` | `GET` | `utmgrp.mmsgtp` | - |
| `GTP_STATISTICS` | `/api/v2/monitor/firewall/gtp-statistics` | `GET` | `utmgrp.mmsgtp` | - |
| `HEALTH` | `/api/v2/monitor/firewall/health` | `GET` | `sysgrp.cfg` | - |
| `INITIAL_POLICY` | `/api/v2/monitor/firewall/initial-policy` | `GET` | `fwgrp.policy` | - |
| `INTERNET_SERVICE_BASIC` | `/api/v2/monitor/firewall/internet-service-basic` | `GET` | `any` | - |
| `INTERNET_SERVICE_DETAILS` | `/api/v2/monitor/firewall/internet-service-details` | `GET` | `fwgrp.address` | - |
| `INTERNET_SERVICE_FQDN` | `/api/v2/monitor/firewall/internet-service-fqdn` | `GET` | `any` | - |
| `INTERNET_SERVICE_FQDN_ICON_IDS` | `/api/v2/monitor/firewall/internet-service-fqdn-icon-ids` | `GET` | `any` | - |
| `INTERNET_SERVICE_MATCH` | `/api/v2/monitor/firewall/internet-service-match` | `GET` | `any` | - |
| `INTERNET_SERVICE_REPUTATION` | `/api/v2/monitor/firewall/internet-service-reputation` | `GET` | `any` | - |
| `IPPOOL` | `/api/v2/monitor/firewall/ippool` | `GET` | `fwgrp.policy` | - |
| `IPPOOL_MAPPING` | `/api/v2/monitor/firewall/ippool/mapping` | `GET` | `fwgrp.policy` | - |
| `LOAD_BALANCE` | `/api/v2/monitor/firewall/load-balance` | `GET` | `fwgrp.others` | - |
| `LOCAL_IN` | `/api/v2/monitor/firewall/local-in` | `GET` | `fwgrp.policy` | - |
| `LOCAL_IN6` | `/api/v2/monitor/firewall/local-in6` | `GET` | `fwgrp.policy` | - |
| `MULTICAST_POLICY` | `/api/v2/monitor/firewall/multicast-policy` | `GET` | `fwgrp.policy` | - |
| `MULTICAST_POLICY6` | `/api/v2/monitor/firewall/multicast-policy6` | `GET` | `fwgrp.policy` | - |
| `MULTICAST_POLICY6_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/multicast-policy6/clear_counters` | `POST` | `fwgrp.policy` | - |
| `MULTICAST_POLICY6_RESET` | `/api/v2/monitor/firewall/multicast-policy6/reset` | `POST` | `fwgrp.policy` | - |
| `MULTICAST_POLICY_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/multicast-policy/clear_counters` | `POST` | `fwgrp.policy` | - |
| `MULTICAST_POLICY_RESET` | `/api/v2/monitor/firewall/multicast-policy/reset` | `POST` | `fwgrp.policy` | - |
| `NETWORK_SERVICE_DYNAMIC` | `/api/v2/monitor/firewall/network-service-dynamic` | `GET` | `fwgrp.address` | - |
| `PER_IP_SHAPER` | `/api/v2/monitor/firewall/per-ip-shaper` | `GET` | `fwgrp.others` | - |
| `PER_IP_SHAPER_RESET` | `/api/v2/monitor/firewall/per-ip-shaper/reset` | `POST` | `fwgrp.others` | - |
| `POLICY` | `/api/v2/monitor/firewall/policy` | `GET` | `fwgrp.policy` | - |
| `POLICY_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/policy/clear_counters` | `POST` | `fwgrp.policy` | - |
| `POLICY_LOOKUP` | `/api/v2/monitor/firewall/policy-lookup` | `GET` | `fwgrp.policy` | - |
| `POLICY_RESET` | `/api/v2/monitor/firewall/policy/reset` | `POST` | `fwgrp.policy` | - |
| `POLICY_UPDATE_GLOBAL_LABEL` | `/api/v2/monitor/firewall/policy/update-global-label` | `POST` | `fwgrp.policy` | - |
| `PROXY_POLICY` | `/api/v2/monitor/firewall/proxy-policy` | `GET` | `fwgrp.policy` | - |
| `PROXY_POLICY_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/proxy-policy/clear_counters` | `POST` | `fwgrp.policy` | - |
| `PROXY_SESSIONS` | `/api/v2/monitor/firewall/proxy/sessions` | `GET` | `sysgrp.cfg` | - |
| `SAAS_APPLICATION` | `/api/v2/monitor/firewall/saas-application` | `GET` | `fwgrp` | - |
| `SDN_CONNECTOR_FILTERS` | `/api/v2/monitor/firewall/sdn-connector-filters` | `GET` | `fwgrp.address` | - |
| `SECURITY_POLICY` | `/api/v2/monitor/firewall/security-policy` | `GET` | `fwgrp.policy` | - |
| `SECURITY_POLICY_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/security-policy/clear_counters` | `POST` | `fwgrp.policy` | - |
| `SECURITY_POLICY_UPDATE_GLOBAL_LABEL` | `/api/v2/monitor/firewall/security-policy/update-global-label` | `POST` | `fwgrp.policy` | - |
| `SESSION6_CLOSE_MULTIPLE` | `/api/v2/monitor/firewall/session6/close-multiple` | `POST` | `sysgrp.cfg` | - |
| `SESSIONS` | `/api/v2/monitor/firewall/sessions` | `GET` | `sysgrp.cfg` | - |
| `SESSION_CLOSE` | `/api/v2/monitor/firewall/session/close` | `POST` | `sysgrp.cfg` | - |
| `SESSION_CLOSE_ALL` | `/api/v2/monitor/firewall/session/close-all` | `POST` | `sysgrp.cfg` | - |
| `SESSION_CLOSE_MULTIPLE` | `/api/v2/monitor/firewall/session/close-multiple` | `POST` | `sysgrp.cfg` | - |
| `SHAPER` | `/api/v2/monitor/firewall/shaper` | `GET` | `fwgrp.others` | - |
| `SHAPER_MULTI_CLASS_SHAPER` | `/api/v2/monitor/firewall/shaper/multi-class-shaper` | `GET` | `fwgrp.others` | - |
| `SHAPER_RESET` | `/api/v2/monitor/firewall/shaper/reset` | `POST` | `fwgrp.others` | - |
| `UUID_LIST` | `/api/v2/monitor/firewall/uuid-list` | `GET` | `fwgrp.address` | - |
| `UUID_TYPE_LOOKUP` | `/api/v2/monitor/firewall/uuid-type-lookup` | `GET` | `fwgrp.address` | - |
| `VIP_OVERLAP` | `/api/v2/monitor/firewall/vip-overlap` | `GET` | `fwgrp.others` | - |
| `ZTNA_FIREWALL_POLICY_CLEAR_COUNTERS` | `/api/v2/monitor/firewall/ztna-firewall-policy/clear-counters` | `POST` | `fwgrp.policy` | - |

### <a id="monitorfirmware"></a>`MonitorFirmware`

Monitor API endpoints for firmware (/api/v2/monitor/firmware/*) — live state and actions.

Import: `from fortios_api import MonitorFirmware`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `EXTENSION_DEVICE` | `/api/v2/monitor/firmware/extension-device` | `GET` | `any` | - |
| `EXTENSION_DEVICE_DOWNLOAD_IMAGE` | `/api/v2/monitor/firmware/extension-device/download-image` | `POST` | `sysgrp.mnt` | - |
| `EXTENSION_DEVICE_IMAGE` | `/api/v2/monitor/firmware/extension-device/image` | `DELETE` | `sysgrp.mnt` | - |
| `EXTENSION_DEVICE_IMAGE_LIST` | `/api/v2/monitor/firmware/extension-device/image-list` | `GET` | `sysgrp.mnt` | - |
| `EXTENSION_DEVICE_TRIGGER_UPDATE` | `/api/v2/monitor/firmware/extension-device/trigger-update` | `POST` | `sysgrp.mnt` | - |
| `EXTENSION_DEVICE_UPDATE_STATUS` | `/api/v2/monitor/firmware/extension-device/update-status` | `GET` | `sysgrp.mnt` | - |
| `EXTENSION_DEVICE_UPLOAD_IMAGE` | `/api/v2/monitor/firmware/extension-device/upload-image` | `POST` | `sysgrp.mnt` | `file_upload` |

### <a id="monitorfortiguard"></a>`MonitorFortiguard`

Monitor API endpoints for fortiguard (/api/v2/monitor/fortiguard/*) — live state and actions.

Import: `from fortios_api import MonitorFortiguard`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ANSWERS` | `/api/v2/monitor/fortiguard/answers` | `GET` | `any` | - |
| `REDIRECT_PORTAL` | `/api/v2/monitor/fortiguard/redirect-portal` | `GET` | `any` | - |
| `SERVICE_COMMUNICATION_STATS` | `/api/v2/monitor/fortiguard/service-communication-stats` | `GET` | `sysgrp.mnt` | - |

### <a id="monitorfortiview"></a>`MonitorFortiview`

Monitor API endpoints for fortiview (/api/v2/monitor/fortiview/*) — live state and actions.

Import: `from fortios_api import MonitorFortiview`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `HISTORICAL_STATISTICS` | `/api/v2/monitor/fortiview/historical-statistics` | `GET` | `ftviewgrp` | - |
| `REALTIME_PROXY_STATISTICS` | `/api/v2/monitor/fortiview/realtime-proxy-statistics` | `GET` | `ftviewgrp` | - |
| `REALTIME_STATISTICS` | `/api/v2/monitor/fortiview/realtime-statistics` | `GET` | `ftviewgrp` | - |
| `SESSION_CANCEL` | `/api/v2/monitor/fortiview/session/cancel` | `POST` | `ftviewgrp` | - |

### <a id="monitorgeoip"></a>`MonitorGeoip`

Monitor API endpoints for geoip (/api/v2/monitor/geoip/*) — live state and actions.

Import: `from fortios_api import MonitorGeoip`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `GEOIP_QUERY` | `/api/v2/monitor/geoip/geoip-query` | `POST` | `sysgrp.cfg` | - |

### <a id="monitorips"></a>`MonitorIps`

Monitor API endpoints for ips (/api/v2/monitor/ips/*) — live state and actions.

Import: `from fortios_api import MonitorIps`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ANOMALY` | `/api/v2/monitor/ips/anomaly` | `GET` | `utmgrp.ips` | - |
| `HOLD_SIGNATURES` | `/api/v2/monitor/ips/hold-signatures` | `GET` | `utmgrp.ips` | - |
| `METADATA` | `/api/v2/monitor/ips/metadata` | `GET` | `utmgrp.ips` | - |
| `RATE_BASED` | `/api/v2/monitor/ips/rate-based` | `GET` | `utmgrp.ips` | - |
| `SESSION_PERFORMANCE` | `/api/v2/monitor/ips/session/performance` | `GET` | `utmgrp.ips` | - |

### <a id="monitorkeyringlist"></a>`MonitorKeyringList`

Monitor API endpoints for keyring-list (/api/v2/monitor/keyring-list/*) — live state and actions.

Import: `from fortios_api import MonitorKeyringList`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `FILE_COMMIT` | `/api/v2/monitor/keyring-list/file/commit` | `POST` | `fwgrp.others` | - |

### <a id="monitorlicense"></a>`MonitorLicense`

Monitor API endpoints for license (/api/v2/monitor/license/*) — live state and actions.

Import: `from fortios_api import MonitorLicense`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `DATABASE_UPGRADE` | `/api/v2/monitor/license/database/upgrade` | `POST` | `sysgrp.upd` | `file_upload` |
| `FORTIANALYZER_STATUS` | `/api/v2/monitor/license/fortianalyzer-status` | `GET` | `secfabgrp` | - |
| `FORTICARE_ORG_LIST` | `/api/v2/monitor/license/forticare-org-list` | `GET` | `sysgrp.cfg` | - |
| `FORTICARE_RESELLERS` | `/api/v2/monitor/license/forticare-resellers` | `GET` | `sysgrp.cfg` | - |
| `STATUS` | `/api/v2/monitor/license/status` | `GET` | `any` | - |

### <a id="monitorlog"></a>`MonitorLog`

Monitor API endpoints for log (/api/v2/monitor/log/*) — live state and actions.

Import: `from fortios_api import MonitorLog`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `AV_ARCHIVE_DOWNLOAD` | `/api/v2/monitor/log/av-archive/download` | `GET` | `loggrp.data-access` | `file_download` |
| `CURRENT_DISK_USAGE` | `/api/v2/monitor/log/current-disk-usage` | `GET` | `loggrp.data-access` | - |
| `DEVICE_STATE` | `/api/v2/monitor/log/device/state` | `GET` | `loggrp.data-access` | - |
| `FEATURE_SET` | `/api/v2/monitor/log/feature-set` | `GET` | `loggrp.data-access` | - |
| `FORTIANALYZER` | `/api/v2/monitor/log/fortianalyzer` | `GET` | `loggrp.config` | - |
| `FORTIANALYZER_QUEUE` | `/api/v2/monitor/log/fortianalyzer-queue` | `GET` | `loggrp.config` | - |
| `FORTICLOUD` | `/api/v2/monitor/log/forticloud` | `GET` | `loggrp.config` | - |
| `FORTICLOUD_CONNECTION` | `/api/v2/monitor/log/forticloud/connection` | `GET` | `loggrp.config` | - |
| `FORTICLOUD_REPORT_DOWNLOAD` | `/api/v2/monitor/log/forticloud-report/download` | `GET` | `loggrp.data-access` | `file_download` |
| `FORTICLOUD_REPORT_LIST` | `/api/v2/monitor/log/forticloud-report-list` | `GET` | `loggrp.data-access` | - |
| `HISTORIC_DAILY_REMOTE_LOGS` | `/api/v2/monitor/log/historic-daily-remote-logs` | `GET` | `loggrp.data-access` | - |
| `HOURLY_DISK_USAGE` | `/api/v2/monitor/log/hourly-disk-usage` | `GET` | `loggrp.data-access` | - |
| `LOCAL_REPORT_DELETE` | `/api/v2/monitor/log/local-report/delete` | `POST` | `loggrp.data-access` | - |
| `LOCAL_REPORT_DOWNLOAD` | `/api/v2/monitor/log/local-report/download` | `GET` | `loggrp.data-access` | `file_download` |
| `LOCAL_REPORT_LIST` | `/api/v2/monitor/log/local-report-list` | `GET` | `loggrp.report-access` | - |
| `POLICY_ARCHIVE_DOWNLOAD` | `/api/v2/monitor/log/policy-archive/download` | `GET` | `loggrp.data-access` | `file_download` |
| `STATS` | `/api/v2/monitor/log/stats` | `GET` | `loggrp.data-access` | - |
| `STATS_RESET` | `/api/v2/monitor/log/stats/reset` | `POST` | `loggrp.data-access` | - |

### <a id="monitornetwork"></a>`MonitorNetwork`

Monitor API endpoints for network (/api/v2/monitor/network/*) — live state and actions.

Import: `from fortios_api import MonitorNetwork`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ARP` | `/api/v2/monitor/network/arp` | `GET` | `sysgrp.cfg` | - |
| `DDNS_LOOKUP` | `/api/v2/monitor/network/ddns/lookup` | `GET` | `sysgrp.cfg` | - |
| `DDNS_SERVERS` | `/api/v2/monitor/network/ddns/servers` | `GET` | `sysgrp.cfg` | - |
| `DEBUG_FLOW_START` | `/api/v2/monitor/network/debug-flow/start` | `POST` | `netgrp.packet-capture` | - |
| `DEBUG_FLOW_STOP` | `/api/v2/monitor/network/debug-flow/stop` | `POST` | `netgrp.packet-capture` | - |
| `DNS_LATENCY` | `/api/v2/monitor/network/dns/latency` | `GET` | `sysgrp.cfg` | - |
| `FORTIGUARD_LIVE_SERVICES_LATENCY` | `/api/v2/monitor/network/fortiguard/live-services-latency` | `GET` | `sysgrp.cfg` | `deprecated` |
| `LLDP_NEIGHBORS` | `/api/v2/monitor/network/lldp/neighbors` | `GET` | `netgrp` | - |
| `LLDP_PORTS` | `/api/v2/monitor/network/lldp/ports` | `GET` | `netgrp` | - |
| `REVERSE_IP_LOOKUP` | `/api/v2/monitor/network/reverse-ip-lookup` | `GET` | `any` | - |

### <a id="monitorregistration"></a>`MonitorRegistration`

Monitor API endpoints for registration (/api/v2/monitor/registration/*) — live state and actions.

Import: `from fortios_api import MonitorRegistration`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `FORTICARE_ADD_LICENSE` | `/api/v2/monitor/registration/forticare/add-license` | `POST` | `sysgrp.cfg` | - |
| `FORTICARE_CHECK_CONNECTIVITY` | `/api/v2/monitor/registration/forticare/check-connectivity` | `GET` | `sysgrp.cfg` | - |
| `FORTICARE_CREATE` | `/api/v2/monitor/registration/forticare/create` | `POST` | `sysgrp.cfg` | - |
| `FORTICARE_DEREGISTER_DEVICE` | `/api/v2/monitor/registration/forticare/deregister-device` | `POST` | `sysgrp.cfg` | - |
| `FORTICARE_LOGIN` | `/api/v2/monitor/registration/forticare/login` | `POST` | `sysgrp.cfg` | - |
| `FORTICARE_TRANSFER` | `/api/v2/monitor/registration/forticare/transfer` | `POST` | `sysgrp.cfg` | - |
| `FORTICLOUD_DEVICE_STATUS` | `/api/v2/monitor/registration/forticloud/device-status` | `GET` | `sysgrp.cfg` | - |
| `FORTICLOUD_DISCLAIMER` | `/api/v2/monitor/registration/forticloud/disclaimer` | `GET` | `sysgrp.cfg` | - |
| `FORTICLOUD_DOMAINS` | `/api/v2/monitor/registration/forticloud/domains` | `GET` | `sysgrp.cfg` | - |
| `FORTICLOUD_LOGIN` | `/api/v2/monitor/registration/forticloud/login` | `POST` | `sysgrp.cfg` | - |
| `FORTICLOUD_LOGOUT` | `/api/v2/monitor/registration/forticloud/logout` | `POST` | `sysgrp.cfg` | - |
| `FORTICLOUD_MIGRATE` | `/api/v2/monitor/registration/forticloud/migrate` | `POST` | `sysgrp.cfg` | - |
| `FORTICLOUD_REGISTER_DEVICE` | `/api/v2/monitor/registration/forticloud/register-device` | `POST` | `sysgrp.cfg` | - |
| `VDOM_ADD_LICENSE` | `/api/v2/monitor/registration/vdom/add-license` | `POST` | `sysgrp.cfg` | - |

### <a id="monitorrouter"></a>`MonitorRouter`

Monitor API endpoints for router (/api/v2/monitor/router/*) — live state and actions.

Import: `from fortios_api import MonitorRouter`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `BGP_CLEAR_SOFT_IN` | `/api/v2/monitor/router/bgp/clear-soft-in` | `POST` | `netgrp.route-cfg` | - |
| `BGP_CLEAR_SOFT_OUT` | `/api/v2/monitor/router/bgp/clear-soft-out` | `POST` | `netgrp.route-cfg` | - |
| `BGP_NEIGHBORS` | `/api/v2/monitor/router/bgp/neighbors` | `GET` | `netgrp.route-cfg` | - |
| `BGP_NEIGHBORS6` | `/api/v2/monitor/router/bgp/neighbors6` | `GET` | `netgrp.route-cfg` | - |
| `BGP_NEIGHBORS_STATISTICS` | `/api/v2/monitor/router/bgp/neighbors-statistics` | `GET` | `netgrp.route-cfg` | - |
| `BGP_PATHS` | `/api/v2/monitor/router/bgp/paths` | `GET` | `netgrp.route-cfg` | - |
| `BGP_PATHS6` | `/api/v2/monitor/router/bgp/paths6` | `GET` | `netgrp.route-cfg` | - |
| `BGP_PATHS_STATISTICS` | `/api/v2/monitor/router/bgp/paths-statistics` | `GET` | `netgrp.route-cfg` | - |
| `BGP_SOFT_RESET_NEIGHBOR` | `/api/v2/monitor/router/bgp/soft-reset-neighbor` | `POST` | `netgrp.route-cfg` | - |
| `CHARTS` | `/api/v2/monitor/router/charts` | `GET` | `netgrp.route-cfg` | - |
| `IPV4` | `/api/v2/monitor/router/ipv4` | `GET` | `netgrp.route-cfg` | - |
| `IPV6` | `/api/v2/monitor/router/ipv6` | `GET` | `netgrp.route-cfg` | - |
| `LOOKUP` | `/api/v2/monitor/router/lookup` | `GET` | `netgrp.route-cfg` | - |
| `LOOKUP_HA_PEER` | `/api/v2/monitor/router/lookup/ha-peer` | `GET` | `netgrp.route-cfg` | - |
| `LOOKUP_POLICY` | `/api/v2/monitor/router/lookup-policy` | `GET` | `netgrp.route-cfg` | - |
| `OSPF_NEIGHBORS` | `/api/v2/monitor/router/ospf/neighbors` | `GET` | `netgrp.route-cfg` | - |
| `POLICY` | `/api/v2/monitor/router/policy` | `GET` | `netgrp.route-cfg` | - |
| `POLICY6` | `/api/v2/monitor/router/policy6` | `GET` | `netgrp.route-cfg` | - |
| `SDWAN_ROUTES` | `/api/v2/monitor/router/sdwan/routes` | `GET` | `netgrp.route-cfg` | - |
| `SDWAN_ROUTES6` | `/api/v2/monitor/router/sdwan/routes6` | `GET` | `netgrp.route-cfg` | - |
| `SDWAN_ROUTES_STATISTICS` | `/api/v2/monitor/router/sdwan/routes-statistics` | `GET` | `netgrp.route-cfg` | - |
| `STATISTICS` | `/api/v2/monitor/router/statistics` | `GET` | `sysgrp.cfg` | - |

### <a id="monitorsdwan"></a>`MonitorSdwan`

Monitor API endpoints for sdwan (/api/v2/monitor/sdwan/*) — live state and actions.

Import: `from fortios_api import MonitorSdwan`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `LINK_MONITOR_METRICS_REPORT` | `/api/v2/monitor/sdwan/link-monitor-metrics/report` | `POST` | `netgrp.cfg` | - |

### <a id="monitorswitchcontroller"></a>`MonitorSwitchController`

Monitor API endpoints for switch-controller (/api/v2/monitor/switch-controller/*) — live state and actions.

Import: `from fortios_api import MonitorSwitchController`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `DETECTED_DEVICE` | `/api/v2/monitor/switch-controller/detected-device` | `GET` | `wifi` | - |
| `FSW_FIRMWARE` | `/api/v2/monitor/switch-controller/fsw-firmware` | `GET` | `wifi` | - |
| `FSW_FIRMWARE_DOWNLOAD` | `/api/v2/monitor/switch-controller/fsw-firmware/download` | `POST` | `wifi` | - |
| `FSW_FIRMWARE_PUSH` | `/api/v2/monitor/switch-controller/fsw-firmware/push` | `POST` | `wifi` | - |
| `FSW_FIRMWARE_UPLOAD` | `/api/v2/monitor/switch-controller/fsw-firmware/upload` | `POST` | `wifi` | `file_upload` |
| `ISL_LOCKDOWN_STATUS` | `/api/v2/monitor/switch-controller/isl-lockdown/status` | `GET` | `wifi` | - |
| `ISL_LOCKDOWN_UPDATE` | `/api/v2/monitor/switch-controller/isl-lockdown/update` | `POST` | `wifi` | - |
| `KNOWN_NAC_DEVICE_CRITERIA_LIST` | `/api/v2/monitor/switch-controller/known-nac-device-criteria-list` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_BIOS` | `/api/v2/monitor/switch-controller/managed-switch/bios` | `GET` | `any` | - |
| `MANAGED_SWITCH_BOUNCE_PORT` | `/api/v2/monitor/switch-controller/managed-switch/bounce-port` | `POST` | `wifi` | - |
| `MANAGED_SWITCH_CABLE_STATUS` | `/api/v2/monitor/switch-controller/managed-switch/cable-status` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_CONFIG_SYNC` | `/api/v2/monitor/switch-controller/managed-switch/config-sync` | `POST` | `wifi` | - |
| `MANAGED_SWITCH_DHCP_SNOOPING` | `/api/v2/monitor/switch-controller/managed-switch/dhcp-snooping` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_FACEPLATE_XML` | `/api/v2/monitor/switch-controller/managed-switch/faceplate-xml` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_FACTORY_RESET` | `/api/v2/monitor/switch-controller/managed-switch/factory-reset` | `POST` | `wifi` | - |
| `MANAGED_SWITCH_HEALTH_STATUS` | `/api/v2/monitor/switch-controller/managed-switch/health-status` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_MODELS` | `/api/v2/monitor/switch-controller/managed-switch/models` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_POE_RESET` | `/api/v2/monitor/switch-controller/managed-switch/poe-reset` | `POST` | `wifi` | - |
| `MANAGED_SWITCH_PORT_HEALTH` | `/api/v2/monitor/switch-controller/managed-switch/port-health` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_PORT_STATS` | `/api/v2/monitor/switch-controller/managed-switch/port-stats` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_PORT_STATS_RESET` | `/api/v2/monitor/switch-controller/managed-switch/port-stats-reset` | `POST` | `wifi` | - |
| `MANAGED_SWITCH_RESTART` | `/api/v2/monitor/switch-controller/managed-switch/restart` | `POST` | `wifi` | - |
| `MANAGED_SWITCH_STATUS` | `/api/v2/monitor/switch-controller/managed-switch/status` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_TRANSCEIVERS` | `/api/v2/monitor/switch-controller/managed-switch/transceivers` | `GET` | `any` | - |
| `MANAGED_SWITCH_TX_RX` | `/api/v2/monitor/switch-controller/managed-switch/tx-rx` | `GET` | `wifi` | - |
| `MANAGED_SWITCH_UPDATE` | `/api/v2/monitor/switch-controller/managed-switch/update` | `POST` | `wifi` | - |
| `MATCHED_DEVICES` | `/api/v2/monitor/switch-controller/matched-devices` | `GET` | `wifi` | - |
| `MCLAG_ICL_ELIGIBLE_PEER` | `/api/v2/monitor/switch-controller/mclag-icl/eligible-peer` | `GET` | `wifi` | - |
| `MCLAG_ICL_SET_TIER1` | `/api/v2/monitor/switch-controller/mclag-icl/set-tier1` | `POST` | `wifi` | - |
| `MCLAG_ICL_SET_TIER_PLUS` | `/api/v2/monitor/switch-controller/mclag-icl/set-tier-plus` | `POST` | `wifi` | - |
| `MCLAG_ICL_TIER_PLUS_CANDIDATES` | `/api/v2/monitor/switch-controller/mclag-icl/tier-plus-candidates` | `GET` | `wifi` | - |
| `NAC_DEVICE_STATS` | `/api/v2/monitor/switch-controller/nac-device/stats` | `GET` | `wifi` | - |
| `RECOMMENDATION_PSE_CONFIG` | `/api/v2/monitor/switch-controller/recommendation/pse-config` | `POST` | `wifi` | - |

### <a id="monitorsystem"></a>`MonitorSystem`

Monitor API endpoints for system (/api/v2/monitor/system/*) — live state and actions.

Import: `from fortios_api import MonitorSystem`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ACME_CERTIFICATE_STATUS` | `/api/v2/monitor/system/acme-certificate-status` | `GET` | `any` | - |
| `ACQUIRED_DNS` | `/api/v2/monitor/system/acquired-dns` | `GET` | `any` | - |
| `ADMIN_CHANGE_VDOM_MODE` | `/api/v2/monitor/system/admin/change-vdom-mode` | `POST` | `sysgrp.cfg` | - |
| `API_USER_GENERATE_KEY` | `/api/v2/monitor/system/api-user/generate-key` | `POST` | `sysgrp.admin` | - |
| `AUTOMATION_ACTION_STATS` | `/api/v2/monitor/system/automation-action/stats` | `GET` | `sysgrp.admin` | - |
| `AUTOMATION_STITCH_STATS` | `/api/v2/monitor/system/automation-stitch/stats` | `GET` | `sysgrp.admin` | - |
| `AUTOMATION_STITCH_TEST` | `/api/v2/monitor/system/automation-stitch/test` | `POST` | `sysgrp.admin` | - |
| `AUTOMATION_STITCH_WEBHOOK` | `/api/v2/monitor/system/automation-stitch/webhook` | `POST` | `secfabgrp.csfsys` | - |
| `AVAILABLE_CERTIFICATES` | `/api/v2/monitor/system/available-certificates` | `GET` | `any` | - |
| `AVAILABLE_INTERFACES` | `/api/v2/monitor/system/available-interfaces` | `GET` | `any` | - |
| `AVAILABLE_INTERFACES_META` | `/api/v2/monitor/system/available-interfaces/meta` | `GET` | `any` | - |
| `BOTNET` | `/api/v2/monitor/system/botnet` | `GET` | `sysgrp.cfg` | - |
| `BOTNET_DOMAINS` | `/api/v2/monitor/system/botnet-domains` | `GET` | `sysgrp.cfg` | - |
| `BOTNET_DOMAINS_HITS` | `/api/v2/monitor/system/botnet-domains/hits` | `GET` | `sysgrp.cfg` | - |
| `BOTNET_DOMAINS_STAT` | `/api/v2/monitor/system/botnet-domains/stat` | `GET` | `sysgrp.cfg` | - |
| `BOTNET_STAT` | `/api/v2/monitor/system/botnet/stat` | `GET` | `sysgrp.cfg` | - |
| `CELLULAR_MODEM_FIRMWARE` | `/api/v2/monitor/system/cellular-modem/firmware` | `GET` | `sysgrp.cfg` | - |
| `CELLULAR_MODEM_STATUS` | `/api/v2/monitor/system/cellular-modem/status` | `GET` | `sysgrp.cfg` | - |
| `CELLULAR_MODEM_UPGRADE` | `/api/v2/monitor/system/cellular-modem/upgrade` | `POST` | `sysgrp.cfg` | `file_upload` |
| `CENTRAL_MANAGEMENT_STATUS` | `/api/v2/monitor/system/central-management/status` | `GET` | `sysgrp.cfg` | - |
| `CERTIFICATE_DOWNLOAD` | `/api/v2/monitor/system/certificate/download` | `GET` | `vpngrp` | `file_download` |
| `CERTIFICATE_READ_INFO` | `/api/v2/monitor/system/certificate/read-info` | `POST` | `any` | - |
| `CHANGE_PASSWORD` | `/api/v2/monitor/system/change-password` | `POST` | `any` | `deprecated` |
| `CHECK_PORT_AVAILABILITY` | `/api/v2/monitor/system/check-port-availability` | `GET` | `sysgrp.cfg` | - |
| `CLUSTER_STATE` | `/api/v2/monitor/system/cluster/state` | `GET` | `sysgrp.cfg` | - |
| `COM_LOG_DOWNLOAD` | `/api/v2/monitor/system/com-log/download` | `GET` | `sysgrp.cfg` | `file_download` |
| `COM_LOG_DUMP` | `/api/v2/monitor/system/com-log/dump` | `POST` | `sysgrp.cfg` | - |
| `COM_LOG_UPDATE` | `/api/v2/monitor/system/com-log/update` | `GET` | `sysgrp.cfg` | - |
| `CONFIG_BACKUP` | `/api/v2/monitor/system/config/backup` | `POST` | `sysgrp.mnt` | `file_download` |
| `CONFIG_ERROR_LOG_DOWNLOAD` | `/api/v2/monitor/system/config-error-log/download` | `GET` | `sysgrp.cfg` | `file_download` |
| `CONFIG_RESTORE` | `/api/v2/monitor/system/config/restore` | `POST` | `sysgrp.mnt` | `file_upload` |
| `CONFIG_RESTORE_STATUS` | `/api/v2/monitor/system/config/restore-status` | `GET` | `sysgrp.mnt` | - |
| `CONFIG_REVISION` | `/api/v2/monitor/system/config-revision` | `GET` | `sysgrp.cfg` | - |
| `CONFIG_REVISION_DELETE` | `/api/v2/monitor/system/config-revision/delete` | `POST` | `sysgrp.cfg` | - |
| `CONFIG_REVISION_FILE` | `/api/v2/monitor/system/config-revision/file` | `GET` | `sysgrp.cfg` | `file_download` |
| `CONFIG_REVISION_INFO` | `/api/v2/monitor/system/config-revision/info` | `GET` | `sysgrp.cfg` | - |
| `CONFIG_REVISION_SAVE` | `/api/v2/monitor/system/config-revision/save` | `POST` | `sysgrp.cfg` | - |
| `CONFIG_REVISION_UPDATE_COMMENTS` | `/api/v2/monitor/system/config-revision/update-comments` | `POST` | `sysgrp.cfg` | - |
| `CONFIG_SCRIPT` | `/api/v2/monitor/system/config-script` | `GET` | `sysgrp.cfg` | - |
| `CONFIG_SCRIPT_DELETE` | `/api/v2/monitor/system/config-script/delete` | `POST` | `sysgrp.cfg` | - |
| `CONFIG_SCRIPT_RUN` | `/api/v2/monitor/system/config-script/run` | `POST` | `sysgrp.cfg` | - |
| `CONFIG_SCRIPT_UPLOAD` | `/api/v2/monitor/system/config-script/upload` | `POST` | `sysgrp.cfg` | `file_upload` |
| `CONFIG_SYNC_STATUS` | `/api/v2/monitor/system/config-sync/status` | `GET` | `sysgrp.cfg` | - |
| `CONFIG_USB_FILELIST` | `/api/v2/monitor/system/config/usb-filelist` | `GET` | `sysgrp.cfg` | - |
| `CRASH_LOG_DOWNLOAD` | `/api/v2/monitor/system/crash-log/download` | `GET` | `sysgrp.mnt` | `file_download` |
| `CSF` | `/api/v2/monitor/system/csf` | `GET` | `any` | - |
| `CSF_PENDING_AUTHORIZATIONS` | `/api/v2/monitor/system/csf/pending-authorizations` | `GET` | `secfabgrp.csfsys` | - |
| `CSF_REGISTER_APPLIANCE` | `/api/v2/monitor/system/csf/register-appliance` | `POST` | `secfabgrp.csfsys` | - |
| `CSF_UPSTREAM_AUTHORIZE` | `/api/v2/monitor/system/csf/upstream-authorize` | `POST` | `secfabgrp.csfsys` | - |
| `CSF_UPSTREAM_STATUS` | `/api/v2/monitor/system/csf/upstream-status` | `GET` | `secfabgrp.csfsys` | - |
| `CURRENT_ADMINS` | `/api/v2/monitor/system/current-admins` | `GET` | `sysgrp.cfg` | - |
| `DEBUG_DOWNLOAD` | `/api/v2/monitor/system/debug/download` | `GET` | `sysgrp.cfg` | `file_download` |
| `DHCP` | `/api/v2/monitor/system/dhcp` | `GET` | `netgrp.cfg` | - |
| `DHCP6_REVOKE` | `/api/v2/monitor/system/dhcp6/revoke` | `POST` | `netgrp.cfg` | - |
| `DHCP_CONVERT_FROM_TEMPLATE` | `/api/v2/monitor/system/dhcp/convert-from-template` | `GET` | `netgrp.cfg` | - |
| `DHCP_REVOKE` | `/api/v2/monitor/system/dhcp/revoke` | `POST` | `netgrp.cfg` | - |
| `DISCONNECT_ADMINS` | `/api/v2/monitor/system/disconnect-admins` | `POST` | `sysgrp.cfg` | - |
| `EP_3G_MODEM` | `/api/v2/monitor/system/3g-modem` | `GET` | `sysgrp.cfg` | - |
| `EXTERNAL_RESOURCE_DYNAMIC` | `/api/v2/monitor/system/external-resource/dynamic` | `POST` | `sysgrp.cfg` | - |
| `EXTERNAL_RESOURCE_ENTRY_LIST` | `/api/v2/monitor/system/external-resource/entry-list` | `GET` | `sysgrp.cfg` | - |
| `EXTERNAL_RESOURCE_GENERIC_ADDRESS` | `/api/v2/monitor/system/external-resource/generic-address` | `POST` | `sysgrp.cfg` | - |
| `EXTERNAL_RESOURCE_REFRESH` | `/api/v2/monitor/system/external-resource/refresh` | `POST` | `sysgrp.cfg` | - |
| `EXTERNAL_RESOURCE_VALIDATE_JSONPATH` | `/api/v2/monitor/system/external-resource/validate-jsonpath` | `GET` | `sysgrp.cfg` | - |
| `FIRMWARE` | `/api/v2/monitor/system/firmware` | `GET` | `sysgrp.mnt` | - |
| `FIRMWARE_UPGRADE` | `/api/v2/monitor/system/firmware/upgrade` | `POST` | `sysgrp.mnt` | `file_upload` |
| `FIRMWARE_UPGRADE_PATHS` | `/api/v2/monitor/system/firmware/upgrade-paths` | `GET` | `sysgrp.mnt` | - |
| `FORTIGUARD_CLEAR_STATISTICS` | `/api/v2/monitor/system/fortiguard/clear-statistics` | `POST` | `sysgrp.cfg` | - |
| `FORTIGUARD_MANUAL_UPDATE` | `/api/v2/monitor/system/fortiguard/manual-update` | `POST` | `sysgrp` | `file_upload` |
| `FORTIGUARD_SERVER_INFO` | `/api/v2/monitor/system/fortiguard/server-info` | `GET` | `sysgrp.cfg` | - |
| `FORTIGUARD_TEST_AVAILABILITY` | `/api/v2/monitor/system/fortiguard/test-availability` | `POST` | `sysgrp.cfg` | - |
| `FORTIGUARD_UPDATE` | `/api/v2/monitor/system/fortiguard/update` | `POST` | `sysgrp.cfg` | - |
| `FORTIMANAGER_BACKUP_ACTION` | `/api/v2/monitor/system/fortimanager/backup-action` | `POST` | `fwgrp` | - |
| `FORTIMANAGER_BACKUP_DETAILS` | `/api/v2/monitor/system/fortimanager/backup-details` | `GET` | `fwgrp` | - |
| `FORTIMANAGER_BACKUP_SUMMARY` | `/api/v2/monitor/system/fortimanager/backup-summary` | `GET` | `fwgrp` | - |
| `FSCK_START` | `/api/v2/monitor/system/fsck/start` | `POST` | `sysgrp.cfg` | - |
| `FSCK_STATUS` | `/api/v2/monitor/system/fsck/status` | `GET` | `any` | - |
| `GLOBAL_RESOURCES` | `/api/v2/monitor/system/global-resources` | `GET` | `sysgrp.cfg` | - |
| `GLOBAL_SEARCH` | `/api/v2/monitor/system/global-search` | `GET` | `any` | - |
| `HA_BACKUP_HB_USED` | `/api/v2/monitor/system/ha-backup-hb-used` | `GET` | `sysgrp.cfg` | - |
| `HA_CHECKSUMS` | `/api/v2/monitor/system/ha-checksums` | `GET` | `sysgrp.cfg` | - |
| `HA_HISTORY` | `/api/v2/monitor/system/ha-history` | `GET` | `sysgrp.cfg` | - |
| `HA_HW_INTERFACE` | `/api/v2/monitor/system/ha-hw-interface` | `GET` | `sysgrp.cfg` | - |
| `HA_NONSYNC_CHECKSUMS` | `/api/v2/monitor/system/ha-nonsync-checksums` | `GET` | `sysgrp.cfg` | - |
| `HA_PEER` | `/api/v2/monitor/system/ha-peer` | `GET` | `sysgrp.cfg` | - |
| `HA_PEER_DISCONNECT` | `/api/v2/monitor/system/ha-peer/disconnect` | `POST` | `sysgrp.cfg` | - |
| `HA_PEER_UPDATE` | `/api/v2/monitor/system/ha-peer/update` | `POST` | `sysgrp.cfg` | - |
| `HA_STATISTICS` | `/api/v2/monitor/system/ha-statistics` | `GET` | `sysgrp.cfg` | - |
| `HA_TABLE_CHECKSUMS` | `/api/v2/monitor/system/ha-table-checksums` | `GET` | `sysgrp.cfg` | - |
| `HA_TABLE_CONFIGURATION` | `/api/v2/monitor/system/ha-table-configuration` | `GET` | `sysgrp.cfg` | - |
| `HSCALEFW_LICENSE_UPLOAD` | `/api/v2/monitor/system/hscalefw-license/upload` | `POST` | `sysgrp.cfg` | - |
| `INTERFACE` | `/api/v2/monitor/system/interface` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_CONNECTED_ADMINS_INFO` | `/api/v2/monitor/system/interface-connected-admins-info` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_DHCP_RENEW` | `/api/v2/monitor/system/interface/dhcp-renew` | `POST` | `netgrp.cfg` | - |
| `INTERFACE_DHCP_STATUS` | `/api/v2/monitor/system/interface/dhcp-status` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_KERNEL_INTERFACES` | `/api/v2/monitor/system/interface/kernel-interfaces` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_POE` | `/api/v2/monitor/system/interface/poe` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_POE_USAGE` | `/api/v2/monitor/system/interface/poe-usage` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_SPEED_TEST_STATUS` | `/api/v2/monitor/system/interface/speed-test-status` | `GET` | `netgrp.cfg` | - |
| `INTERFACE_SPEED_TEST_TRIGGER` | `/api/v2/monitor/system/interface/speed-test-trigger` | `POST` | `netgrp.cfg` | - |
| `INTERFACE_TRANSCEIVERS` | `/api/v2/monitor/system/interface/transceivers` | `GET` | `any` | - |
| `INTERFACE_WAKE_ON_LAN` | `/api/v2/monitor/system/interface/wake-on-lan` | `POST` | `netgrp.cfg` | - |
| `IPAM_LIST` | `/api/v2/monitor/system/ipam/list` | `GET` | `sysgrp.cfg` | - |
| `IPAM_STATUS` | `/api/v2/monitor/system/ipam/status` | `GET` | `sysgrp.cfg` | - |
| `IPAM_UTILIZATION` | `/api/v2/monitor/system/ipam/utilization` | `GET` | `sysgrp.cfg` | - |
| `IPCONF` | `/api/v2/monitor/system/ipconf` | `GET` | `netgrp.cfg` | - |
| `LINK_MONITOR` | `/api/v2/monitor/system/link-monitor` | `GET` | `sysgrp.cfg` | - |
| `LOGDISK_FORMAT` | `/api/v2/monitor/system/logdisk/format` | `POST` | `loggrp.data-access` | - |
| `LTE_MODEM_STATUS` | `/api/v2/monitor/system/lte-modem/status` | `GET` | `sysgrp.cfg` | - |
| `LTE_MODEM_UPGRADE` | `/api/v2/monitor/system/lte-modem/upgrade` | `POST` | `sysgrp.cfg` | - |
| `LTE_MODEM_UPLOAD` | `/api/v2/monitor/system/lte-modem/upload` | `POST` | `sysgrp.cfg` | `file_upload` |
| `MODEM` | `/api/v2/monitor/system/modem` | `GET` | `sysgrp.cfg` | - |
| `MODEM_CONNECT` | `/api/v2/monitor/system/modem/connect` | `POST` | `sysgrp.cfg` | - |
| `MODEM_DISCONNECT` | `/api/v2/monitor/system/modem/disconnect` | `POST` | `sysgrp.cfg` | - |
| `MODEM_RESET` | `/api/v2/monitor/system/modem/reset` | `POST` | `sysgrp.cfg` | - |
| `MODEM_UPDATE` | `/api/v2/monitor/system/modem/update` | `POST` | `sysgrp.cfg` | - |
| `MONITOR_SENSOR` | `/api/v2/monitor/system/monitor-sensor` | `GET` | `sysgrp.cfg` | - |
| `NTP_STATUS` | `/api/v2/monitor/system/ntp/status` | `GET` | `netgrp.cfg` | - |
| `OBJECT_USAGE` | `/api/v2/monitor/system/object/usage` | `GET` | `any` | - |
| `OS_REBOOT` | `/api/v2/monitor/system/os/reboot` | `POST` | `sysgrp.cfg` | `file_download` |
| `OS_SHUTDOWN` | `/api/v2/monitor/system/os/shutdown` | `POST` | `sysgrp.cfg` | `file_download` |
| `PASSWORD_POLICY_CONFORM` | `/api/v2/monitor/system/password-policy-conform` | `POST` | `any` | - |
| `PERFORMANCE_STATUS` | `/api/v2/monitor/system/performance/status` | `GET` | `sysgrp.cfg` | - |
| `PRIVATE_DATA_ENCRYPTION_SET` | `/api/v2/monitor/system/private-data-encryption/set` | `POST` | `sysgrp.cfg` | `deprecated` |
| `PROCESS_KILL` | `/api/v2/monitor/system/process/kill` | `POST` | `sysgrp.cfg` | - |
| `RESOLVE_FQDN` | `/api/v2/monitor/system/resolve-fqdn` | `GET` | `any` | - |
| `RESOURCE_USAGE` | `/api/v2/monitor/system/resource/usage` | `GET` | `sysgrp.cfg` | - |
| `RUNNING_PROCESSES` | `/api/v2/monitor/system/running-processes` | `GET` | `sysgrp.cfg` | - |
| `SANDBOX_CLOUD_REGIONS` | `/api/v2/monitor/system/sandbox/cloud-regions` | `GET` | `sysgrp.cfg` | - |
| `SANDBOX_CONNECTION` | `/api/v2/monitor/system/sandbox/connection` | `GET` | `sysgrp.cfg` | - |
| `SANDBOX_DETECT` | `/api/v2/monitor/system/sandbox/detect` | `GET` | `sysgrp.cfg` | - |
| `SANDBOX_STATS` | `/api/v2/monitor/system/sandbox/stats` | `GET` | `sysgrp.cfg` | - |
| `SANDBOX_STATUS` | `/api/v2/monitor/system/sandbox/status` | `GET` | `sysgrp.cfg` | - |
| `SDN_CONNECTOR_NSX_SECURITY_TAGS` | `/api/v2/monitor/system/sdn-connector/nsx-security-tags` | `GET` | `sysgrp.cfg` | - |
| `SDN_CONNECTOR_STATUS` | `/api/v2/monitor/system/sdn-connector/status` | `GET` | `sysgrp.cfg` | - |
| `SDN_CONNECTOR_UPDATE` | `/api/v2/monitor/system/sdn-connector/update` | `POST` | `sysgrp.cfg` | - |
| `SDN_CONNECTOR_VALIDATE_GCP_KEY` | `/api/v2/monitor/system/sdn-connector/validate-gcp-key` | `POST` | `any` | - |
| `SECURITY_RATING` | `/api/v2/monitor/system/security-rating` | `GET` | `secfabgrp.csfsys` | - |
| `SECURITY_RATING_HISTORY` | `/api/v2/monitor/system/security-rating/history` | `GET` | `secfabgrp.csfsys` | - |
| `SECURITY_RATING_STATUS` | `/api/v2/monitor/system/security-rating/status` | `GET` | `secfabgrp.csfsys` | - |
| `SECURITY_RATING_SUPPORTED_REPORTS` | `/api/v2/monitor/system/security-rating/supported-reports` | `GET` | `secfabgrp.csfsys` | - |
| `SECURITY_RATING_TRIGGER` | `/api/v2/monitor/system/security-rating/trigger` | `POST` | `secfabgrp.csfsys` | - |
| `SENSOR_INFO` | `/api/v2/monitor/system/sensor-info` | `GET` | `sysgrp.cfg` | - |
| `STATUS` | `/api/v2/monitor/system/status` | `GET` | `any` | - |
| `STORAGE` | `/api/v2/monitor/system/storage` | `GET` | `sysgrp.cfg` | - |
| `THEME_PERMISSIONS` | `/api/v2/monitor/system/theme/permissions` | `GET` | `sysgrp.cfg` | - |
| `TIME` | `/api/v2/monitor/system/time` | `GET` | `sysgrp.cfg` | `file_download` |
| `TIMEZONE` | `/api/v2/monitor/system/timezone` | `GET` | `any` | - |
| `TIME_SET` | `/api/v2/monitor/system/time/set` | `POST` | `sysgrp.cfg` | `file_download` |
| `TRAFFIC_HISTORY_ENABLE_APP_BANDWIDTH_TRACKING` | `/api/v2/monitor/system/traffic-history/enable-app-bandwidth-tracking` | `POST` | `ftviewgrp` | - |
| `TRAFFIC_HISTORY_INTERFACE` | `/api/v2/monitor/system/traffic-history/interface` | `GET` | `sysgrp.cfg` | - |
| `TRAFFIC_HISTORY_TOP_APPLICATIONS` | `/api/v2/monitor/system/traffic-history/top-applications` | `GET` | `ftviewgrp` | - |
| `TRIGGER_HA_FORCE_RESYNC` | `/api/v2/monitor/system/trigger-ha-force-resync` | `GET` | `sysgrp.cfg` | - |
| `TRUSTED_CERT_AUTHORITIES` | `/api/v2/monitor/system/trusted-cert-authorities` | `GET` | `any` | - |
| `UPGRADE_REPORT_CURRENT` | `/api/v2/monitor/system/upgrade-report/current` | `GET` | `sysgrp.mnt` | - |
| `UPGRADE_REPORT_EXISTS` | `/api/v2/monitor/system/upgrade-report/exists` | `GET` | `sysgrp.mnt` | - |
| `UPGRADE_REPORT_SAVED` | `/api/v2/monitor/system/upgrade-report/saved` | `GET` | `sysgrp.mnt` | - |
| `USB_DEVICE_EJECT` | `/api/v2/monitor/system/usb-device/eject` | `POST` | `sysgrp.cfg` | - |
| `USB_LOG` | `/api/v2/monitor/system/usb-log` | `GET` | `sysgrp.cfg` | - |
| `USB_LOG_START` | `/api/v2/monitor/system/usb-log/start` | `POST` | `sysgrp.cfg` | - |
| `USB_LOG_STOP` | `/api/v2/monitor/system/usb-log/stop` | `POST` | `sysgrp.cfg` | - |
| `VDOM_LINK` | `/api/v2/monitor/system/vdom-link` | `GET` | `netgrp.cfg` | - |
| `VDOM_RESOURCE` | `/api/v2/monitor/system/vdom-resource` | `GET` | `sysgrp.cfg` | - |
| `VMLICENSE_DOWNLOAD` | `/api/v2/monitor/system/vmlicense/download` | `POST` | `sysgrp.cfg` | - |
| `VMLICENSE_DOWNLOAD_EVAL` | `/api/v2/monitor/system/vmlicense/download-eval` | `POST` | `sysgrp.cfg` | - |
| `VMLICENSE_UPLOAD` | `/api/v2/monitor/system/vmlicense/upload` | `POST` | `sysgrp.cfg` | `file_upload` |
| `VM_INFORMATION` | `/api/v2/monitor/system/vm-information` | `GET` | `sysgrp.cfg` | - |

### <a id="monitoruser"></a>`MonitorUser`

Monitor API endpoints for user (/api/v2/monitor/user/*) — live state and actions.

Import: `from fortios_api import MonitorUser`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `BANNED` | `/api/v2/monitor/user/banned` | `GET` | `authgrp` | - |
| `BANNED_ADD_USERS` | `/api/v2/monitor/user/banned/add_users` | `POST` | `authgrp` | - |
| `BANNED_CHECK` | `/api/v2/monitor/user/banned/check` | `GET` | `authgrp` | - |
| `BANNED_CLEAR_ALL` | `/api/v2/monitor/user/banned/clear_all` | `POST` | `authgrp` | - |
| `BANNED_CLEAR_USERS` | `/api/v2/monitor/user/banned/clear_users` | `POST` | `authgrp` | - |
| `COLLECTED_EMAIL` | `/api/v2/monitor/user/collected-email` | `GET` | `authgrp` | - |
| `DEVICE_FORTICLIENT_VULNERABILITIES` | `/api/v2/monitor/user/device/forticlient-vulnerabilities` | `GET` | `authgrp` | - |
| `DEVICE_IOT_QUERY` | `/api/v2/monitor/user/device/iot-query` | `GET` | `authgrp` | - |
| `DEVICE_PURDUE_LEVEL` | `/api/v2/monitor/user/device/purdue-level` | `POST` | `authgrp` | - |
| `DEVICE_QUERY` | `/api/v2/monitor/user/device/query` | `GET` | `authgrp` | - |
| `DEVICE_STATS` | `/api/v2/monitor/user/device/stats` | `GET` | `authgrp` | - |
| `FIREWALL` | `/api/v2/monitor/user/firewall` | `GET` | `authgrp` | - |
| `FIREWALL_AUTH` | `/api/v2/monitor/user/firewall/auth` | `POST` | `authgrp` | - |
| `FIREWALL_CHARTS` | `/api/v2/monitor/user/firewall/charts` | `GET` | `authgrp` | - |
| `FIREWALL_COUNT` | `/api/v2/monitor/user/firewall/count` | `GET` | `authgrp` | - |
| `FIREWALL_DEAUTH` | `/api/v2/monitor/user/firewall/deauth` | `POST` | `authgrp` | - |
| `FORTITOKEN` | `/api/v2/monitor/user/fortitoken` | `GET` | `authgrp` | - |
| `FORTITOKEN_ACTIVATE` | `/api/v2/monitor/user/fortitoken/activate` | `POST` | `authgrp` | - |
| `FORTITOKEN_CLOUD_GROUPS` | `/api/v2/monitor/user/fortitoken-cloud/groups` | `GET` | `authgrp` | - |
| `FORTITOKEN_CLOUD_IDP_CERTS` | `/api/v2/monitor/user/fortitoken-cloud/idp-certs` | `GET` | `authgrp` | - |
| `FORTITOKEN_CLOUD_REALMS` | `/api/v2/monitor/user/fortitoken-cloud/realms` | `GET` | `authgrp` | - |
| `FORTITOKEN_CLOUD_STATUS` | `/api/v2/monitor/user/fortitoken-cloud/status` | `GET` | `authgrp` | - |
| `FORTITOKEN_CLOUD_TRIAL` | `/api/v2/monitor/user/fortitoken-cloud/trial` | `POST` | `authgrp` | - |
| `FORTITOKEN_CLOUD_USERS` | `/api/v2/monitor/user/fortitoken-cloud/users` | `GET` | `authgrp` | - |
| `FORTITOKEN_CLOUD_USER_SOURCES` | `/api/v2/monitor/user/fortitoken-cloud/user-sources` | `GET` | `authgrp` | - |
| `FORTITOKEN_IMPORT_MOBILE` | `/api/v2/monitor/user/fortitoken/import-mobile` | `POST` | `authgrp` | - |
| `FORTITOKEN_IMPORT_SEED` | `/api/v2/monitor/user/fortitoken/import-seed` | `POST` | `authgrp` | `file_upload` |
| `FORTITOKEN_IMPORT_TRIAL` | `/api/v2/monitor/user/fortitoken/import-trial` | `POST` | `authgrp` | - |
| `FORTITOKEN_PROVISION` | `/api/v2/monitor/user/fortitoken/provision` | `POST` | `authgrp` | - |
| `FORTITOKEN_REFRESH` | `/api/v2/monitor/user/fortitoken/refresh` | `POST` | `authgrp` | - |
| `FORTITOKEN_SEND_ACTIVATION` | `/api/v2/monitor/user/fortitoken/send-activation` | `POST` | `authgrp` | - |
| `FSSO` | `/api/v2/monitor/user/fsso` | `GET` | `authgrp` | - |
| `FSSO_REFRESH_SERVER` | `/api/v2/monitor/user/fsso/refresh-server` | `POST` | `authgrp` | - |
| `GUEST_EMAIL` | `/api/v2/monitor/user/guest/email` | `POST` | `authgrp` | - |
| `GUEST_SMS` | `/api/v2/monitor/user/guest/sms` | `POST` | `authgrp` | - |
| `INFO_QUERY` | `/api/v2/monitor/user/info/query` | `GET` | `authgrp` | - |
| `INFO_THUMBNAIL` | `/api/v2/monitor/user/info/thumbnail` | `GET` | `authgrp` | `file_download` |
| `INFO_THUMBNAIL_FILE` | `/api/v2/monitor/user/info/thumbnail-file` | `GET` | `authgrp` | `file_download` |
| `LOCAL_CHANGE_PASSWORD` | `/api/v2/monitor/user/local/change-password` | `POST` | `authgrp` | - |
| `PASSWORD_POLICY_CONFORM` | `/api/v2/monitor/user/password-policy-conform` | `POST` | `authgrp` | - |
| `PROXY` | `/api/v2/monitor/user/proxy` | `GET` | `authgrp` | - |
| `PROXY_COUNT` | `/api/v2/monitor/user/proxy/count` | `GET` | `authgrp` | - |
| `QUERY_ABORT` | `/api/v2/monitor/user/query/abort` | `POST` | `authgrp` | - |
| `RADIUS_GET_TEST_CONNECT` | `/api/v2/monitor/user/radius/get-test-connect` | `GET` | `authgrp` | - |
| `RADIUS_TEST_CONNECT` | `/api/v2/monitor/user/radius/test-connect` | `POST` | `authgrp` | - |
| `SCIM_GROUPS` | `/api/v2/monitor/user/scim/groups` | `GET` | `authgrp` | - |
| `SCIM_USERS` | `/api/v2/monitor/user/scim/users` | `GET` | `authgrp` | - |
| `TACACS_PLUS_TEST` | `/api/v2/monitor/user/tacacs-plus/test` | `POST` | `authgrp` | - |

### <a id="monitorutm"></a>`MonitorUtm`

Monitor API endpoints for utm (/api/v2/monitor/utm/*) — live state and actions.

Import: `from fortios_api import MonitorUtm`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ANTIVIRUS_STATS` | `/api/v2/monitor/utm/antivirus/stats` | `GET` | `utmgrp.antivirus` | - |
| `APPLICATIONS` | `/api/v2/monitor/utm/applications` | `GET` | `any` | - |
| `APPLICATION_CATEGORIES` | `/api/v2/monitor/utm/application-categories` | `GET` | `any` | - |
| `APP_LOOKUP` | `/api/v2/monitor/utm/app-lookup` | `GET` | `any` | - |
| `BLACKLISTED_CERTIFICATES` | `/api/v2/monitor/utm/blacklisted-certificates` | `GET` | `fwgrp.others` | - |
| `BLACKLISTED_CERTIFICATES_STATISTICS` | `/api/v2/monitor/utm/blacklisted-certificates/statistics` | `GET` | `fwgrp.others` | - |
| `RATING_LOOKUP` | `/api/v2/monitor/utm/rating-lookup` | `POST` | `utmgrp.webfilter` | - |

### <a id="monitorvideofilter"></a>`MonitorVideofilter`

Monitor API endpoints for videofilter (/api/v2/monitor/videofilter/*) — live state and actions.

Import: `from fortios_api import MonitorVideofilter`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `FORTIGUARD_CATEGORIES` | `/api/v2/monitor/videofilter/fortiguard-categories` | `GET` | `any` | - |

### <a id="monitorvirtualwan"></a>`MonitorVirtualWan`

Monitor API endpoints for virtual-wan (/api/v2/monitor/virtual-wan/*) — live state and actions.

Import: `from fortios_api import MonitorVirtualWan`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `HEALTH_CHECK` | `/api/v2/monitor/virtual-wan/health-check` | `GET` | `netgrp.cfg` | `deprecated` |
| `INTERFACE_LOG` | `/api/v2/monitor/virtual-wan/interface-log` | `GET` | `netgrp.cfg` | - |
| `MEMBERS` | `/api/v2/monitor/virtual-wan/members` | `GET` | `netgrp.cfg` | - |
| `SLADB` | `/api/v2/monitor/virtual-wan/sladb` | `GET` | `netgrp.cfg` | - |
| `SLA_LOG` | `/api/v2/monitor/virtual-wan/sla-log` | `GET` | `netgrp.cfg` | - |

### <a id="monitorvpn"></a>`MonitorVpn`

Monitor API endpoints for vpn (/api/v2/monitor/vpn/*) — live state and actions.

Import: `from fortios_api import MonitorVpn`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `IKE_CLEAR` | `/api/v2/monitor/vpn/ike/clear` | `POST` | `vpngrp` | - |
| `IPSEC` | `/api/v2/monitor/vpn/ipsec` | `GET` | `vpngrp` | - |
| `IPSEC_CONNECTION_COUNT` | `/api/v2/monitor/vpn/ipsec/connection-count` | `GET` | `vpngrp` | - |
| `IPSEC_SPEED_TEST_RESULT` | `/api/v2/monitor/vpn/ipsec/speed-test-result` | `GET` | `vpngrp` | - |
| `IPSEC_SPEED_TEST_RUN` | `/api/v2/monitor/vpn/ipsec/speed-test-run` | `POST` | `vpngrp` | - |
| `IPSEC_TUNNEL_DOWN` | `/api/v2/monitor/vpn/ipsec/tunnel_down` | `POST` | `vpngrp` | - |
| `IPSEC_TUNNEL_RESET_STATS` | `/api/v2/monitor/vpn/ipsec/tunnel_reset_stats` | `POST` | `vpngrp` | - |
| `IPSEC_TUNNEL_UP` | `/api/v2/monitor/vpn/ipsec/tunnel_up` | `POST` | `vpngrp` | - |
| `SDN_GATEWAY` | `/api/v2/monitor/vpn/sdn/gateway` | `GET` | `any` | - |
| `SDN_VALIDATE_AWS_PERMISSIONS` | `/api/v2/monitor/vpn/sdn/validate-aws-permissions` | `GET` | `any` | - |
| `SSL` | `/api/v2/monitor/vpn/ssl` | `GET` | `vpngrp` | - |
| `SSL_CLEAR_TUNNEL` | `/api/v2/monitor/vpn/ssl/clear_tunnel` | `POST` | `vpngrp` | - |
| `SSL_DELETE` | `/api/v2/monitor/vpn/ssl/delete` | `POST` | `vpngrp` | - |
| `SSL_STATS` | `/api/v2/monitor/vpn/ssl/stats` | `GET` | `vpngrp` | - |

### <a id="monitorvpncertificate"></a>`MonitorVpnCertificate`

Monitor API endpoints for vpn-certificate (/api/v2/monitor/vpn-certificate/*) — live state and actions.

Import: `from fortios_api import MonitorVpnCertificate`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `CA_IMPORT` | `/api/v2/monitor/vpn-certificate/ca/import` | `POST` | `vpngrp` | `file_upload` |
| `CERT_NAME_AVAILABLE` | `/api/v2/monitor/vpn-certificate/cert-name-available` | `GET` | `vpngrp` | - |
| `CRL_IMPORT` | `/api/v2/monitor/vpn-certificate/crl/import` | `POST` | `vpngrp` | `file_upload` |
| `CSR_GENERATE` | `/api/v2/monitor/vpn-certificate/csr/generate` | `POST` | `vpngrp` | - |
| `LOCAL_CREATE` | `/api/v2/monitor/vpn-certificate/local/create` | `POST` | `vpngrp` | - |
| `LOCAL_IMPORT` | `/api/v2/monitor/vpn-certificate/local/import` | `POST` | `vpngrp` | `file_upload` |
| `REMOTE_IMPORT` | `/api/v2/monitor/vpn-certificate/remote/import` | `POST` | `vpngrp` | `file_upload` |

### <a id="monitorwanopt"></a>`MonitorWanopt`

Monitor API endpoints for wanopt (/api/v2/monitor/wanopt/*) — live state and actions.

Import: `from fortios_api import MonitorWanopt`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `HISTORY` | `/api/v2/monitor/wanopt/history` | `GET` | `wanoptgrp` | - |
| `HISTORY_RESET` | `/api/v2/monitor/wanopt/history/reset` | `POST` | `wanoptgrp` | - |
| `PEER_STATS` | `/api/v2/monitor/wanopt/peer_stats` | `GET` | `wanoptgrp` | - |
| `PEER_STATS_RESET` | `/api/v2/monitor/wanopt/peer_stats/reset` | `POST` | `wanoptgrp` | - |
| `WEBCACHE` | `/api/v2/monitor/wanopt/webcache` | `GET` | `wanoptgrp` | - |
| `WEBCACHE_RESET` | `/api/v2/monitor/wanopt/webcache/reset` | `POST` | `wanoptgrp` | - |

### <a id="monitorwebui"></a>`MonitorWebUi`

Monitor API endpoints for web-ui (/api/v2/monitor/web-ui/*) — live state and actions.

Import: `from fortios_api import MonitorWebUi`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `CUSTOM_LANGUAGE_CREATE` | `/api/v2/monitor/web-ui/custom-language/create` | `POST` | `sysgrp.mnt` | `file_upload` |
| `CUSTOM_LANGUAGE_DOWNLOAD` | `/api/v2/monitor/web-ui/custom-language/download` | `GET` | `sysgrp.mnt` | `file_download` |
| `CUSTOM_LANGUAGE_UPDATE` | `/api/v2/monitor/web-ui/custom-language/update` | `POST` | `sysgrp.mnt` | `file_upload` |

### <a id="monitorwebcache"></a>`MonitorWebcache`

Monitor API endpoints for webcache (/api/v2/monitor/webcache/*) — live state and actions.

Import: `from fortios_api import MonitorWebcache`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `STATS` | `/api/v2/monitor/webcache/stats` | `GET` | `wanoptgrp` | - |
| `STATS_RESET` | `/api/v2/monitor/webcache/stats/reset` | `POST` | `wanoptgrp` | - |

### <a id="monitorwebfilter"></a>`MonitorWebfilter`

Monitor API endpoints for webfilter (/api/v2/monitor/webfilter/*) — live state and actions.

Import: `from fortios_api import MonitorWebfilter`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `CATEGORY_QUOTA` | `/api/v2/monitor/webfilter/category-quota` | `GET` | `utmgrp.webfilter` | - |
| `CATEGORY_QUOTA_RESET` | `/api/v2/monitor/webfilter/category-quota/reset` | `POST` | `utmgrp.webfilter` | - |
| `FORTIGUARD_CATEGORIES` | `/api/v2/monitor/webfilter/fortiguard-categories` | `GET` | `any` | - |
| `MALICIOUS_URLS` | `/api/v2/monitor/webfilter/malicious-urls` | `GET` | `utmgrp.webfilter` | - |
| `MALICIOUS_URLS_STAT` | `/api/v2/monitor/webfilter/malicious-urls/stat` | `GET` | `utmgrp.webfilter` | - |
| `OVERRIDE` | `/api/v2/monitor/webfilter/override` | `GET` | `utmgrp.webfilter` | - |
| `OVERRIDE_DELETE` | `/api/v2/monitor/webfilter/override/delete` | `POST` | `utmgrp.webfilter` | - |
| `TRUSTED_URLS` | `/api/v2/monitor/webfilter/trusted-urls` | `GET` | `utmgrp.webfilter` | - |

### <a id="monitorwebproxy"></a>`MonitorWebproxy`

Monitor API endpoints for webproxy (/api/v2/monitor/webproxy/*) — live state and actions.

Import: `from fortios_api import MonitorWebproxy`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `PACFILE_DOWNLOAD` | `/api/v2/monitor/webproxy/pacfile/download` | `GET` | `netgrp.cfg` | `file_download` |
| `PACFILE_UPLOAD` | `/api/v2/monitor/webproxy/pacfile/upload` | `POST` | `netgrp.cfg` | `file_upload` |

### <a id="monitorwifi"></a>`MonitorWifi`

Monitor API endpoints for wifi (/api/v2/monitor/wifi/*) — live state and actions.

Import: `from fortios_api import MonitorWifi`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `AP_CHANNELS` | `/api/v2/monitor/wifi/ap_channels` | `GET` | `wifi` | - |
| `AP_NAMES` | `/api/v2/monitor/wifi/ap-names` | `GET` | `wifi` | - |
| `AP_PROFILE_CREATE_DEFAULT` | `/api/v2/monitor/wifi/ap-profile/create-default` | `POST` | `wifi` | - |
| `AP_STATUS` | `/api/v2/monitor/wifi/ap_status` | `GET` | `wifi` | - |
| `CLIENT` | `/api/v2/monitor/wifi/client` | `GET` | `wifi` | - |
| `CLIENT_DISASSOCIATE` | `/api/v2/monitor/wifi/client/disassociate` | `POST` | `wifi` | - |
| `EUCLID` | `/api/v2/monitor/wifi/euclid` | `GET` | `wifi` | - |
| `EUCLID_RESET` | `/api/v2/monitor/wifi/euclid/reset` | `POST` | `wifi` | - |
| `FIRMWARE` | `/api/v2/monitor/wifi/firmware` | `GET` | `wifi` | - |
| `FIRMWARE_DOWNLOAD` | `/api/v2/monitor/wifi/firmware/download` | `POST` | `wifi` | - |
| `FIRMWARE_PUSH` | `/api/v2/monitor/wifi/firmware/push` | `POST` | `wifi` | - |
| `FIRMWARE_UPLOAD` | `/api/v2/monitor/wifi/firmware/upload` | `POST` | `wifi` | `file_upload` |
| `INTERFERING_AP` | `/api/v2/monitor/wifi/interfering_ap` | `GET` | `wifi` | - |
| `MANAGED_AP` | `/api/v2/monitor/wifi/managed_ap` | `GET` | `wifi` | - |
| `MANAGED_AP_LED_BLINK` | `/api/v2/monitor/wifi/managed_ap/led-blink` | `POST` | `wifi` | - |
| `MANAGED_AP_RESTART` | `/api/v2/monitor/wifi/managed_ap/restart` | `POST` | `wifi` | - |
| `MANAGED_AP_SET_STATUS` | `/api/v2/monitor/wifi/managed_ap/set_status` | `POST` | `wifi` | - |
| `MATCHED_DEVICES` | `/api/v2/monitor/wifi/matched-devices` | `GET` | `wifi` | - |
| `META` | `/api/v2/monitor/wifi/meta` | `GET` | `wifi` | - |
| `NAC_DEVICE_STATS` | `/api/v2/monitor/wifi/nac-device/stats` | `GET` | `wifi` | - |
| `NETWORK_CONNECT` | `/api/v2/monitor/wifi/network/connect` | `POST` | `wifi` | - |
| `NETWORK_LIST` | `/api/v2/monitor/wifi/network/list` | `GET` | `wifi` | - |
| `NETWORK_SCAN` | `/api/v2/monitor/wifi/network/scan` | `POST` | `wifi` | - |
| `NETWORK_STATUS` | `/api/v2/monitor/wifi/network/status` | `GET` | `wifi` | - |
| `REGION_IMAGE` | `/api/v2/monitor/wifi/region-image` | `GET` | `wifi` | `file_download` |
| `REGION_IMAGE_UPLOAD` | `/api/v2/monitor/wifi/region-image/upload` | `POST` | `wifi` | `file_upload` |
| `ROGUE_AP` | `/api/v2/monitor/wifi/rogue_ap` | `GET` | `wifi` | - |
| `ROGUE_AP_CLEAR_ALL` | `/api/v2/monitor/wifi/rogue_ap/clear_all` | `POST` | `wifi` | - |
| `ROGUE_AP_SET_STATUS` | `/api/v2/monitor/wifi/rogue_ap/set_status` | `POST` | `wifi` | - |
| `SPECTRUM` | `/api/v2/monitor/wifi/spectrum` | `GET` | `wifi` | - |
| `SPECTRUM_KEEP_ALIVE` | `/api/v2/monitor/wifi/spectrum/keep-alive` | `POST` | `wifi` | - |
| `SPECTRUM_START` | `/api/v2/monitor/wifi/spectrum/start` | `POST` | `wifi` | - |
| `SPECTRUM_STOP` | `/api/v2/monitor/wifi/spectrum/stop` | `POST` | `wifi` | - |
| `SSID_GENERATE_KEYS` | `/api/v2/monitor/wifi/ssid/generate-keys` | `POST` | `wifi` | - |
| `STATION_CAPABILITY` | `/api/v2/monitor/wifi/station-capability` | `GET` | `wifi` | - |
| `STATISTICS` | `/api/v2/monitor/wifi/statistics` | `GET` | `wifi` | - |
| `UNASSOCIATED_DEVICES` | `/api/v2/monitor/wifi/unassociated-devices` | `GET` | `wifi` | - |
| `VLAN_PROBE` | `/api/v2/monitor/wifi/vlan-probe` | `GET` | `wifi` | - |
| `VLAN_PROBE_START` | `/api/v2/monitor/wifi/vlan-probe/start` | `POST` | `wifi` | - |
| `VLAN_PROBE_STOP` | `/api/v2/monitor/wifi/vlan-probe/stop` | `POST` | `wifi` | - |

[↑ Back to Top](#top)

<a id="service-endpoints"></a>
## Service Endpoints

| Class | Endpoints | Quick Import |
| --- | :---: | --- |
| [`ServiceLdap`](#serviceldap) | 1 | `from fortios_api import ServiceLdap` |
| [`ServiceSecurityRating`](#servicesecurityrating) | 3 | `from fortios_api import ServiceSecurityRating` |
| [`ServiceSniffer`](#servicesniffer) | 6 | `from fortios_api import ServiceSniffer` |
| [`ServiceSystem`](#servicesystem) | 3 | `from fortios_api import ServiceSystem` |
| [`ServiceTopology`](#servicetopology) | 1 | `from fortios_api import ServiceTopology` |

### <a id="serviceldap"></a>`ServiceLdap`

Service API endpoints for ldap (/api/v2/service/ldap/*).

Import: `from fortios_api import ServiceLdap`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `QUERY` | `/api/v2/service/ldap/query` | `GET` | `authgrp` | - |

### <a id="servicesecurityrating"></a>`ServiceSecurityRating`

Service API endpoints for security-rating (/api/v2/service/security-rating/*).

Import: `from fortios_api import ServiceSecurityRating`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `INSIGHT_DETAILS` | `/api/v2/service/security-rating/insight-details` | `GET` | `secfabgrp.csfsys` | - |
| `RECOMMENDATIONS` | `/api/v2/service/security-rating/recommendations` | `GET` | `secfabgrp.csfsys` | - |
| `REPORT` | `/api/v2/service/security-rating/report` | `GET` | `secfabgrp.csfsys` | - |

### <a id="servicesniffer"></a>`ServiceSniffer`

Service API endpoints for sniffer (/api/v2/service/sniffer/*).

Import: `from fortios_api import ServiceSniffer`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `DELETE` | `/api/v2/service/sniffer/delete` | `POST` | `netgrp.packet-capture` | - |
| `DOWNLOAD` | `/api/v2/service/sniffer/download` | `POST` | `netgrp.packet-capture` | - |
| `LIST` | `/api/v2/service/sniffer/list` | `GET` | `netgrp.packet-capture` | - |
| `META` | `/api/v2/service/sniffer/meta` | `GET` | `netgrp.packet-capture` | - |
| `START` | `/api/v2/service/sniffer/start` | `POST` | `netgrp.packet-capture` | - |
| `STOP` | `/api/v2/service/sniffer/stop` | `POST` | `netgrp.packet-capture` | - |

### <a id="servicesystem"></a>`ServiceSystem`

Service API endpoints for system (/api/v2/service/system/*).

Import: `from fortios_api import ServiceSystem`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `FABRIC_ADMIN_LOCKOUT_EXISTS_ON_FIRMWARE_UPDATE` | `/api/v2/service/system/fabric-admin-lockout-exists-on-firmware-update` | `GET` | `any` | - |
| `FABRIC_TIME_IN_SYNC` | `/api/v2/service/system/fabric-time-in-sync` | `GET` | `any` | - |
| `PSIRT_VULNERABILITIES` | `/api/v2/service/system/psirt-vulnerabilities` | `GET` | `sysgrp.mnt` | - |

### <a id="servicetopology"></a>`ServiceTopology`

Service API endpoints for topology (/api/v2/service/topology/*).

Import: `from fortios_api import ServiceTopology`

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `REPORT` | `/api/v2/service/topology/report` | `GET` | `secfabgrp.csfsys` | - |

[↑ Back to Top](#top)

<a id="log-endpoints"></a>
## Log Endpoints

| Class | Endpoints | Quick Import |
| --- | :---: | --- |
| [`LogSearch`](#logsearch) | 2 | `from fortios_api import LogSearch` |
| [`LogSource`](#logsource) | 5 | `from fortios_api import LogSource` |

### <a id="logsearch"></a>`LogSearch`

Log API endpoints (/api/v2/log/search/*) for asynchronous log search status and abort.

Import: `from fortios_api import LogSearch`

Path parameter `{session_id}` identifies an asynchronous FortiOS log search session.

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ABORT` | `/api/v2/log/search/abort/{session_id}` | `POST` | `loggrp.data-access` | - |
| `STATUS` | `/api/v2/log/search/status/{session_id}` | `GET` | `loggrp.data-access` | - |

### <a id="logsource"></a>`LogSource`

Log API endpoints (/api/v2/log/{source}/*) for traffic, event, and UTM log retrieval and archives.

Import: `from fortios_api import LogSource`

Typical path parameter values: `{source}` is usually `memory`, `disk`, `fortianalyzer`, or `forticloud`; `{type}` is usually `traffic`, `event`, or `utm`.

| Member | Path | Method | Access Group | Notes |
| --- | --- | :---: | --- | --- |
| `ARCHIVE` | `/api/v2/log/{source}/{type}/archive` | `GET` | `loggrp.data-access` | - |
| `ARCHIVE_DOWNLOAD` | `/api/v2/log/{source}/{type}/archive-download` | `GET` | `loggrp.data-access` | `file_download` |
| `ENTRIES` | `/api/v2/log/{source}/{type}` | `GET` | `loggrp.data-access` | - |
| `RAW` | `/api/v2/log/{source}/{type}/raw` | `GET` | `loggrp.data-access` | - |
| `VIRUS_ARCHIVE` | `/api/v2/log/{source}/virus/archive` | `GET` | `loggrp.data-access` | - |

[↑ Back to Top](#top)
