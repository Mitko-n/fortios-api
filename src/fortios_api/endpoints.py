"""Declarative FortiOS REST API v2 endpoint definitions using StrEnum.

Auto-generated from docs/.fortios_api_docs/fortios_schemas/*.json by scripts/generate_endpoints.py.
"""

from __future__ import annotations

from enum import StrEnum


class CmdbAlertemail(StrEnum):
    """Configuration API (CMDB) endpoints for alertemail (/api/v2/cmdb/alertemail/*)."""

    SETTING = "/api/v2/cmdb/alertemail/setting"


class CmdbAntivirus(StrEnum):
    """Configuration API (CMDB) endpoints for antivirus (/api/v2/cmdb/antivirus/*)."""

    EXEMPT_LIST = "/api/v2/cmdb/antivirus/exempt-list"
    PROFILE = "/api/v2/cmdb/antivirus/profile"
    QUARANTINE = "/api/v2/cmdb/antivirus/quarantine"
    SETTINGS = "/api/v2/cmdb/antivirus/settings"


class CmdbApplication(StrEnum):
    """Configuration API (CMDB) endpoints for application (/api/v2/cmdb/application/*)."""

    CLASSIFICATION = "/api/v2/cmdb/application/classification"
    CLASSIFICATION_RULE = "/api/v2/cmdb/application/classification-rule"
    CLASSIFICATION_SCOPE = "/api/v2/cmdb/application/classification-scope"
    CLASSIFICATION_SETTINGS = "/api/v2/cmdb/application/classification-settings"
    CUSTOM = "/api/v2/cmdb/application/custom"
    GROUP = "/api/v2/cmdb/application/group"
    LIST = "/api/v2/cmdb/application/list"
    NAME = "/api/v2/cmdb/application/name"
    RULE_SETTINGS = "/api/v2/cmdb/application/rule-settings"


class CmdbAuthentication(StrEnum):
    """Configuration API (CMDB) endpoints for authentication (/api/v2/cmdb/authentication/*)."""

    RULE = "/api/v2/cmdb/authentication/rule"
    SCHEME = "/api/v2/cmdb/authentication/scheme"
    SETTING = "/api/v2/cmdb/authentication/setting"


class CmdbAutomation(StrEnum):
    """Configuration API (CMDB) endpoints for automation (/api/v2/cmdb/automation/*)."""

    SETTING = "/api/v2/cmdb/automation/setting"


class CmdbCasb(StrEnum):
    """Configuration API (CMDB) endpoints for casb (/api/v2/cmdb/casb/*)."""

    ATTRIBUTE_MATCH = "/api/v2/cmdb/casb/attribute-match"
    PROFILE = "/api/v2/cmdb/casb/profile"
    SAAS_APPLICATION = "/api/v2/cmdb/casb/saas-application"
    USER_ACTIVITY = "/api/v2/cmdb/casb/user-activity"


class CmdbCertificate(StrEnum):
    """Configuration API (CMDB) endpoints for certificate (/api/v2/cmdb/certificate/*)."""

    CA = "/api/v2/cmdb/certificate/ca"
    CRL = "/api/v2/cmdb/certificate/crl"
    HSM_LOCAL = "/api/v2/cmdb/certificate/hsm-local"
    LOCAL = "/api/v2/cmdb/certificate/local"
    REMOTE = "/api/v2/cmdb/certificate/remote"


class CmdbDiameterFilter(StrEnum):
    """Configuration API (CMDB) endpoints for diameter-filter (/api/v2/cmdb/diameter-filter/*)."""

    PROFILE = "/api/v2/cmdb/diameter-filter/profile"


class CmdbDlp(StrEnum):
    """Configuration API (CMDB) endpoints for dlp (/api/v2/cmdb/dlp/*)."""

    DATA_TYPE = "/api/v2/cmdb/dlp/data-type"
    DICTIONARY = "/api/v2/cmdb/dlp/dictionary"
    EXACT_DATA_MATCH = "/api/v2/cmdb/dlp/exact-data-match"
    FILEPATTERN = "/api/v2/cmdb/dlp/filepattern"
    FP_DOC_SOURCE = "/api/v2/cmdb/dlp/fp-doc-source"
    LABEL = "/api/v2/cmdb/dlp/label"
    PROFILE = "/api/v2/cmdb/dlp/profile"
    SENSITIVITY = "/api/v2/cmdb/dlp/sensitivity"
    SENSOR = "/api/v2/cmdb/dlp/sensor"
    SETTINGS = "/api/v2/cmdb/dlp/settings"


class CmdbDnsfilter(StrEnum):
    """Configuration API (CMDB) endpoints for dnsfilter (/api/v2/cmdb/dnsfilter/*)."""

    DOMAIN_FILTER = "/api/v2/cmdb/dnsfilter/domain-filter"
    PROFILE = "/api/v2/cmdb/dnsfilter/profile"


class CmdbDpdk(StrEnum):
    """Configuration API (CMDB) endpoints for dpdk (/api/v2/cmdb/dpdk/*)."""

    CPUS = "/api/v2/cmdb/dpdk/cpus"
    GLOBAL = "/api/v2/cmdb/dpdk/global"


class CmdbEmailfilter(StrEnum):
    """Configuration API (CMDB) endpoints for emailfilter (/api/v2/cmdb/emailfilter/*)."""

    BLOCK_ALLOW_LIST = "/api/v2/cmdb/emailfilter/block-allow-list"
    BWORD = "/api/v2/cmdb/emailfilter/bword"
    DNSBL = "/api/v2/cmdb/emailfilter/dnsbl"
    FORTISHIELD = "/api/v2/cmdb/emailfilter/fortishield"
    IPTRUST = "/api/v2/cmdb/emailfilter/iptrust"
    MHEADER = "/api/v2/cmdb/emailfilter/mheader"
    OPTIONS = "/api/v2/cmdb/emailfilter/options"
    PROFILE = "/api/v2/cmdb/emailfilter/profile"


class CmdbEndpointControl(StrEnum):
    """Configuration API (CMDB) endpoints for endpoint-control (/api/v2/cmdb/endpoint-control/*)."""

    FCTEMS = "/api/v2/cmdb/endpoint-control/fctems"
    FCTEMS_OVERRIDE = "/api/v2/cmdb/endpoint-control/fctems-override"
    SETTINGS = "/api/v2/cmdb/endpoint-control/settings"


class CmdbExtender(StrEnum):
    """Configuration API (CMDB) endpoints for extender (/api/v2/cmdb/extender/*)."""

    AUTHORIED_NO_RUNNING = "/api/v2/cmdb/extender/authoried-no-running"
    DATACHANNEL_INFO = "/api/v2/cmdb/extender/datachannel-info"
    EXTENDER_INFO = "/api/v2/cmdb/extender/extender-info"
    FEXWAN = "/api/v2/cmdb/extender/fexwan"
    LANEXTENSION_VDOM_STATUS = "/api/v2/cmdb/extender/lanextension-vdom-status"
    LTE_CARRIER_BY_MCC_MNC = "/api/v2/cmdb/extender/lte-carrier-by-mcc-mnc"
    LTE_CARRIER_LIST = "/api/v2/cmdb/extender/lte-carrier-list"
    MODEM_STATUS = "/api/v2/cmdb/extender/modem-status"
    SESSION_DETAIL = "/api/v2/cmdb/extender/session-detail"
    SESSION_LIST_ALL = "/api/v2/cmdb/extender/session-list-all"
    SESSION_LIST_UNHEALTHY = "/api/v2/cmdb/extender/session-list-unhealthy"
    SESSION_SUMMARY = "/api/v2/cmdb/extender/session-summary"
    STAGING_STATUS = "/api/v2/cmdb/extender/staging-status"
    SYS_INFO = "/api/v2/cmdb/extender/sys-info"


class CmdbExtensionController(StrEnum):
    """Configuration API (CMDB) endpoints for extension-controller (/api/v2/cmdb/extension-controller/*)."""

    DATAPLAN = "/api/v2/cmdb/extension-controller/dataplan"
    EXTENDER = "/api/v2/cmdb/extension-controller/extender"
    EXTENDER_PROFILE = "/api/v2/cmdb/extension-controller/extender-profile"
    EXTENDER_VAP = "/api/v2/cmdb/extension-controller/extender-vap"
    FORTIGATE = "/api/v2/cmdb/extension-controller/fortigate"
    FORTIGATE_PROFILE = "/api/v2/cmdb/extension-controller/fortigate-profile"


class CmdbFileFilter(StrEnum):
    """Configuration API (CMDB) endpoints for file-filter (/api/v2/cmdb/file-filter/*)."""

    PROFILE = "/api/v2/cmdb/file-filter/profile"


class CmdbFirewall(StrEnum):
    """Configuration API (CMDB) endpoints for firewall (/api/v2/cmdb/firewall/*)."""

    ACCESS_PROXY_SSH_CLIENT_CERT = "/api/v2/cmdb/firewall/access-proxy-ssh-client-cert"
    ACCESS_PROXY_VIRTUAL_HOST = "/api/v2/cmdb/firewall/access-proxy-virtual-host"
    ADDRESS = "/api/v2/cmdb/firewall/address"
    ADDRESS6 = "/api/v2/cmdb/firewall/address6"
    ADDRESS6_TEMPLATE = "/api/v2/cmdb/firewall/address6-template"
    ADDRGRP = "/api/v2/cmdb/firewall/addrgrp"
    ADDRGRP6 = "/api/v2/cmdb/firewall/addrgrp6"
    AUTH_PORTAL = "/api/v2/cmdb/firewall/auth-portal"
    CENTRAL_SNAT_MAP = "/api/v2/cmdb/firewall/central-snat-map"
    CITY = "/api/v2/cmdb/firewall/city"
    COUNTRY = "/api/v2/cmdb/firewall/country"
    CUSTOM_TAG = "/api/v2/cmdb/firewall/custom-tag"
    DECRYPTED_TRAFFIC_MIRROR = "/api/v2/cmdb/firewall/decrypted-traffic-mirror"
    DNSTRANSLATION = "/api/v2/cmdb/firewall/dnstranslation"
    DO_S_POLICY = "/api/v2/cmdb/firewall/DoS-policy"
    DO_S_POLICY6 = "/api/v2/cmdb/firewall/DoS-policy6"
    GLOBAL = "/api/v2/cmdb/firewall/global"
    IDENTITY_BASED_ROUTE = "/api/v2/cmdb/firewall/identity-based-route"
    INTERFACE_POLICY = "/api/v2/cmdb/firewall/interface-policy"
    INTERFACE_POLICY6 = "/api/v2/cmdb/firewall/interface-policy6"
    INTERNET_SERVICE = "/api/v2/cmdb/firewall/internet-service"
    INTERNET_SERVICE_ADDITION = "/api/v2/cmdb/firewall/internet-service-addition"
    INTERNET_SERVICE_APPEND = "/api/v2/cmdb/firewall/internet-service-append"
    INTERNET_SERVICE_BOTNET = "/api/v2/cmdb/firewall/internet-service-botnet"
    INTERNET_SERVICE_CUSTOM = "/api/v2/cmdb/firewall/internet-service-custom"
    INTERNET_SERVICE_CUSTOM_GROUP = "/api/v2/cmdb/firewall/internet-service-custom-group"
    INTERNET_SERVICE_DEFINITION = "/api/v2/cmdb/firewall/internet-service-definition"
    INTERNET_SERVICE_EXTENSION = "/api/v2/cmdb/firewall/internet-service-extension"
    INTERNET_SERVICE_FORTIGUARD = "/api/v2/cmdb/firewall/internet-service-fortiguard"
    INTERNET_SERVICE_GROUP = "/api/v2/cmdb/firewall/internet-service-group"
    INTERNET_SERVICE_IPBL_REASON = "/api/v2/cmdb/firewall/internet-service-ipbl-reason"
    INTERNET_SERVICE_IPBL_VENDOR = "/api/v2/cmdb/firewall/internet-service-ipbl-vendor"
    INTERNET_SERVICE_LIST = "/api/v2/cmdb/firewall/internet-service-list"
    INTERNET_SERVICE_NAME = "/api/v2/cmdb/firewall/internet-service-name"
    INTERNET_SERVICE_OWNER = "/api/v2/cmdb/firewall/internet-service-owner"
    INTERNET_SERVICE_REPUTATION = "/api/v2/cmdb/firewall/internet-service-reputation"
    INTERNET_SERVICE_SLD = "/api/v2/cmdb/firewall/internet-service-sld"
    INTERNET_SERVICE_SUBAPP = "/api/v2/cmdb/firewall/internet-service-subapp"
    IPPOOL = "/api/v2/cmdb/firewall/ippool"
    IPPOOL6 = "/api/v2/cmdb/firewall/ippool6"
    IPV6_EH_FILTER = "/api/v2/cmdb/firewall/ipv6-eh-filter"
    IP_TRANSLATION = "/api/v2/cmdb/firewall/ip-translation"
    LDB_MONITOR = "/api/v2/cmdb/firewall/ldb-monitor"
    LOCAL_IN_POLICY = "/api/v2/cmdb/firewall/local-in-policy"
    LOCAL_IN_POLICY6 = "/api/v2/cmdb/firewall/local-in-policy6"
    MULTICAST_ADDRESS = "/api/v2/cmdb/firewall/multicast-address"
    MULTICAST_ADDRESS6 = "/api/v2/cmdb/firewall/multicast-address6"
    MULTICAST_POLICY = "/api/v2/cmdb/firewall/multicast-policy"
    MULTICAST_POLICY6 = "/api/v2/cmdb/firewall/multicast-policy6"
    NETWORK_SERVICE_DYNAMIC = "/api/v2/cmdb/firewall/network-service-dynamic"
    ON_DEMAND_SNIFFER = "/api/v2/cmdb/firewall/on-demand-sniffer"
    POLICY = "/api/v2/cmdb/firewall/policy"
    PROFILE_GROUP = "/api/v2/cmdb/firewall/profile-group"
    PROFILE_PROTOCOL_OPTIONS = "/api/v2/cmdb/firewall/profile-protocol-options"
    PROUTE = "/api/v2/cmdb/firewall/proute"
    PROUTE6 = "/api/v2/cmdb/firewall/proute6"
    PROXY_ADDRESS = "/api/v2/cmdb/firewall/proxy-address"
    PROXY_ADDRESS6 = "/api/v2/cmdb/firewall/proxy-address6"
    PROXY_ADDRGRP = "/api/v2/cmdb/firewall/proxy-addrgrp"
    PROXY_ADDRGRP6 = "/api/v2/cmdb/firewall/proxy-addrgrp6"
    PROXY_POLICY = "/api/v2/cmdb/firewall/proxy-policy"
    REGION = "/api/v2/cmdb/firewall/region"
    SECURITY_POLICY = "/api/v2/cmdb/firewall/security-policy"
    SHAPING_POLICY = "/api/v2/cmdb/firewall/shaping-policy"
    SHAPING_PROFILE = "/api/v2/cmdb/firewall/shaping-profile"
    SNIFFER = "/api/v2/cmdb/firewall/sniffer"
    SSL_SERVER = "/api/v2/cmdb/firewall/ssl-server"
    SSL_SSH_PROFILE = "/api/v2/cmdb/firewall/ssl-ssh-profile"
    TRAFFIC_CLASS = "/api/v2/cmdb/firewall/traffic-class"
    TTL_POLICY = "/api/v2/cmdb/firewall/ttl-policy"
    VENDOR_MAC = "/api/v2/cmdb/firewall/vendor-mac"
    VENDOR_MAC_SUMMARY = "/api/v2/cmdb/firewall/vendor-mac-summary"
    VIP = "/api/v2/cmdb/firewall/vip"
    VIP6 = "/api/v2/cmdb/firewall/vip6"
    VIPGRP = "/api/v2/cmdb/firewall/vipgrp"
    VIPGRP6 = "/api/v2/cmdb/firewall/vipgrp6"


class CmdbFirewallIpmacbinding(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.ipmacbinding (/api/v2/cmdb/firewall.ipmacbinding/*)."""

    SETTING = "/api/v2/cmdb/firewall.ipmacbinding/setting"
    TABLE = "/api/v2/cmdb/firewall.ipmacbinding/table"


class CmdbFirewallIprope(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.iprope (/api/v2/cmdb/firewall.iprope/*)."""

    LIST = "/api/v2/cmdb/firewall.iprope/list"


class CmdbFirewallIpropeAppctrl(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.iprope.appctrl (/api/v2/cmdb/firewall.iprope.appctrl/*)."""

    LIST = "/api/v2/cmdb/firewall.iprope.appctrl/list"
    STATUS = "/api/v2/cmdb/firewall.iprope.appctrl/status"


class CmdbFirewallSchedule(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.schedule (/api/v2/cmdb/firewall.schedule/*)."""

    GROUP = "/api/v2/cmdb/firewall.schedule/group"
    ONETIME = "/api/v2/cmdb/firewall.schedule/onetime"
    RECURRING = "/api/v2/cmdb/firewall.schedule/recurring"


class CmdbFirewallService(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.service (/api/v2/cmdb/firewall.service/*)."""

    CATEGORY = "/api/v2/cmdb/firewall.service/category"
    CUSTOM = "/api/v2/cmdb/firewall.service/custom"
    GROUP = "/api/v2/cmdb/firewall.service/group"


class CmdbFirewallShaper(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.shaper (/api/v2/cmdb/firewall.shaper/*)."""

    PER_IP = "/api/v2/cmdb/firewall.shaper/per-ip"
    PER_IP_SHAPER = "/api/v2/cmdb/firewall.shaper/per-ip-shaper"
    TRAFFIC = "/api/v2/cmdb/firewall.shaper/traffic"
    TRAFFIC_SHAPER = "/api/v2/cmdb/firewall.shaper/traffic-shaper"


class CmdbFirewallSsh(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.ssh (/api/v2/cmdb/firewall.ssh/*)."""

    HOST_KEY = "/api/v2/cmdb/firewall.ssh/host-key"
    LOCAL_CA = "/api/v2/cmdb/firewall.ssh/local-ca"
    LOCAL_KEY = "/api/v2/cmdb/firewall.ssh/local-key"
    SETTING = "/api/v2/cmdb/firewall.ssh/setting"


class CmdbFirewallSsl(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.ssl (/api/v2/cmdb/firewall.ssl/*)."""

    SETTING = "/api/v2/cmdb/firewall.ssl/setting"


class CmdbFirewallWildcardFqdn(StrEnum):
    """Configuration API (CMDB) endpoints for firewall.wildcard-fqdn (/api/v2/cmdb/firewall.wildcard-fqdn/*)."""

    CUSTOM = "/api/v2/cmdb/firewall.wildcard-fqdn/custom"
    GROUP = "/api/v2/cmdb/firewall.wildcard-fqdn/group"


class CmdbFtpProxy(StrEnum):
    """Configuration API (CMDB) endpoints for ftp-proxy (/api/v2/cmdb/ftp-proxy/*)."""

    EXPLICIT = "/api/v2/cmdb/ftp-proxy/explicit"


class CmdbGuiNotifications(StrEnum):
    """Configuration API (CMDB) endpoints for gui-notifications (/api/v2/cmdb/gui-notifications/*)."""

    EVENT_ALERTS = "/api/v2/cmdb/gui-notifications/event-alerts"
    SETTINGS = "/api/v2/cmdb/gui-notifications/settings"


class CmdbHardware(StrEnum):
    """Configuration API (CMDB) endpoints for hardware (/api/v2/cmdb/hardware/*)."""

    CPU = "/api/v2/cmdb/hardware/cpu"
    MEMORY = "/api/v2/cmdb/hardware/memory"
    NIC = "/api/v2/cmdb/hardware/nic"
    STATUS = "/api/v2/cmdb/hardware/status"


class CmdbIcap(StrEnum):
    """Configuration API (CMDB) endpoints for icap (/api/v2/cmdb/icap/*)."""

    LOCAL_SERVER = "/api/v2/cmdb/icap/local-server"
    PROFILE = "/api/v2/cmdb/icap/profile"
    SERVER = "/api/v2/cmdb/icap/server"
    SERVER_GROUP = "/api/v2/cmdb/icap/server-group"


class CmdbIps(StrEnum):
    """Configuration API (CMDB) endpoints for ips (/api/v2/cmdb/ips/*)."""

    CUSTOM = "/api/v2/cmdb/ips/custom"
    DECODER = "/api/v2/cmdb/ips/decoder"
    GLOBAL = "/api/v2/cmdb/ips/global"
    RULE = "/api/v2/cmdb/ips/rule"
    RULE_SETTINGS = "/api/v2/cmdb/ips/rule-settings"
    SENSOR = "/api/v2/cmdb/ips/sensor"
    SESSION = "/api/v2/cmdb/ips/session"
    SETTINGS = "/api/v2/cmdb/ips/settings"
    VIEW_MAP = "/api/v2/cmdb/ips/view-map"


class CmdbIpsec(StrEnum):
    """Configuration API (CMDB) endpoints for ipsec (/api/v2/cmdb/ipsec/*)."""

    TUNNEL = "/api/v2/cmdb/ipsec/tunnel"


class CmdbL2vpnEvpn(StrEnum):
    """Configuration API (CMDB) endpoints for l2vpn.evpn (/api/v2/cmdb/l2vpn.evpn/*)."""

    DEFAULT_GATEWAY = "/api/v2/cmdb/l2vpn.evpn/default-gateway"
    INSTANCE = "/api/v2/cmdb/l2vpn.evpn/instance"
    TABLE = "/api/v2/cmdb/l2vpn.evpn/table"


class CmdbLog(StrEnum):
    """Configuration API (CMDB) endpoints for log (/api/v2/cmdb/log/*)."""

    CUSTOM_FIELD = "/api/v2/cmdb/log/custom-field"
    CUSTOM_FORMAT = "/api/v2/cmdb/log/custom-format"
    EVENTFILTER = "/api/v2/cmdb/log/eventfilter"
    GUI_DISPLAY = "/api/v2/cmdb/log/gui-display"
    SETTING = "/api/v2/cmdb/log/setting"
    THREAT_WEIGHT = "/api/v2/cmdb/log/threat-weight"


class CmdbLogDisk(StrEnum):
    """Configuration API (CMDB) endpoints for log.disk (/api/v2/cmdb/log.disk/*)."""

    FILTER = "/api/v2/cmdb/log.disk/filter"
    SETTING = "/api/v2/cmdb/log.disk/setting"


class CmdbLogFortianalyzer(StrEnum):
    """Configuration API (CMDB) endpoints for log.fortianalyzer (/api/v2/cmdb/log.fortianalyzer/*)."""

    FILTER = "/api/v2/cmdb/log.fortianalyzer/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.fortianalyzer/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.fortianalyzer/override-setting"
    SETTING = "/api/v2/cmdb/log.fortianalyzer/setting"


class CmdbLogFortianalyzer2(StrEnum):
    """Configuration API (CMDB) endpoints for log.fortianalyzer2 (/api/v2/cmdb/log.fortianalyzer2/*)."""

    FILTER = "/api/v2/cmdb/log.fortianalyzer2/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.fortianalyzer2/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.fortianalyzer2/override-setting"
    SETTING = "/api/v2/cmdb/log.fortianalyzer2/setting"


class CmdbLogFortianalyzer3(StrEnum):
    """Configuration API (CMDB) endpoints for log.fortianalyzer3 (/api/v2/cmdb/log.fortianalyzer3/*)."""

    FILTER = "/api/v2/cmdb/log.fortianalyzer3/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.fortianalyzer3/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.fortianalyzer3/override-setting"
    SETTING = "/api/v2/cmdb/log.fortianalyzer3/setting"


class CmdbLogFortianalyzerCloud(StrEnum):
    """Configuration API (CMDB) endpoints for log.fortianalyzer-cloud (/api/v2/cmdb/log.fortianalyzer-cloud/*)."""

    FILTER = "/api/v2/cmdb/log.fortianalyzer-cloud/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.fortianalyzer-cloud/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.fortianalyzer-cloud/override-setting"
    SETTING = "/api/v2/cmdb/log.fortianalyzer-cloud/setting"


class CmdbLogFortiguard(StrEnum):
    """Configuration API (CMDB) endpoints for log.fortiguard (/api/v2/cmdb/log.fortiguard/*)."""

    FILTER = "/api/v2/cmdb/log.fortiguard/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.fortiguard/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.fortiguard/override-setting"
    SETTING = "/api/v2/cmdb/log.fortiguard/setting"


class CmdbLogMemory(StrEnum):
    """Configuration API (CMDB) endpoints for log.memory (/api/v2/cmdb/log.memory/*)."""

    FILTER = "/api/v2/cmdb/log.memory/filter"
    GLOBAL_SETTING = "/api/v2/cmdb/log.memory/global-setting"
    SETTING = "/api/v2/cmdb/log.memory/setting"


class CmdbLogNullDevice(StrEnum):
    """Configuration API (CMDB) endpoints for log.null-device (/api/v2/cmdb/log.null-device/*)."""

    FILTER = "/api/v2/cmdb/log.null-device/filter"
    SETTING = "/api/v2/cmdb/log.null-device/setting"


class CmdbLogSyslogd(StrEnum):
    """Configuration API (CMDB) endpoints for log.syslogd (/api/v2/cmdb/log.syslogd/*)."""

    FILTER = "/api/v2/cmdb/log.syslogd/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.syslogd/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.syslogd/override-setting"
    SETTING = "/api/v2/cmdb/log.syslogd/setting"


class CmdbLogSyslogd2(StrEnum):
    """Configuration API (CMDB) endpoints for log.syslogd2 (/api/v2/cmdb/log.syslogd2/*)."""

    FILTER = "/api/v2/cmdb/log.syslogd2/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.syslogd2/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.syslogd2/override-setting"
    SETTING = "/api/v2/cmdb/log.syslogd2/setting"


class CmdbLogSyslogd3(StrEnum):
    """Configuration API (CMDB) endpoints for log.syslogd3 (/api/v2/cmdb/log.syslogd3/*)."""

    FILTER = "/api/v2/cmdb/log.syslogd3/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.syslogd3/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.syslogd3/override-setting"
    SETTING = "/api/v2/cmdb/log.syslogd3/setting"


class CmdbLogSyslogd4(StrEnum):
    """Configuration API (CMDB) endpoints for log.syslogd4 (/api/v2/cmdb/log.syslogd4/*)."""

    FILTER = "/api/v2/cmdb/log.syslogd4/filter"
    OVERRIDE_FILTER = "/api/v2/cmdb/log.syslogd4/override-filter"
    OVERRIDE_SETTING = "/api/v2/cmdb/log.syslogd4/override-setting"
    SETTING = "/api/v2/cmdb/log.syslogd4/setting"


class CmdbLogTacacsAccounting(StrEnum):
    """Configuration API (CMDB) endpoints for log.tacacs+accounting (/api/v2/cmdb/log.tacacs+accounting/*)."""

    FILTER = "/api/v2/cmdb/log.tacacs+accounting/filter"
    SETTING = "/api/v2/cmdb/log.tacacs+accounting/setting"


class CmdbLogTacacsAccounting2(StrEnum):
    """Configuration API (CMDB) endpoints for log.tacacs+accounting2 (/api/v2/cmdb/log.tacacs+accounting2/*)."""

    FILTER = "/api/v2/cmdb/log.tacacs+accounting2/filter"
    SETTING = "/api/v2/cmdb/log.tacacs+accounting2/setting"


class CmdbLogTacacsAccounting3(StrEnum):
    """Configuration API (CMDB) endpoints for log.tacacs+accounting3 (/api/v2/cmdb/log.tacacs+accounting3/*)."""

    FILTER = "/api/v2/cmdb/log.tacacs+accounting3/filter"
    SETTING = "/api/v2/cmdb/log.tacacs+accounting3/setting"


class CmdbLogWebtrends(StrEnum):
    """Configuration API (CMDB) endpoints for log.webtrends (/api/v2/cmdb/log.webtrends/*)."""

    FILTER = "/api/v2/cmdb/log.webtrends/filter"
    SETTING = "/api/v2/cmdb/log.webtrends/setting"


class CmdbMgmtData(StrEnum):
    """Configuration API (CMDB) endpoints for mgmt-data (/api/v2/cmdb/mgmt-data/*)."""

    STATUS = "/api/v2/cmdb/mgmt-data/status"


class CmdbNsxt(StrEnum):
    """Configuration API (CMDB) endpoints for nsxt (/api/v2/cmdb/nsxt/*)."""

    SERVICE_CHAIN = "/api/v2/cmdb/nsxt/service-chain"
    SETTING = "/api/v2/cmdb/nsxt/setting"


class CmdbOaas(StrEnum):
    """Configuration API (CMDB) endpoints for oaas (/api/v2/cmdb/oaas/*)."""

    STATUS = "/api/v2/cmdb/oaas/status"


class CmdbReport(StrEnum):
    """Configuration API (CMDB) endpoints for report (/api/v2/cmdb/report/*)."""

    LAYOUT = "/api/v2/cmdb/report/layout"
    SETTING = "/api/v2/cmdb/report/setting"


class CmdbReportSql(StrEnum):
    """Configuration API (CMDB) endpoints for report.sql (/api/v2/cmdb/report.sql/*)."""

    STATUS = "/api/v2/cmdb/report.sql/status"


class CmdbRouter(StrEnum):
    """Configuration API (CMDB) endpoints for router (/api/v2/cmdb/router/*)."""

    ACCESS_LIST = "/api/v2/cmdb/router/access-list"
    ACCESS_LIST6 = "/api/v2/cmdb/router/access-list6"
    ASPATH_LIST = "/api/v2/cmdb/router/aspath-list"
    AUTH_PATH = "/api/v2/cmdb/router/auth-path"
    BFD = "/api/v2/cmdb/router/bfd"
    BFD6 = "/api/v2/cmdb/router/bfd6"
    BGP = "/api/v2/cmdb/router/bgp"
    COMMUNITY_LIST = "/api/v2/cmdb/router/community-list"
    EXTCOMMUNITY_LIST = "/api/v2/cmdb/router/extcommunity-list"
    INFO6 = "/api/v2/cmdb/router/info6"
    ISIS = "/api/v2/cmdb/router/isis"
    KEY_CHAIN = "/api/v2/cmdb/router/key-chain"
    LARGECOMMUNITY_LIST = "/api/v2/cmdb/router/largecommunity-list"
    MULTICAST = "/api/v2/cmdb/router/multicast"
    MULTICAST6 = "/api/v2/cmdb/router/multicast6"
    MULTICAST6_FLOW = "/api/v2/cmdb/router/multicast6-flow"
    MULTICAST_FLOW = "/api/v2/cmdb/router/multicast-flow"
    OSPF = "/api/v2/cmdb/router/ospf"
    OSPF6 = "/api/v2/cmdb/router/ospf6"
    POLICY = "/api/v2/cmdb/router/policy"
    POLICY6 = "/api/v2/cmdb/router/policy6"
    PREFIX_LIST = "/api/v2/cmdb/router/prefix-list"
    PREFIX_LIST6 = "/api/v2/cmdb/router/prefix-list6"
    RIP = "/api/v2/cmdb/router/rip"
    RIPNG = "/api/v2/cmdb/router/ripng"
    ROUTE_MAP = "/api/v2/cmdb/router/route-map"
    SETTING = "/api/v2/cmdb/router/setting"
    STATIC = "/api/v2/cmdb/router/static"
    STATIC6 = "/api/v2/cmdb/router/static6"
    VRF = "/api/v2/cmdb/router/vrf"


class CmdbRouterInfo(StrEnum):
    """Configuration API (CMDB) endpoints for router.info (/api/v2/cmdb/router.info/*)."""

    BFD = "/api/v2/cmdb/router.info/bfd"
    BGP = "/api/v2/cmdb/router.info/bgp"
    FILTER = "/api/v2/cmdb/router.info/filter"
    ISIS = "/api/v2/cmdb/router.info/isis"
    KERNEL = "/api/v2/cmdb/router.info/kernel"
    MULTICAST = "/api/v2/cmdb/router.info/multicast"
    OSPF = "/api/v2/cmdb/router.info/ospf"
    PROTOCOLS = "/api/v2/cmdb/router.info/protocols"
    RIP = "/api/v2/cmdb/router.info/rip"
    ROUTING_TABLE = "/api/v2/cmdb/router.info/routing-table"
    VRRP = "/api/v2/cmdb/router.info/vrrp"


class CmdbRule(StrEnum):
    """Configuration API (CMDB) endpoints for rule (/api/v2/cmdb/rule/*)."""

    FMWP = "/api/v2/cmdb/rule/fmwp"
    IOTD = "/api/v2/cmdb/rule/iotd"
    OTDT = "/api/v2/cmdb/rule/otdt"
    OTVP = "/api/v2/cmdb/rule/otvp"


class CmdbSctpFilter(StrEnum):
    """Configuration API (CMDB) endpoints for sctp-filter (/api/v2/cmdb/sctp-filter/*)."""

    PROFILE = "/api/v2/cmdb/sctp-filter/profile"


class CmdbSshFilter(StrEnum):
    """Configuration API (CMDB) endpoints for ssh-filter (/api/v2/cmdb/ssh-filter/*)."""

    PROFILE = "/api/v2/cmdb/ssh-filter/profile"


class CmdbSwitchController(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller (/api/v2/cmdb/switch-controller/*)."""

    CUSTOM_COMMAND = "/api/v2/cmdb/switch-controller/custom-command"
    DYNAMIC_PORT_POLICY = "/api/v2/cmdb/switch-controller/dynamic-port-policy"
    EP_802_1_X_SETTINGS = "/api/v2/cmdb/switch-controller/802-1X-settings"
    FLOW_TRACKING = "/api/v2/cmdb/switch-controller/flow-tracking"
    FORTILINK_SETTINGS = "/api/v2/cmdb/switch-controller/fortilink-settings"
    GLOBAL = "/api/v2/cmdb/switch-controller/global"
    IGMP_SNOOPING = "/api/v2/cmdb/switch-controller/igmp-snooping"
    IGMP_SNOOPING_STATIC_GROUP = "/api/v2/cmdb/switch-controller/igmp-snooping-static-group"
    IP_SOURCE_GUARD_LOG = "/api/v2/cmdb/switch-controller/ip-source-guard-log"
    LLDP_PROFILE = "/api/v2/cmdb/switch-controller/lldp-profile"
    LLDP_SETTINGS = "/api/v2/cmdb/switch-controller/lldp-settings"
    LOCATION = "/api/v2/cmdb/switch-controller/location"
    MAC_POLICY = "/api/v2/cmdb/switch-controller/mac-policy"
    MANAGED_SWITCH = "/api/v2/cmdb/switch-controller/managed-switch"
    NETWORK_MONITOR_SETTINGS = "/api/v2/cmdb/switch-controller/network-monitor-settings"
    QUARANTINE = "/api/v2/cmdb/switch-controller/quarantine"
    REMOTE_LOG = "/api/v2/cmdb/switch-controller/remote-log"
    SFLOW = "/api/v2/cmdb/switch-controller/sflow"
    SNMP_COMMUNITY = "/api/v2/cmdb/switch-controller/snmp-community"
    SNMP_SYSINFO = "/api/v2/cmdb/switch-controller/snmp-sysinfo"
    SNMP_TRAP_THRESHOLD = "/api/v2/cmdb/switch-controller/snmp-trap-threshold"
    SNMP_USER = "/api/v2/cmdb/switch-controller/snmp-user"
    STORM_CONTROL = "/api/v2/cmdb/switch-controller/storm-control"
    STORM_CONTROL_POLICY = "/api/v2/cmdb/switch-controller/storm-control-policy"
    STP_INSTANCE = "/api/v2/cmdb/switch-controller/stp-instance"
    STP_SETTINGS = "/api/v2/cmdb/switch-controller/stp-settings"
    SWITCH_GROUP = "/api/v2/cmdb/switch-controller/switch-group"
    SWITCH_INTERFACE_TAG = "/api/v2/cmdb/switch-controller/switch-interface-tag"
    SWITCH_LOG = "/api/v2/cmdb/switch-controller/switch-log"
    SWITCH_PROFILE = "/api/v2/cmdb/switch-controller/switch-profile"
    SYSTEM = "/api/v2/cmdb/switch-controller/system"
    TRAFFIC_POLICY = "/api/v2/cmdb/switch-controller/traffic-policy"
    TRAFFIC_SNIFFER = "/api/v2/cmdb/switch-controller/traffic-sniffer"
    VIRTUAL_PORT_POOL = "/api/v2/cmdb/switch-controller/virtual-port-pool"
    VLAN_POLICY = "/api/v2/cmdb/switch-controller/vlan-policy"


class CmdbSwitchControllerAcl(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller.acl (/api/v2/cmdb/switch-controller.acl/*)."""

    GROUP = "/api/v2/cmdb/switch-controller.acl/group"
    INGRESS = "/api/v2/cmdb/switch-controller.acl/ingress"


class CmdbSwitchControllerAutoConfig(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller.auto-config (/api/v2/cmdb/switch-controller.auto-config/*)."""

    CUSTOM = "/api/v2/cmdb/switch-controller.auto-config/custom"
    DEFAULT = "/api/v2/cmdb/switch-controller.auto-config/default"
    POLICY = "/api/v2/cmdb/switch-controller.auto-config/policy"


class CmdbSwitchControllerInitialConfig(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller.initial-config (/api/v2/cmdb/switch-controller.initial-config/*)."""

    TEMPLATE = "/api/v2/cmdb/switch-controller.initial-config/template"
    VLANS = "/api/v2/cmdb/switch-controller.initial-config/vlans"


class CmdbSwitchControllerPtp(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller.ptp (/api/v2/cmdb/switch-controller.ptp/*)."""

    INTERFACE_POLICY = "/api/v2/cmdb/switch-controller.ptp/interface-policy"
    PROFILE = "/api/v2/cmdb/switch-controller.ptp/profile"


class CmdbSwitchControllerQos(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller.qos (/api/v2/cmdb/switch-controller.qos/*)."""

    DOT1P_MAP = "/api/v2/cmdb/switch-controller.qos/dot1p-map"
    IP_DSCP_MAP = "/api/v2/cmdb/switch-controller.qos/ip-dscp-map"
    QOS_POLICY = "/api/v2/cmdb/switch-controller.qos/qos-policy"
    QUEUE_POLICY = "/api/v2/cmdb/switch-controller.qos/queue-policy"


class CmdbSwitchControllerSecurityPolicy(StrEnum):
    """Configuration API (CMDB) endpoints for switch-controller.security-policy (/api/v2/cmdb/switch-controller.security-policy/*)."""

    ADMIN = "/api/v2/cmdb/switch-controller.security-policy/admin"
    EP_802_1_X = "/api/v2/cmdb/switch-controller.security-policy/802-1X"
    LOCAL_ACCESS = "/api/v2/cmdb/switch-controller.security-policy/local-access"


class CmdbSystem(StrEnum):
    """Configuration API (CMDB) endpoints for system (/api/v2/cmdb/system/*)."""

    ACCPROFILE = "/api/v2/cmdb/system/accprofile"
    ACME = "/api/v2/cmdb/system/acme"
    ADMIN = "/api/v2/cmdb/system/admin"
    AFFINITY_INTERRUPT = "/api/v2/cmdb/system/affinity-interrupt"
    AFFINITY_PACKET_REDISTRIBUTION = "/api/v2/cmdb/system/affinity-packet-redistribution"
    ALARM = "/api/v2/cmdb/system/alarm"
    ALIAS = "/api/v2/cmdb/system/alias"
    API_USER = "/api/v2/cmdb/system/api-user"
    APP = "/api/v2/cmdb/system/app"
    ARP = "/api/v2/cmdb/system/arp"
    ARP_TABLE = "/api/v2/cmdb/system/arp-table"
    AUTOMATION_ACTION = "/api/v2/cmdb/system/automation-action"
    AUTOMATION_CONDITION = "/api/v2/cmdb/system/automation-condition"
    AUTOMATION_DESTINATION = "/api/v2/cmdb/system/automation-destination"
    AUTOMATION_STITCH = "/api/v2/cmdb/system/automation-stitch"
    AUTOMATION_TRIGGER = "/api/v2/cmdb/system/automation-trigger"
    AUTO_INSTALL = "/api/v2/cmdb/system/auto-install"
    AUTO_SCRIPT = "/api/v2/cmdb/system/auto-script"
    CENTRAL_MANAGEMENT = "/api/v2/cmdb/system/central-management"
    CENTRAL_MGMT = "/api/v2/cmdb/system/central-mgmt"
    CLOUD_SERVICE = "/api/v2/cmdb/system/cloud-service"
    CMDB = "/api/v2/cmdb/system/cmdb"
    CONSOLE = "/api/v2/cmdb/system/console"
    CSF = "/api/v2/cmdb/system/csf"
    CUSTOM_LANGUAGE = "/api/v2/cmdb/system/custom-language"
    DDNS = "/api/v2/cmdb/system/ddns"
    DEDICATED_MGMT = "/api/v2/cmdb/system/dedicated-mgmt"
    DEVICE_MONITOR_MACLIST = "/api/v2/cmdb/system/device-monitor-maclist"
    DEVICE_STATUS_MONITOR = "/api/v2/cmdb/system/device-status-monitor"
    DEVICE_UPGRADE = "/api/v2/cmdb/system/device-upgrade"
    DEVICE_UPGRADE_EXEMPTIONS = "/api/v2/cmdb/system/device-upgrade-exemptions"
    DNS = "/api/v2/cmdb/system/dns"
    DNS64 = "/api/v2/cmdb/system/dns64"
    DNS_DATABASE = "/api/v2/cmdb/system/dns-database"
    DNS_SERVER = "/api/v2/cmdb/system/dns-server"
    DSCP_BASED_PRIORITY = "/api/v2/cmdb/system/dscp-based-priority"
    EMAIL_SERVER = "/api/v2/cmdb/system/email-server"
    EVPN = "/api/v2/cmdb/system/evpn"
    EXTERNAL_RESOURCE = "/api/v2/cmdb/system/external-resource"
    FABRIC_VPN = "/api/v2/cmdb/system/fabric-vpn"
    FEDERATED_UPGRADE = "/api/v2/cmdb/system/federated-upgrade"
    FIPS_CC = "/api/v2/cmdb/system/fips-cc"
    FORTIANALYZER_CONNECTIVITY = "/api/v2/cmdb/system/fortianalyzer-connectivity"
    FORTIDATA = "/api/v2/cmdb/system/fortidata"
    FORTIGUARD = "/api/v2/cmdb/system/fortiguard"
    FORTIGUARD_LOG_SERVICE = "/api/v2/cmdb/system/fortiguard-log-service"
    FORTIGUARD_SERVICE = "/api/v2/cmdb/system/fortiguard-service"
    FORTIMQ = "/api/v2/cmdb/system/fortimq"
    FORTINDR = "/api/v2/cmdb/system/fortindr"
    FORTISANDBOX = "/api/v2/cmdb/system/fortisandbox"
    FSSO_POLLING = "/api/v2/cmdb/system/fsso-polling"
    FTM_PUSH = "/api/v2/cmdb/system/ftm-push"
    GENEVE = "/api/v2/cmdb/system/geneve"
    GEOIP_COUNTRY = "/api/v2/cmdb/system/geoip-country"
    GEOIP_OVERRIDE = "/api/v2/cmdb/system/geoip-override"
    GLOBAL = "/api/v2/cmdb/system/global"
    GRE_TUNNEL = "/api/v2/cmdb/system/gre-tunnel"
    HA = "/api/v2/cmdb/system/ha"
    HA_MONITOR = "/api/v2/cmdb/system/ha-monitor"
    HA_NONSYNC_CSUM = "/api/v2/cmdb/system/ha-nonsync-csum"
    HEALTH_CHECK_FORTIGUARD = "/api/v2/cmdb/system/health-check-fortiguard"
    IKE = "/api/v2/cmdb/system/ike"
    INTERFACE = "/api/v2/cmdb/system/interface"
    IPAM = "/api/v2/cmdb/system/ipam"
    IPIP_TUNNEL = "/api/v2/cmdb/system/ipip-tunnel"
    IPS = "/api/v2/cmdb/system/ips"
    IPSEC_AGGREGATE = "/api/v2/cmdb/system/ipsec-aggregate"
    IPS_URLFILTER_DNS = "/api/v2/cmdb/system/ips-urlfilter-dns"
    IPS_URLFILTER_DNS6 = "/api/v2/cmdb/system/ips-urlfilter-dns6"
    IPV6_NEIGHBOR_CACHE = "/api/v2/cmdb/system/ipv6-neighbor-cache"
    IPV6_TUNNEL = "/api/v2/cmdb/system/ipv6-tunnel"
    LINK_MONITOR = "/api/v2/cmdb/system/link-monitor"
    LINK_SYNC_GROUP = "/api/v2/cmdb/system/link-sync-group"
    MAC_ADDRESS_TABLE = "/api/v2/cmdb/system/mac-address-table"
    MANAGEMENT_TUNNEL = "/api/v2/cmdb/system/management-tunnel"
    MGMT_CSUM = "/api/v2/cmdb/system/mgmt-csum"
    MOBILE_TUNNEL = "/api/v2/cmdb/system/mobile-tunnel"
    ND_PROXY = "/api/v2/cmdb/system/nd-proxy"
    NETFLOW = "/api/v2/cmdb/system/netflow"
    NETWORK_VISIBILITY = "/api/v2/cmdb/system/network-visibility"
    NGFW_SETTINGS = "/api/v2/cmdb/system/ngfw-settings"
    NTP = "/api/v2/cmdb/system/ntp"
    OBJECT_TAGGING = "/api/v2/cmdb/system/object-tagging"
    OPENID_CONNECT = "/api/v2/cmdb/system/openid-connect"
    PASSWORD_POLICY = "/api/v2/cmdb/system/password-policy"
    PASSWORD_POLICY_GUEST_ADMIN = "/api/v2/cmdb/system/password-policy-guest-admin"
    PCP_SERVER = "/api/v2/cmdb/system/pcp-server"
    PPPOE_INTERFACE = "/api/v2/cmdb/system/pppoe-interface"
    PROBE_RESPONSE = "/api/v2/cmdb/system/probe-response"
    PROXY_ARP = "/api/v2/cmdb/system/proxy-arp"
    PTP = "/api/v2/cmdb/system/ptp"
    REPLACEMSG_GROUP = "/api/v2/cmdb/system/replacemsg-group"
    REPLACEMSG_IMAGE = "/api/v2/cmdb/system/replacemsg-image"
    RESOURCE_LIMITS = "/api/v2/cmdb/system/resource-limits"
    SAML = "/api/v2/cmdb/system/saml"
    SDN_CONNECTOR = "/api/v2/cmdb/system/sdn-connector"
    SDN_PROXY = "/api/v2/cmdb/system/sdn-proxy"
    SDN_VPN = "/api/v2/cmdb/system/sdn-vpn"
    SDWAN = "/api/v2/cmdb/system/sdwan"
    SESSION = "/api/v2/cmdb/system/session"
    SESSION6 = "/api/v2/cmdb/system/session6"
    SESSION_HELPER = "/api/v2/cmdb/system/session-helper"
    SESSION_TTL = "/api/v2/cmdb/system/session-ttl"
    SETTINGS = "/api/v2/cmdb/system/settings"
    SFLOW = "/api/v2/cmdb/system/sflow"
    SIT_TUNNEL = "/api/v2/cmdb/system/sit-tunnel"
    SMS_SERVER = "/api/v2/cmdb/system/sms-server"
    SOV_SASE = "/api/v2/cmdb/system/sov-sase"
    SPEED_TEST_SCHEDULE = "/api/v2/cmdb/system/speed-test-schedule"
    SPEED_TEST_SERVER = "/api/v2/cmdb/system/speed-test-server"
    SPEED_TEST_SETTING = "/api/v2/cmdb/system/speed-test-setting"
    SSH_CONFIG = "/api/v2/cmdb/system/ssh-config"
    SSO_ADMIN = "/api/v2/cmdb/system/sso-admin"
    SSO_FORTICLOUD_ADMIN = "/api/v2/cmdb/system/sso-forticloud-admin"
    SSO_FORTIGATE_CLOUD_ADMIN = "/api/v2/cmdb/system/sso-fortigate-cloud-admin"
    STANDALONE_CLUSTER = "/api/v2/cmdb/system/standalone-cluster"
    STARTUP_ERROR_LOG = "/api/v2/cmdb/system/startup-error-log"
    STATUS = "/api/v2/cmdb/system/status"
    STORAGE = "/api/v2/cmdb/system/storage"
    SWITCH_INTERFACE = "/api/v2/cmdb/system/switch-interface"
    THEME = "/api/v2/cmdb/system/theme"
    TIMEZONE = "/api/v2/cmdb/system/timezone"
    TOS_BASED_PRIORITY = "/api/v2/cmdb/system/tos-based-priority"
    VDOM = "/api/v2/cmdb/system/vdom"
    VDOM_DNS = "/api/v2/cmdb/system/vdom-dns"
    VDOM_EXCEPTION = "/api/v2/cmdb/system/vdom-exception"
    VDOM_LINK = "/api/v2/cmdb/system/vdom-link"
    VDOM_NETFLOW = "/api/v2/cmdb/system/vdom-netflow"
    VDOM_PROPERTY = "/api/v2/cmdb/system/vdom-property"
    VDOM_RADIUS_SERVER = "/api/v2/cmdb/system/vdom-radius-server"
    VDOM_SFLOW = "/api/v2/cmdb/system/vdom-sflow"
    VIRTUAL_WIRE_PAIR = "/api/v2/cmdb/system/virtual-wire-pair"
    VNE_INTERFACE = "/api/v2/cmdb/system/vne-interface"
    VXLAN = "/api/v2/cmdb/system/vxlan"
    WCCP = "/api/v2/cmdb/system/wccp"
    ZONE = "/api/v2/cmdb/system/zone"


class CmdbSystemAutoUpdate(StrEnum):
    """Configuration API (CMDB) endpoints for system.auto-update (/api/v2/cmdb/system.auto-update/*)."""

    STATUS = "/api/v2/cmdb/system.auto-update/status"
    VERSIONS = "/api/v2/cmdb/system.auto-update/versions"


class CmdbSystemAutoupdate(StrEnum):
    """Configuration API (CMDB) endpoints for system.autoupdate (/api/v2/cmdb/system.autoupdate/*)."""

    SCHEDULE = "/api/v2/cmdb/system.autoupdate/schedule"


class CmdbSystemChecksum(StrEnum):
    """Configuration API (CMDB) endpoints for system.checksum (/api/v2/cmdb/system.checksum/*)."""

    STATUS = "/api/v2/cmdb/system.checksum/status"


class CmdbSystemDhcp(StrEnum):
    """Configuration API (CMDB) endpoints for system.dhcp (/api/v2/cmdb/system.dhcp/*)."""

    SERVER = "/api/v2/cmdb/system.dhcp/server"
    TEMPLATE = "/api/v2/cmdb/system.dhcp/template"


class CmdbSystemDhcp6(StrEnum):
    """Configuration API (CMDB) endpoints for system.dhcp6 (/api/v2/cmdb/system.dhcp6/*)."""

    SERVER = "/api/v2/cmdb/system.dhcp6/server"


class CmdbSystemInfoAdmin(StrEnum):
    """Configuration API (CMDB) endpoints for system.info.admin (/api/v2/cmdb/system.info.admin/*)."""

    SSH = "/api/v2/cmdb/system.info.admin/ssh"
    STATUS = "/api/v2/cmdb/system.info.admin/status"


class CmdbSystemIpConflict(StrEnum):
    """Configuration API (CMDB) endpoints for system.ip-conflict (/api/v2/cmdb/system.ip-conflict/*)."""

    STATUS = "/api/v2/cmdb/system.ip-conflict/status"


class CmdbSystemLldp(StrEnum):
    """Configuration API (CMDB) endpoints for system.lldp (/api/v2/cmdb/system.lldp/*)."""

    NETWORK_POLICY = "/api/v2/cmdb/system.lldp/network-policy"


class CmdbSystemPerformance(StrEnum):
    """Configuration API (CMDB) endpoints for system.performance (/api/v2/cmdb/system.performance/*)."""

    STATUS = "/api/v2/cmdb/system.performance/status"
    TOP = "/api/v2/cmdb/system.performance/top"


class CmdbSystemPerformanceFirewall(StrEnum):
    """Configuration API (CMDB) endpoints for system.performance.firewall (/api/v2/cmdb/system.performance.firewall/*)."""

    PACKET_DISTRIBUTION = "/api/v2/cmdb/system.performance.firewall/packet-distribution"
    STATISTICS = "/api/v2/cmdb/system.performance.firewall/statistics"


class CmdbSystemReplacemsg(StrEnum):
    """Configuration API (CMDB) endpoints for system.replacemsg (/api/v2/cmdb/system.replacemsg/*)."""

    ADMIN = "/api/v2/cmdb/system.replacemsg/admin"
    ALERTMAIL = "/api/v2/cmdb/system.replacemsg/alertmail"
    AUTH = "/api/v2/cmdb/system.replacemsg/auth"
    AUTOMATION = "/api/v2/cmdb/system.replacemsg/automation"
    CUSTOM_MESSAGE = "/api/v2/cmdb/system.replacemsg/custom-message"
    FORTIGUARD_WF = "/api/v2/cmdb/system.replacemsg/fortiguard-wf"
    FTP = "/api/v2/cmdb/system.replacemsg/ftp"
    HTTP = "/api/v2/cmdb/system.replacemsg/http"
    ICAP = "/api/v2/cmdb/system.replacemsg/icap"
    MAIL = "/api/v2/cmdb/system.replacemsg/mail"
    NAC_QUAR = "/api/v2/cmdb/system.replacemsg/nac-quar"
    SPAM = "/api/v2/cmdb/system.replacemsg/spam"
    SSLVPN = "/api/v2/cmdb/system.replacemsg/sslvpn"
    TRAFFIC_QUOTA = "/api/v2/cmdb/system.replacemsg/traffic-quota"
    UTM = "/api/v2/cmdb/system.replacemsg/utm"
    WEBPROXY = "/api/v2/cmdb/system.replacemsg/webproxy"


class CmdbSystemSecurityRating(StrEnum):
    """Configuration API (CMDB) endpoints for system.security-rating (/api/v2/cmdb/system.security-rating/*)."""

    CONTROLS = "/api/v2/cmdb/system.security-rating/controls"
    SETTINGS = "/api/v2/cmdb/system.security-rating/settings"


class CmdbSystemSessionHelperInfo(StrEnum):
    """Configuration API (CMDB) endpoints for system.session-helper-info (/api/v2/cmdb/system.session-helper-info/*)."""

    LIST = "/api/v2/cmdb/system.session-helper-info/list"


class CmdbSystemSessionInfo(StrEnum):
    """Configuration API (CMDB) endpoints for system.session-info (/api/v2/cmdb/system.session-info/*)."""

    EXPECTATION = "/api/v2/cmdb/system.session-info/expectation"
    FULL_STAT = "/api/v2/cmdb/system.session-info/full-stat"
    LIST = "/api/v2/cmdb/system.session-info/list"
    STATISTICS = "/api/v2/cmdb/system.session-info/statistics"
    TTL = "/api/v2/cmdb/system.session-info/ttl"


class CmdbSystemSnmp(StrEnum):
    """Configuration API (CMDB) endpoints for system.snmp (/api/v2/cmdb/system.snmp/*)."""

    COMMUNITY = "/api/v2/cmdb/system.snmp/community"
    MIB_VIEW = "/api/v2/cmdb/system.snmp/mib-view"
    RMON_STAT = "/api/v2/cmdb/system.snmp/rmon-stat"
    SYSINFO = "/api/v2/cmdb/system.snmp/sysinfo"
    USER = "/api/v2/cmdb/system.snmp/user"


class CmdbSystemSourceIp(StrEnum):
    """Configuration API (CMDB) endpoints for system.source-ip (/api/v2/cmdb/system.source-ip/*)."""

    STATUS = "/api/v2/cmdb/system.source-ip/status"


class CmdbUser(StrEnum):
    """Configuration API (CMDB) endpoints for user (/api/v2/cmdb/user/*)."""

    ADGRP = "/api/v2/cmdb/user/adgrp"
    CERTIFICATE = "/api/v2/cmdb/user/certificate"
    DOMAIN_CONTROLLER = "/api/v2/cmdb/user/domain-controller"
    EXCHANGE = "/api/v2/cmdb/user/exchange"
    EXTERNAL_IDENTITY_PROVIDER = "/api/v2/cmdb/user/external-identity-provider"
    FORTITOKEN = "/api/v2/cmdb/user/fortitoken"
    FSSO = "/api/v2/cmdb/user/fsso"
    FSSO_POLLING = "/api/v2/cmdb/user/fsso-polling"
    GROUP = "/api/v2/cmdb/user/group"
    KRB_KEYTAB = "/api/v2/cmdb/user/krb-keytab"
    LDAP = "/api/v2/cmdb/user/ldap"
    LOCAL = "/api/v2/cmdb/user/local"
    NAC_POLICY = "/api/v2/cmdb/user/nac-policy"
    OIDC = "/api/v2/cmdb/user/oidc"
    PASSWORD_POLICY = "/api/v2/cmdb/user/password-policy"
    PEER = "/api/v2/cmdb/user/peer"
    PEERGRP = "/api/v2/cmdb/user/peergrp"
    POP3 = "/api/v2/cmdb/user/pop3"
    QUARANTINE = "/api/v2/cmdb/user/quarantine"
    RADIUS = "/api/v2/cmdb/user/radius"
    SAML = "/api/v2/cmdb/user/saml"
    SCIM = "/api/v2/cmdb/user/scim"
    SECURITY_EXEMPT_LIST = "/api/v2/cmdb/user/security-exempt-list"
    SETTING = "/api/v2/cmdb/user/setting"
    TACACS = "/api/v2/cmdb/user/tacacs+"


class CmdbVideofilter(StrEnum):
    """Configuration API (CMDB) endpoints for videofilter (/api/v2/cmdb/videofilter/*)."""

    KEYWORD = "/api/v2/cmdb/videofilter/keyword"
    PROFILE = "/api/v2/cmdb/videofilter/profile"
    YOUTUBE_KEY = "/api/v2/cmdb/videofilter/youtube-key"


class CmdbVirtualPatch(StrEnum):
    """Configuration API (CMDB) endpoints for virtual-patch (/api/v2/cmdb/virtual-patch/*)."""

    PROFILE = "/api/v2/cmdb/virtual-patch/profile"


class CmdbVoip(StrEnum):
    """Configuration API (CMDB) endpoints for voip (/api/v2/cmdb/voip/*)."""

    PROFILE = "/api/v2/cmdb/voip/profile"


class CmdbVpn(StrEnum):
    """Configuration API (CMDB) endpoints for vpn (/api/v2/cmdb/vpn/*)."""

    KMIP_SERVER = "/api/v2/cmdb/vpn/kmip-server"
    L2TP = "/api/v2/cmdb/vpn/l2tp"
    PPTP = "/api/v2/cmdb/vpn/pptp"
    QKD = "/api/v2/cmdb/vpn/qkd"


class CmdbVpnCertificate(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.certificate (/api/v2/cmdb/vpn.certificate/*)."""

    CA = "/api/v2/cmdb/vpn.certificate/ca"
    CRL = "/api/v2/cmdb/vpn.certificate/crl"
    HSM_LOCAL = "/api/v2/cmdb/vpn.certificate/hsm-local"
    LOCAL = "/api/v2/cmdb/vpn.certificate/local"
    OCSP_SERVER = "/api/v2/cmdb/vpn.certificate/ocsp-server"
    REMOTE = "/api/v2/cmdb/vpn.certificate/remote"
    SETTING = "/api/v2/cmdb/vpn.certificate/setting"


class CmdbVpnIke(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.ike (/api/v2/cmdb/vpn.ike/*)."""

    GATEWAY = "/api/v2/cmdb/vpn.ike/gateway"
    KMS_KEYS = "/api/v2/cmdb/vpn.ike/kms-keys"


class CmdbVpnIpsec(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.ipsec (/api/v2/cmdb/vpn.ipsec/*)."""

    CONCENTRATOR = "/api/v2/cmdb/vpn.ipsec/concentrator"
    FEC = "/api/v2/cmdb/vpn.ipsec/fec"
    MANUALKEY = "/api/v2/cmdb/vpn.ipsec/manualkey"
    MANUALKEY_INTERFACE = "/api/v2/cmdb/vpn.ipsec/manualkey-interface"
    PHASE1 = "/api/v2/cmdb/vpn.ipsec/phase1"
    PHASE1_INTERFACE = "/api/v2/cmdb/vpn.ipsec/phase1-interface"
    PHASE2 = "/api/v2/cmdb/vpn.ipsec/phase2"
    PHASE2_INTERFACE = "/api/v2/cmdb/vpn.ipsec/phase2-interface"


class CmdbVpnIpsecStats(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.ipsec.stats (/api/v2/cmdb/vpn.ipsec.stats/*)."""

    CRYPTO = "/api/v2/cmdb/vpn.ipsec.stats/crypto"
    TUNNEL = "/api/v2/cmdb/vpn.ipsec.stats/tunnel"


class CmdbVpnIpsecTunnel(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.ipsec.tunnel (/api/v2/cmdb/vpn.ipsec.tunnel/*)."""

    DETAILS = "/api/v2/cmdb/vpn.ipsec.tunnel/details"
    NAME = "/api/v2/cmdb/vpn.ipsec.tunnel/name"
    SUMMARY = "/api/v2/cmdb/vpn.ipsec.tunnel/summary"


class CmdbVpnSsl(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.ssl (/api/v2/cmdb/vpn.ssl/*)."""

    MONITOR = "/api/v2/cmdb/vpn.ssl/monitor"
    SETTINGS = "/api/v2/cmdb/vpn.ssl/settings"


class CmdbVpnSslWeb(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.ssl.web (/api/v2/cmdb/vpn.ssl.web/*)."""

    PORTAL = "/api/v2/cmdb/vpn.ssl.web/portal"
    REALM = "/api/v2/cmdb/vpn.ssl.web/realm"
    USER_BOOKMARK = "/api/v2/cmdb/vpn.ssl.web/user-bookmark"
    USER_GROUP_BOOKMARK = "/api/v2/cmdb/vpn.ssl.web/user-group-bookmark"


class CmdbVpnStatus(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.status (/api/v2/cmdb/vpn.status/*)."""

    L2TP = "/api/v2/cmdb/vpn.status/l2tp"
    PPTP = "/api/v2/cmdb/vpn.status/pptp"


class CmdbVpnStatusSsl(StrEnum):
    """Configuration API (CMDB) endpoints for vpn.status.ssl (/api/v2/cmdb/vpn.status.ssl/*)."""

    LIST = "/api/v2/cmdb/vpn.status.ssl/list"


class CmdbWaf(StrEnum):
    """Configuration API (CMDB) endpoints for waf (/api/v2/cmdb/waf/*)."""

    MAIN_CLASS = "/api/v2/cmdb/waf/main-class"
    PROFILE = "/api/v2/cmdb/waf/profile"
    SIGNATURE = "/api/v2/cmdb/waf/signature"
    SUB_CLASS = "/api/v2/cmdb/waf/sub-class"


class CmdbWanopt(StrEnum):
    """Configuration API (CMDB) endpoints for wanopt (/api/v2/cmdb/wanopt/*)."""

    AUTH_GROUP = "/api/v2/cmdb/wanopt/auth-group"
    CACHE_SERVICE = "/api/v2/cmdb/wanopt/cache-service"
    CONTENT_DELIVERY_NETWORK_RULE = "/api/v2/cmdb/wanopt/content-delivery-network-rule"
    PEER = "/api/v2/cmdb/wanopt/peer"
    PROFILE = "/api/v2/cmdb/wanopt/profile"
    REMOTE_STORAGE = "/api/v2/cmdb/wanopt/remote-storage"
    SETTINGS = "/api/v2/cmdb/wanopt/settings"
    WEBCACHE = "/api/v2/cmdb/wanopt/webcache"


class CmdbWebProxy(StrEnum):
    """Configuration API (CMDB) endpoints for web-proxy (/api/v2/cmdb/web-proxy/*)."""

    DEBUG_URL = "/api/v2/cmdb/web-proxy/debug-url"
    EXPLICIT = "/api/v2/cmdb/web-proxy/explicit"
    FAST_FALLBACK = "/api/v2/cmdb/web-proxy/fast-fallback"
    FORWARD_SERVER = "/api/v2/cmdb/web-proxy/forward-server"
    FORWARD_SERVER_GROUP = "/api/v2/cmdb/web-proxy/forward-server-group"
    GLOBAL = "/api/v2/cmdb/web-proxy/global"
    ISOLATOR_SERVER = "/api/v2/cmdb/web-proxy/isolator-server"
    PROFILE = "/api/v2/cmdb/web-proxy/profile"
    URL_MATCH = "/api/v2/cmdb/web-proxy/url-match"
    WISP = "/api/v2/cmdb/web-proxy/wisp"


class CmdbWebfilter(StrEnum):
    """Configuration API (CMDB) endpoints for webfilter (/api/v2/cmdb/webfilter/*)."""

    CATEGORIES = "/api/v2/cmdb/webfilter/categories"
    CONTENT = "/api/v2/cmdb/webfilter/content"
    CONTENT_HEADER = "/api/v2/cmdb/webfilter/content-header"
    FORTIGUARD = "/api/v2/cmdb/webfilter/fortiguard"
    FORTIGUARD_IMAGE_TAGS = "/api/v2/cmdb/webfilter/fortiguard-image-tags"
    FTGD_LOCAL_CAT = "/api/v2/cmdb/webfilter/ftgd-local-cat"
    FTGD_LOCAL_RATING = "/api/v2/cmdb/webfilter/ftgd-local-rating"
    FTGD_LOCAL_RISK = "/api/v2/cmdb/webfilter/ftgd-local-risk"
    FTGD_RISK_LEVEL = "/api/v2/cmdb/webfilter/ftgd-risk-level"
    FTGD_STATISTICS = "/api/v2/cmdb/webfilter/ftgd-statistics"
    IPS_URLFILTER_CACHE_SETTING = "/api/v2/cmdb/webfilter/ips-urlfilter-cache-setting"
    IPS_URLFILTER_SETTING = "/api/v2/cmdb/webfilter/ips-urlfilter-setting"
    IPS_URLFILTER_SETTING6 = "/api/v2/cmdb/webfilter/ips-urlfilter-setting6"
    OVERRIDE = "/api/v2/cmdb/webfilter/override"
    OVERRIDE_USR = "/api/v2/cmdb/webfilter/override-usr"
    PROFILE = "/api/v2/cmdb/webfilter/profile"
    SEARCH_ENGINE = "/api/v2/cmdb/webfilter/search-engine"
    STATUS = "/api/v2/cmdb/webfilter/status"
    URLFILTER = "/api/v2/cmdb/webfilter/urlfilter"


class CmdbWirelessController(StrEnum):
    """Configuration API (CMDB) endpoints for wireless-controller (/api/v2/cmdb/wireless-controller/*)."""

    ACCESS_CONTROL_LIST = "/api/v2/cmdb/wireless-controller/access-control-list"
    APCFG_PROFILE = "/api/v2/cmdb/wireless-controller/apcfg-profile"
    AP_STATUS = "/api/v2/cmdb/wireless-controller/ap-status"
    ARRP_PROFILE = "/api/v2/cmdb/wireless-controller/arrp-profile"
    BLE_PROFILE = "/api/v2/cmdb/wireless-controller/ble-profile"
    BONJOUR_PROFILE = "/api/v2/cmdb/wireless-controller/bonjour-profile"
    CLIENT_INFO = "/api/v2/cmdb/wireless-controller/client-info"
    GLOBAL = "/api/v2/cmdb/wireless-controller/global"
    INTER_CONTROLLER = "/api/v2/cmdb/wireless-controller/inter-controller"
    LOG = "/api/v2/cmdb/wireless-controller/log"
    LW_PROFILE = "/api/v2/cmdb/wireless-controller/lw-profile"
    MPSK_PROFILE = "/api/v2/cmdb/wireless-controller/mpsk-profile"
    NAC_PROFILE = "/api/v2/cmdb/wireless-controller/nac-profile"
    QOS_PROFILE = "/api/v2/cmdb/wireless-controller/qos-profile"
    REGION = "/api/v2/cmdb/wireless-controller/region"
    RF_ANALYSIS = "/api/v2/cmdb/wireless-controller/rf-analysis"
    SCAN = "/api/v2/cmdb/wireless-controller/scan"
    SETTING = "/api/v2/cmdb/wireless-controller/setting"
    SNMP = "/api/v2/cmdb/wireless-controller/snmp"
    SPECTRAL_INFO = "/api/v2/cmdb/wireless-controller/spectral-info"
    SSID_POLICY = "/api/v2/cmdb/wireless-controller/ssid-policy"
    STATISTICS = "/api/v2/cmdb/wireless-controller/statistics"
    STATUS = "/api/v2/cmdb/wireless-controller/status"
    SYSLOG_PROFILE = "/api/v2/cmdb/wireless-controller/syslog-profile"
    TIMERS = "/api/v2/cmdb/wireless-controller/timers"
    UTM_PROFILE = "/api/v2/cmdb/wireless-controller/utm-profile"
    VAP = "/api/v2/cmdb/wireless-controller/vap"
    VAP_GROUP = "/api/v2/cmdb/wireless-controller/vap-group"
    VAP_STATUS = "/api/v2/cmdb/wireless-controller/vap-status"
    WAG_PROFILE = "/api/v2/cmdb/wireless-controller/wag-profile"
    WIDS_PROFILE = "/api/v2/cmdb/wireless-controller/wids-profile"
    WLCHANLISTLIC = "/api/v2/cmdb/wireless-controller/wlchanlistlic"
    WTP = "/api/v2/cmdb/wireless-controller/wtp"
    WTP_GROUP = "/api/v2/cmdb/wireless-controller/wtp-group"
    WTP_PROFILE = "/api/v2/cmdb/wireless-controller/wtp-profile"
    WTP_STATUS = "/api/v2/cmdb/wireless-controller/wtp-status"


class CmdbWirelessControllerHotspot20(StrEnum):
    """Configuration API (CMDB) endpoints for wireless-controller.hotspot20 (/api/v2/cmdb/wireless-controller.hotspot20/*)."""

    ANQP_3GPP_CELLULAR = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-3gpp-cellular"
    ANQP_IP_ADDRESS_TYPE = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-ip-address-type"
    ANQP_NAI_REALM = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-nai-realm"
    ANQP_NETWORK_AUTH_TYPE = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-network-auth-type"
    ANQP_ROAMING_CONSORTIUM = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-roaming-consortium"
    ANQP_VENUE_NAME = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-venue-name"
    ANQP_VENUE_URL = "/api/v2/cmdb/wireless-controller.hotspot20/anqp-venue-url"
    H2QP_ADVICE_OF_CHARGE = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-advice-of-charge"
    H2QP_CONN_CAPABILITY = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-conn-capability"
    H2QP_OPERATOR_NAME = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-operator-name"
    H2QP_OSU_PROVIDER = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-osu-provider"
    H2QP_OSU_PROVIDER_NAI = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-osu-provider-nai"
    H2QP_TERMS_AND_CONDITIONS = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-terms-and-conditions"
    H2QP_WAN_METRIC = "/api/v2/cmdb/wireless-controller.hotspot20/h2qp-wan-metric"
    HS_PROFILE = "/api/v2/cmdb/wireless-controller.hotspot20/hs-profile"
    ICON = "/api/v2/cmdb/wireless-controller.hotspot20/icon"
    QOS_MAP = "/api/v2/cmdb/wireless-controller.hotspot20/qos-map"


class CmdbZtna(StrEnum):
    """Configuration API (CMDB) endpoints for ztna (/api/v2/cmdb/ztna/*)."""

    CONNECTOR_EDGE = "/api/v2/cmdb/ztna/connector-edge"
    DESTINATION = "/api/v2/cmdb/ztna/destination"
    REVERSE_CONNECTOR = "/api/v2/cmdb/ztna/reverse-connector"
    SERVICE_CONNECTOR = "/api/v2/cmdb/ztna/service-connector"
    TRAFFIC_FORWARD_PROXY = "/api/v2/cmdb/ztna/traffic-forward-proxy"
    WEB_PORTAL = "/api/v2/cmdb/ztna/web-portal"
    WEB_PORTAL_BOOKMARK = "/api/v2/cmdb/ztna/web-portal-bookmark"
    WEB_PROXY = "/api/v2/cmdb/ztna/web-proxy"


class LogSearch(StrEnum):
    """Log API endpoints (/api/v2/log/search/*) for asynchronous log search status and abort."""

    ABORT = "/api/v2/log/search/abort/{session_id}"
    STATUS = "/api/v2/log/search/status/{session_id}"


class LogSource(StrEnum):
    """Log API endpoints (/api/v2/log/{source}/*) for traffic, event, and UTM log retrieval and archives."""

    ARCHIVE = "/api/v2/log/{source}/{type}/archive"
    ARCHIVE_DOWNLOAD = "/api/v2/log/{source}/{type}/archive-download"
    ENTRIES = "/api/v2/log/{source}/{type}"
    RAW = "/api/v2/log/{source}/{type}/raw"
    VIRUS_ARCHIVE = "/api/v2/log/{source}/virus/archive"


class MonitorApp(StrEnum):
    """Monitor API endpoints for app (/api/v2/monitor/app/*) — live state and actions."""

    HOLD_SIGNATURES = "/api/v2/monitor/app/hold-signatures"


class MonitorAzure(StrEnum):
    """Monitor API endpoints for azure (/api/v2/monitor/azure/*) — live state and actions."""

    APPLICATION_LIST = "/api/v2/monitor/azure/application-list"
    APPLICATION_LIST_REFRESH = "/api/v2/monitor/azure/application-list/refresh"


class MonitorEndpointControl(StrEnum):
    """Monitor API endpoints for endpoint-control (/api/v2/monitor/endpoint-control/*) — live state and actions."""

    AVATAR_DOWNLOAD = "/api/v2/monitor/endpoint-control/avatar/download"
    EMS_CERT_STATUS = "/api/v2/monitor/endpoint-control/ems/cert-status"
    EMS_MALWARE_HASH = "/api/v2/monitor/endpoint-control/ems/malware-hash"
    EMS_STATUS = "/api/v2/monitor/endpoint-control/ems/status"
    EMS_STATUS_SUMMARY = "/api/v2/monitor/endpoint-control/ems/status-summary"
    EMS_UNVERIFY_CERT = "/api/v2/monitor/endpoint-control/ems/unverify-cert"
    EMS_VERIFY_CERT = "/api/v2/monitor/endpoint-control/ems/verify-cert"
    INSTALLER = "/api/v2/monitor/endpoint-control/installer"
    INSTALLER_DOWNLOAD = "/api/v2/monitor/endpoint-control/installer/download"
    RECORD_LIST = "/api/v2/monitor/endpoint-control/record-list"
    SUMMARY = "/api/v2/monitor/endpoint-control/summary"


class MonitorExtenderController(StrEnum):
    """Monitor API endpoints for extender-controller (/api/v2/monitor/extender-controller/*) — live state and actions."""

    EXTENDER = "/api/v2/monitor/extender-controller/extender"
    EXTENDER_DIAGNOSE = "/api/v2/monitor/extender-controller/extender/diagnose"
    EXTENDER_MODEM_FIRMWARE = "/api/v2/monitor/extender-controller/extender/modem-firmware"
    EXTENDER_RESET = "/api/v2/monitor/extender-controller/extender/reset"
    EXTENDER_UPGRADE = "/api/v2/monitor/extender-controller/extender/upgrade"


class MonitorExtensionController(StrEnum):
    """Monitor API endpoints for extension-controller (/api/v2/monitor/extension-controller/*) — live state and actions."""

    FORTIGATE = "/api/v2/monitor/extension-controller/fortigate"
    LAN_EXTENSION_VDOM_STATUS = "/api/v2/monitor/extension-controller/lan-extension-vdom-status"


class MonitorFirewall(StrEnum):
    """Monitor API endpoints for firewall (/api/v2/monitor/firewall/*) — live state and actions."""

    ACL = "/api/v2/monitor/firewall/acl"
    ACL6 = "/api/v2/monitor/firewall/acl6"
    ACL6_CLEAR_COUNTERS = "/api/v2/monitor/firewall/acl6/clear_counters"
    ACL_CLEAR_COUNTERS = "/api/v2/monitor/firewall/acl/clear_counters"
    ADDRESS6_DYNAMIC = "/api/v2/monitor/firewall/address6-dynamic"
    ADDRESS_DYNAMIC = "/api/v2/monitor/firewall/address-dynamic"
    ADDRESS_FQDNS = "/api/v2/monitor/firewall/address-fqdns"
    ADDRESS_FQDNS6 = "/api/v2/monitor/firewall/address-fqdns6"
    CENTRAL_SNAT_MAP = "/api/v2/monitor/firewall/central-snat-map"
    CENTRAL_SNAT_MAP_CLEAR_COUNTERS = "/api/v2/monitor/firewall/central-snat-map/clear-counters"
    CENTRAL_SNAT_MAP_RESET = "/api/v2/monitor/firewall/central-snat-map/reset"
    CHECK_ADDRGRP_EXCLUDE_MAC_MEMBER = "/api/v2/monitor/firewall/check-addrgrp-exclude-mac-member"
    CLEARPASS_ADDRESS_ADD = "/api/v2/monitor/firewall/clearpass-address/add"
    CLEARPASS_ADDRESS_DELETE = "/api/v2/monitor/firewall/clearpass-address/delete"
    DNAT = "/api/v2/monitor/firewall/dnat"
    DNAT_CLEAR_COUNTERS = "/api/v2/monitor/firewall/dnat/clear-counters"
    DNAT_RESET = "/api/v2/monitor/firewall/dnat/reset"
    GTP = "/api/v2/monitor/firewall/gtp"
    GTP_FLUSH = "/api/v2/monitor/firewall/gtp/flush"
    GTP_RUNTIME_STATISTICS = "/api/v2/monitor/firewall/gtp-runtime-statistics"
    GTP_STATISTICS = "/api/v2/monitor/firewall/gtp-statistics"
    HEALTH = "/api/v2/monitor/firewall/health"
    INITIAL_POLICY = "/api/v2/monitor/firewall/initial-policy"
    INTERNET_SERVICE_BASIC = "/api/v2/monitor/firewall/internet-service-basic"
    INTERNET_SERVICE_DETAILS = "/api/v2/monitor/firewall/internet-service-details"
    INTERNET_SERVICE_FQDN = "/api/v2/monitor/firewall/internet-service-fqdn"
    INTERNET_SERVICE_FQDN_ICON_IDS = "/api/v2/monitor/firewall/internet-service-fqdn-icon-ids"
    INTERNET_SERVICE_MATCH = "/api/v2/monitor/firewall/internet-service-match"
    INTERNET_SERVICE_REPUTATION = "/api/v2/monitor/firewall/internet-service-reputation"
    IPPOOL = "/api/v2/monitor/firewall/ippool"
    IPPOOL_MAPPING = "/api/v2/monitor/firewall/ippool/mapping"
    LOAD_BALANCE = "/api/v2/monitor/firewall/load-balance"
    LOCAL_IN = "/api/v2/monitor/firewall/local-in"
    LOCAL_IN6 = "/api/v2/monitor/firewall/local-in6"
    MULTICAST_POLICY = "/api/v2/monitor/firewall/multicast-policy"
    MULTICAST_POLICY6 = "/api/v2/monitor/firewall/multicast-policy6"
    MULTICAST_POLICY6_CLEAR_COUNTERS = "/api/v2/monitor/firewall/multicast-policy6/clear_counters"
    MULTICAST_POLICY6_RESET = "/api/v2/monitor/firewall/multicast-policy6/reset"
    MULTICAST_POLICY_CLEAR_COUNTERS = "/api/v2/monitor/firewall/multicast-policy/clear_counters"
    MULTICAST_POLICY_RESET = "/api/v2/monitor/firewall/multicast-policy/reset"
    NETWORK_SERVICE_DYNAMIC = "/api/v2/monitor/firewall/network-service-dynamic"
    PER_IP_SHAPER = "/api/v2/monitor/firewall/per-ip-shaper"
    PER_IP_SHAPER_RESET = "/api/v2/monitor/firewall/per-ip-shaper/reset"
    POLICY = "/api/v2/monitor/firewall/policy"
    POLICY_CLEAR_COUNTERS = "/api/v2/monitor/firewall/policy/clear_counters"
    POLICY_LOOKUP = "/api/v2/monitor/firewall/policy-lookup"
    POLICY_RESET = "/api/v2/monitor/firewall/policy/reset"
    POLICY_UPDATE_GLOBAL_LABEL = "/api/v2/monitor/firewall/policy/update-global-label"
    PROXY_POLICY = "/api/v2/monitor/firewall/proxy-policy"
    PROXY_POLICY_CLEAR_COUNTERS = "/api/v2/monitor/firewall/proxy-policy/clear_counters"
    PROXY_SESSIONS = "/api/v2/monitor/firewall/proxy/sessions"
    SAAS_APPLICATION = "/api/v2/monitor/firewall/saas-application"
    SDN_CONNECTOR_FILTERS = "/api/v2/monitor/firewall/sdn-connector-filters"
    SECURITY_POLICY = "/api/v2/monitor/firewall/security-policy"
    SECURITY_POLICY_CLEAR_COUNTERS = "/api/v2/monitor/firewall/security-policy/clear_counters"
    SECURITY_POLICY_UPDATE_GLOBAL_LABEL = "/api/v2/monitor/firewall/security-policy/update-global-label"
    SESSION6_CLOSE_MULTIPLE = "/api/v2/monitor/firewall/session6/close-multiple"
    SESSIONS = "/api/v2/monitor/firewall/sessions"
    SESSION_CLOSE = "/api/v2/monitor/firewall/session/close"
    SESSION_CLOSE_ALL = "/api/v2/monitor/firewall/session/close-all"
    SESSION_CLOSE_MULTIPLE = "/api/v2/monitor/firewall/session/close-multiple"
    SHAPER = "/api/v2/monitor/firewall/shaper"
    SHAPER_MULTI_CLASS_SHAPER = "/api/v2/monitor/firewall/shaper/multi-class-shaper"
    SHAPER_RESET = "/api/v2/monitor/firewall/shaper/reset"
    UUID_LIST = "/api/v2/monitor/firewall/uuid-list"
    UUID_TYPE_LOOKUP = "/api/v2/monitor/firewall/uuid-type-lookup"
    VIP_OVERLAP = "/api/v2/monitor/firewall/vip-overlap"
    ZTNA_FIREWALL_POLICY_CLEAR_COUNTERS = "/api/v2/monitor/firewall/ztna-firewall-policy/clear-counters"


class MonitorFirmware(StrEnum):
    """Monitor API endpoints for firmware (/api/v2/monitor/firmware/*) — live state and actions."""

    EXTENSION_DEVICE = "/api/v2/monitor/firmware/extension-device"
    EXTENSION_DEVICE_DOWNLOAD_IMAGE = "/api/v2/monitor/firmware/extension-device/download-image"
    EXTENSION_DEVICE_IMAGE = "/api/v2/monitor/firmware/extension-device/image"
    EXTENSION_DEVICE_IMAGE_LIST = "/api/v2/monitor/firmware/extension-device/image-list"
    EXTENSION_DEVICE_TRIGGER_UPDATE = "/api/v2/monitor/firmware/extension-device/trigger-update"
    EXTENSION_DEVICE_UPDATE_STATUS = "/api/v2/monitor/firmware/extension-device/update-status"
    EXTENSION_DEVICE_UPLOAD_IMAGE = "/api/v2/monitor/firmware/extension-device/upload-image"


class MonitorFortiguard(StrEnum):
    """Monitor API endpoints for fortiguard (/api/v2/monitor/fortiguard/*) — live state and actions."""

    ANSWERS = "/api/v2/monitor/fortiguard/answers"
    REDIRECT_PORTAL = "/api/v2/monitor/fortiguard/redirect-portal"
    SERVICE_COMMUNICATION_STATS = "/api/v2/monitor/fortiguard/service-communication-stats"


class MonitorFortiview(StrEnum):
    """Monitor API endpoints for fortiview (/api/v2/monitor/fortiview/*) — live state and actions."""

    HISTORICAL_STATISTICS = "/api/v2/monitor/fortiview/historical-statistics"
    REALTIME_PROXY_STATISTICS = "/api/v2/monitor/fortiview/realtime-proxy-statistics"
    REALTIME_STATISTICS = "/api/v2/monitor/fortiview/realtime-statistics"
    SESSION_CANCEL = "/api/v2/monitor/fortiview/session/cancel"


class MonitorGeoip(StrEnum):
    """Monitor API endpoints for geoip (/api/v2/monitor/geoip/*) — live state and actions."""

    GEOIP_QUERY = "/api/v2/monitor/geoip/geoip-query"


class MonitorIps(StrEnum):
    """Monitor API endpoints for ips (/api/v2/monitor/ips/*) — live state and actions."""

    ANOMALY = "/api/v2/monitor/ips/anomaly"
    HOLD_SIGNATURES = "/api/v2/monitor/ips/hold-signatures"
    METADATA = "/api/v2/monitor/ips/metadata"
    RATE_BASED = "/api/v2/monitor/ips/rate-based"
    SESSION_PERFORMANCE = "/api/v2/monitor/ips/session/performance"


class MonitorKeyringList(StrEnum):
    """Monitor API endpoints for keyring-list (/api/v2/monitor/keyring-list/*) — live state and actions."""

    FILE_COMMIT = "/api/v2/monitor/keyring-list/file/commit"


class MonitorLicense(StrEnum):
    """Monitor API endpoints for license (/api/v2/monitor/license/*) — live state and actions."""

    DATABASE_UPGRADE = "/api/v2/monitor/license/database/upgrade"
    FORTIANALYZER_STATUS = "/api/v2/monitor/license/fortianalyzer-status"
    FORTICARE_ORG_LIST = "/api/v2/monitor/license/forticare-org-list"
    FORTICARE_RESELLERS = "/api/v2/monitor/license/forticare-resellers"
    STATUS = "/api/v2/monitor/license/status"


class MonitorLog(StrEnum):
    """Monitor API endpoints for log (/api/v2/monitor/log/*) — live state and actions."""

    AV_ARCHIVE_DOWNLOAD = "/api/v2/monitor/log/av-archive/download"
    CURRENT_DISK_USAGE = "/api/v2/monitor/log/current-disk-usage"
    DEVICE_STATE = "/api/v2/monitor/log/device/state"
    FEATURE_SET = "/api/v2/monitor/log/feature-set"
    FORTIANALYZER = "/api/v2/monitor/log/fortianalyzer"
    FORTIANALYZER_QUEUE = "/api/v2/monitor/log/fortianalyzer-queue"
    FORTICLOUD = "/api/v2/monitor/log/forticloud"
    FORTICLOUD_CONNECTION = "/api/v2/monitor/log/forticloud/connection"
    FORTICLOUD_REPORT_DOWNLOAD = "/api/v2/monitor/log/forticloud-report/download"
    FORTICLOUD_REPORT_LIST = "/api/v2/monitor/log/forticloud-report-list"
    HISTORIC_DAILY_REMOTE_LOGS = "/api/v2/monitor/log/historic-daily-remote-logs"
    HOURLY_DISK_USAGE = "/api/v2/monitor/log/hourly-disk-usage"
    LOCAL_REPORT_DELETE = "/api/v2/monitor/log/local-report/delete"
    LOCAL_REPORT_DOWNLOAD = "/api/v2/monitor/log/local-report/download"
    LOCAL_REPORT_LIST = "/api/v2/monitor/log/local-report-list"
    POLICY_ARCHIVE_DOWNLOAD = "/api/v2/monitor/log/policy-archive/download"
    STATS = "/api/v2/monitor/log/stats"
    STATS_RESET = "/api/v2/monitor/log/stats/reset"


class MonitorNetwork(StrEnum):
    """Monitor API endpoints for network (/api/v2/monitor/network/*) — live state and actions."""

    ARP = "/api/v2/monitor/network/arp"
    DDNS_LOOKUP = "/api/v2/monitor/network/ddns/lookup"
    DDNS_SERVERS = "/api/v2/monitor/network/ddns/servers"
    DEBUG_FLOW_START = "/api/v2/monitor/network/debug-flow/start"
    DEBUG_FLOW_STOP = "/api/v2/monitor/network/debug-flow/stop"
    DNS_LATENCY = "/api/v2/monitor/network/dns/latency"
    FORTIGUARD_LIVE_SERVICES_LATENCY = "/api/v2/monitor/network/fortiguard/live-services-latency"
    LLDP_NEIGHBORS = "/api/v2/monitor/network/lldp/neighbors"
    LLDP_PORTS = "/api/v2/monitor/network/lldp/ports"
    REVERSE_IP_LOOKUP = "/api/v2/monitor/network/reverse-ip-lookup"


class MonitorRegistration(StrEnum):
    """Monitor API endpoints for registration (/api/v2/monitor/registration/*) — live state and actions."""

    FORTICARE_ADD_LICENSE = "/api/v2/monitor/registration/forticare/add-license"
    FORTICARE_CHECK_CONNECTIVITY = "/api/v2/monitor/registration/forticare/check-connectivity"
    FORTICARE_CREATE = "/api/v2/monitor/registration/forticare/create"
    FORTICARE_DEREGISTER_DEVICE = "/api/v2/monitor/registration/forticare/deregister-device"
    FORTICARE_LOGIN = "/api/v2/monitor/registration/forticare/login"
    FORTICARE_TRANSFER = "/api/v2/monitor/registration/forticare/transfer"
    FORTICLOUD_DEVICE_STATUS = "/api/v2/monitor/registration/forticloud/device-status"
    FORTICLOUD_DISCLAIMER = "/api/v2/monitor/registration/forticloud/disclaimer"
    FORTICLOUD_DOMAINS = "/api/v2/monitor/registration/forticloud/domains"
    FORTICLOUD_LOGIN = "/api/v2/monitor/registration/forticloud/login"
    FORTICLOUD_LOGOUT = "/api/v2/monitor/registration/forticloud/logout"
    FORTICLOUD_MIGRATE = "/api/v2/monitor/registration/forticloud/migrate"
    FORTICLOUD_REGISTER_DEVICE = "/api/v2/monitor/registration/forticloud/register-device"
    VDOM_ADD_LICENSE = "/api/v2/monitor/registration/vdom/add-license"


class MonitorRouter(StrEnum):
    """Monitor API endpoints for router (/api/v2/monitor/router/*) — live state and actions."""

    BGP_CLEAR_SOFT_IN = "/api/v2/monitor/router/bgp/clear-soft-in"
    BGP_CLEAR_SOFT_OUT = "/api/v2/monitor/router/bgp/clear-soft-out"
    BGP_NEIGHBORS = "/api/v2/monitor/router/bgp/neighbors"
    BGP_NEIGHBORS6 = "/api/v2/monitor/router/bgp/neighbors6"
    BGP_NEIGHBORS_STATISTICS = "/api/v2/monitor/router/bgp/neighbors-statistics"
    BGP_PATHS = "/api/v2/monitor/router/bgp/paths"
    BGP_PATHS6 = "/api/v2/monitor/router/bgp/paths6"
    BGP_PATHS_STATISTICS = "/api/v2/monitor/router/bgp/paths-statistics"
    BGP_SOFT_RESET_NEIGHBOR = "/api/v2/monitor/router/bgp/soft-reset-neighbor"
    CHARTS = "/api/v2/monitor/router/charts"
    IPV4 = "/api/v2/monitor/router/ipv4"
    IPV6 = "/api/v2/monitor/router/ipv6"
    LOOKUP = "/api/v2/monitor/router/lookup"
    LOOKUP_HA_PEER = "/api/v2/monitor/router/lookup/ha-peer"
    LOOKUP_POLICY = "/api/v2/monitor/router/lookup-policy"
    OSPF_NEIGHBORS = "/api/v2/monitor/router/ospf/neighbors"
    POLICY = "/api/v2/monitor/router/policy"
    POLICY6 = "/api/v2/monitor/router/policy6"
    SDWAN_ROUTES = "/api/v2/monitor/router/sdwan/routes"
    SDWAN_ROUTES6 = "/api/v2/monitor/router/sdwan/routes6"
    SDWAN_ROUTES_STATISTICS = "/api/v2/monitor/router/sdwan/routes-statistics"
    STATISTICS = "/api/v2/monitor/router/statistics"


class MonitorSdwan(StrEnum):
    """Monitor API endpoints for sdwan (/api/v2/monitor/sdwan/*) — live state and actions."""

    LINK_MONITOR_METRICS_REPORT = "/api/v2/monitor/sdwan/link-monitor-metrics/report"


class MonitorSwitchController(StrEnum):
    """Monitor API endpoints for switch-controller (/api/v2/monitor/switch-controller/*) — live state and actions."""

    DETECTED_DEVICE = "/api/v2/monitor/switch-controller/detected-device"
    FSW_FIRMWARE = "/api/v2/monitor/switch-controller/fsw-firmware"
    FSW_FIRMWARE_DOWNLOAD = "/api/v2/monitor/switch-controller/fsw-firmware/download"
    FSW_FIRMWARE_PUSH = "/api/v2/monitor/switch-controller/fsw-firmware/push"
    FSW_FIRMWARE_UPLOAD = "/api/v2/monitor/switch-controller/fsw-firmware/upload"
    ISL_LOCKDOWN_STATUS = "/api/v2/monitor/switch-controller/isl-lockdown/status"
    ISL_LOCKDOWN_UPDATE = "/api/v2/monitor/switch-controller/isl-lockdown/update"
    KNOWN_NAC_DEVICE_CRITERIA_LIST = "/api/v2/monitor/switch-controller/known-nac-device-criteria-list"
    MANAGED_SWITCH_BIOS = "/api/v2/monitor/switch-controller/managed-switch/bios"
    MANAGED_SWITCH_BOUNCE_PORT = "/api/v2/monitor/switch-controller/managed-switch/bounce-port"
    MANAGED_SWITCH_CABLE_STATUS = "/api/v2/monitor/switch-controller/managed-switch/cable-status"
    MANAGED_SWITCH_CONFIG_SYNC = "/api/v2/monitor/switch-controller/managed-switch/config-sync"
    MANAGED_SWITCH_DHCP_SNOOPING = "/api/v2/monitor/switch-controller/managed-switch/dhcp-snooping"
    MANAGED_SWITCH_FACEPLATE_XML = "/api/v2/monitor/switch-controller/managed-switch/faceplate-xml"
    MANAGED_SWITCH_FACTORY_RESET = "/api/v2/monitor/switch-controller/managed-switch/factory-reset"
    MANAGED_SWITCH_HEALTH_STATUS = "/api/v2/monitor/switch-controller/managed-switch/health-status"
    MANAGED_SWITCH_MODELS = "/api/v2/monitor/switch-controller/managed-switch/models"
    MANAGED_SWITCH_POE_RESET = "/api/v2/monitor/switch-controller/managed-switch/poe-reset"
    MANAGED_SWITCH_PORT_HEALTH = "/api/v2/monitor/switch-controller/managed-switch/port-health"
    MANAGED_SWITCH_PORT_STATS = "/api/v2/monitor/switch-controller/managed-switch/port-stats"
    MANAGED_SWITCH_PORT_STATS_RESET = "/api/v2/monitor/switch-controller/managed-switch/port-stats-reset"
    MANAGED_SWITCH_RESTART = "/api/v2/monitor/switch-controller/managed-switch/restart"
    MANAGED_SWITCH_STATUS = "/api/v2/monitor/switch-controller/managed-switch/status"
    MANAGED_SWITCH_TRANSCEIVERS = "/api/v2/monitor/switch-controller/managed-switch/transceivers"
    MANAGED_SWITCH_TX_RX = "/api/v2/monitor/switch-controller/managed-switch/tx-rx"
    MANAGED_SWITCH_UPDATE = "/api/v2/monitor/switch-controller/managed-switch/update"
    MATCHED_DEVICES = "/api/v2/monitor/switch-controller/matched-devices"
    MCLAG_ICL_ELIGIBLE_PEER = "/api/v2/monitor/switch-controller/mclag-icl/eligible-peer"
    MCLAG_ICL_SET_TIER1 = "/api/v2/monitor/switch-controller/mclag-icl/set-tier1"
    MCLAG_ICL_SET_TIER_PLUS = "/api/v2/monitor/switch-controller/mclag-icl/set-tier-plus"
    MCLAG_ICL_TIER_PLUS_CANDIDATES = "/api/v2/monitor/switch-controller/mclag-icl/tier-plus-candidates"
    NAC_DEVICE_STATS = "/api/v2/monitor/switch-controller/nac-device/stats"
    RECOMMENDATION_PSE_CONFIG = "/api/v2/monitor/switch-controller/recommendation/pse-config"


class MonitorSystem(StrEnum):
    """Monitor API endpoints for system (/api/v2/monitor/system/*) — live state and actions."""

    ACME_CERTIFICATE_STATUS = "/api/v2/monitor/system/acme-certificate-status"
    ACQUIRED_DNS = "/api/v2/monitor/system/acquired-dns"
    ADMIN_CHANGE_VDOM_MODE = "/api/v2/monitor/system/admin/change-vdom-mode"
    API_USER_GENERATE_KEY = "/api/v2/monitor/system/api-user/generate-key"
    AUTOMATION_ACTION_STATS = "/api/v2/monitor/system/automation-action/stats"
    AUTOMATION_STITCH_STATS = "/api/v2/monitor/system/automation-stitch/stats"
    AUTOMATION_STITCH_TEST = "/api/v2/monitor/system/automation-stitch/test"
    AUTOMATION_STITCH_WEBHOOK = "/api/v2/monitor/system/automation-stitch/webhook"
    AVAILABLE_CERTIFICATES = "/api/v2/monitor/system/available-certificates"
    AVAILABLE_INTERFACES = "/api/v2/monitor/system/available-interfaces"
    AVAILABLE_INTERFACES_META = "/api/v2/monitor/system/available-interfaces/meta"
    BOTNET = "/api/v2/monitor/system/botnet"
    BOTNET_DOMAINS = "/api/v2/monitor/system/botnet-domains"
    BOTNET_DOMAINS_HITS = "/api/v2/monitor/system/botnet-domains/hits"
    BOTNET_DOMAINS_STAT = "/api/v2/monitor/system/botnet-domains/stat"
    BOTNET_STAT = "/api/v2/monitor/system/botnet/stat"
    CELLULAR_MODEM_FIRMWARE = "/api/v2/monitor/system/cellular-modem/firmware"
    CELLULAR_MODEM_STATUS = "/api/v2/monitor/system/cellular-modem/status"
    CELLULAR_MODEM_UPGRADE = "/api/v2/monitor/system/cellular-modem/upgrade"
    CENTRAL_MANAGEMENT_STATUS = "/api/v2/monitor/system/central-management/status"
    CERTIFICATE_DOWNLOAD = "/api/v2/monitor/system/certificate/download"
    CERTIFICATE_READ_INFO = "/api/v2/monitor/system/certificate/read-info"
    CHANGE_PASSWORD = "/api/v2/monitor/system/change-password"
    CHECK_PORT_AVAILABILITY = "/api/v2/monitor/system/check-port-availability"
    CLUSTER_STATE = "/api/v2/monitor/system/cluster/state"
    COM_LOG_DOWNLOAD = "/api/v2/monitor/system/com-log/download"
    COM_LOG_DUMP = "/api/v2/monitor/system/com-log/dump"
    COM_LOG_UPDATE = "/api/v2/monitor/system/com-log/update"
    CONFIG_BACKUP = "/api/v2/monitor/system/config/backup"
    CONFIG_ERROR_LOG_DOWNLOAD = "/api/v2/monitor/system/config-error-log/download"
    CONFIG_RESTORE = "/api/v2/monitor/system/config/restore"
    CONFIG_RESTORE_STATUS = "/api/v2/monitor/system/config/restore-status"
    CONFIG_REVISION = "/api/v2/monitor/system/config-revision"
    CONFIG_REVISION_DELETE = "/api/v2/monitor/system/config-revision/delete"
    CONFIG_REVISION_FILE = "/api/v2/monitor/system/config-revision/file"
    CONFIG_REVISION_INFO = "/api/v2/monitor/system/config-revision/info"
    CONFIG_REVISION_SAVE = "/api/v2/monitor/system/config-revision/save"
    CONFIG_REVISION_UPDATE_COMMENTS = "/api/v2/monitor/system/config-revision/update-comments"
    CONFIG_SCRIPT = "/api/v2/monitor/system/config-script"
    CONFIG_SCRIPT_DELETE = "/api/v2/monitor/system/config-script/delete"
    CONFIG_SCRIPT_RUN = "/api/v2/monitor/system/config-script/run"
    CONFIG_SCRIPT_UPLOAD = "/api/v2/monitor/system/config-script/upload"
    CONFIG_SYNC_STATUS = "/api/v2/monitor/system/config-sync/status"
    CONFIG_USB_FILELIST = "/api/v2/monitor/system/config/usb-filelist"
    CRASH_LOG_DOWNLOAD = "/api/v2/monitor/system/crash-log/download"
    CSF = "/api/v2/monitor/system/csf"
    CSF_PENDING_AUTHORIZATIONS = "/api/v2/monitor/system/csf/pending-authorizations"
    CSF_REGISTER_APPLIANCE = "/api/v2/monitor/system/csf/register-appliance"
    CSF_UPSTREAM_AUTHORIZE = "/api/v2/monitor/system/csf/upstream-authorize"
    CSF_UPSTREAM_STATUS = "/api/v2/monitor/system/csf/upstream-status"
    CURRENT_ADMINS = "/api/v2/monitor/system/current-admins"
    DEBUG_DOWNLOAD = "/api/v2/monitor/system/debug/download"
    DHCP = "/api/v2/monitor/system/dhcp"
    DHCP6_REVOKE = "/api/v2/monitor/system/dhcp6/revoke"
    DHCP_CONVERT_FROM_TEMPLATE = "/api/v2/monitor/system/dhcp/convert-from-template"
    DHCP_REVOKE = "/api/v2/monitor/system/dhcp/revoke"
    DISCONNECT_ADMINS = "/api/v2/monitor/system/disconnect-admins"
    EP_3G_MODEM = "/api/v2/monitor/system/3g-modem"
    EXTERNAL_RESOURCE_DYNAMIC = "/api/v2/monitor/system/external-resource/dynamic"
    EXTERNAL_RESOURCE_ENTRY_LIST = "/api/v2/monitor/system/external-resource/entry-list"
    EXTERNAL_RESOURCE_GENERIC_ADDRESS = "/api/v2/monitor/system/external-resource/generic-address"
    EXTERNAL_RESOURCE_REFRESH = "/api/v2/monitor/system/external-resource/refresh"
    EXTERNAL_RESOURCE_VALIDATE_JSONPATH = "/api/v2/monitor/system/external-resource/validate-jsonpath"
    FIRMWARE = "/api/v2/monitor/system/firmware"
    FIRMWARE_UPGRADE = "/api/v2/monitor/system/firmware/upgrade"
    FIRMWARE_UPGRADE_PATHS = "/api/v2/monitor/system/firmware/upgrade-paths"
    FORTIGUARD_CLEAR_STATISTICS = "/api/v2/monitor/system/fortiguard/clear-statistics"
    FORTIGUARD_MANUAL_UPDATE = "/api/v2/monitor/system/fortiguard/manual-update"
    FORTIGUARD_SERVER_INFO = "/api/v2/monitor/system/fortiguard/server-info"
    FORTIGUARD_TEST_AVAILABILITY = "/api/v2/monitor/system/fortiguard/test-availability"
    FORTIGUARD_UPDATE = "/api/v2/monitor/system/fortiguard/update"
    FORTIMANAGER_BACKUP_ACTION = "/api/v2/monitor/system/fortimanager/backup-action"
    FORTIMANAGER_BACKUP_DETAILS = "/api/v2/monitor/system/fortimanager/backup-details"
    FORTIMANAGER_BACKUP_SUMMARY = "/api/v2/monitor/system/fortimanager/backup-summary"
    FSCK_START = "/api/v2/monitor/system/fsck/start"
    FSCK_STATUS = "/api/v2/monitor/system/fsck/status"
    GLOBAL_RESOURCES = "/api/v2/monitor/system/global-resources"
    GLOBAL_SEARCH = "/api/v2/monitor/system/global-search"
    HA_BACKUP_HB_USED = "/api/v2/monitor/system/ha-backup-hb-used"
    HA_CHECKSUMS = "/api/v2/monitor/system/ha-checksums"
    HA_HISTORY = "/api/v2/monitor/system/ha-history"
    HA_HW_INTERFACE = "/api/v2/monitor/system/ha-hw-interface"
    HA_NONSYNC_CHECKSUMS = "/api/v2/monitor/system/ha-nonsync-checksums"
    HA_PEER = "/api/v2/monitor/system/ha-peer"
    HA_PEER_DISCONNECT = "/api/v2/monitor/system/ha-peer/disconnect"
    HA_PEER_UPDATE = "/api/v2/monitor/system/ha-peer/update"
    HA_STATISTICS = "/api/v2/monitor/system/ha-statistics"
    HA_TABLE_CHECKSUMS = "/api/v2/monitor/system/ha-table-checksums"
    HA_TABLE_CONFIGURATION = "/api/v2/monitor/system/ha-table-configuration"
    HSCALEFW_LICENSE_UPLOAD = "/api/v2/monitor/system/hscalefw-license/upload"
    INTERFACE = "/api/v2/monitor/system/interface"
    INTERFACE_CONNECTED_ADMINS_INFO = "/api/v2/monitor/system/interface-connected-admins-info"
    INTERFACE_DHCP_RENEW = "/api/v2/monitor/system/interface/dhcp-renew"
    INTERFACE_DHCP_STATUS = "/api/v2/monitor/system/interface/dhcp-status"
    INTERFACE_KERNEL_INTERFACES = "/api/v2/monitor/system/interface/kernel-interfaces"
    INTERFACE_POE = "/api/v2/monitor/system/interface/poe"
    INTERFACE_POE_USAGE = "/api/v2/monitor/system/interface/poe-usage"
    INTERFACE_SPEED_TEST_STATUS = "/api/v2/monitor/system/interface/speed-test-status"
    INTERFACE_SPEED_TEST_TRIGGER = "/api/v2/monitor/system/interface/speed-test-trigger"
    INTERFACE_TRANSCEIVERS = "/api/v2/monitor/system/interface/transceivers"
    INTERFACE_WAKE_ON_LAN = "/api/v2/monitor/system/interface/wake-on-lan"
    IPAM_LIST = "/api/v2/monitor/system/ipam/list"
    IPAM_STATUS = "/api/v2/monitor/system/ipam/status"
    IPAM_UTILIZATION = "/api/v2/monitor/system/ipam/utilization"
    IPCONF = "/api/v2/monitor/system/ipconf"
    LINK_MONITOR = "/api/v2/monitor/system/link-monitor"
    LOGDISK_FORMAT = "/api/v2/monitor/system/logdisk/format"
    LTE_MODEM_STATUS = "/api/v2/monitor/system/lte-modem/status"
    LTE_MODEM_UPGRADE = "/api/v2/monitor/system/lte-modem/upgrade"
    LTE_MODEM_UPLOAD = "/api/v2/monitor/system/lte-modem/upload"
    MODEM = "/api/v2/monitor/system/modem"
    MODEM_CONNECT = "/api/v2/monitor/system/modem/connect"
    MODEM_DISCONNECT = "/api/v2/monitor/system/modem/disconnect"
    MODEM_RESET = "/api/v2/monitor/system/modem/reset"
    MODEM_UPDATE = "/api/v2/monitor/system/modem/update"
    MONITOR_SENSOR = "/api/v2/monitor/system/monitor-sensor"
    NTP_STATUS = "/api/v2/monitor/system/ntp/status"
    OBJECT_USAGE = "/api/v2/monitor/system/object/usage"
    OS_REBOOT = "/api/v2/monitor/system/os/reboot"
    OS_SHUTDOWN = "/api/v2/monitor/system/os/shutdown"
    PASSWORD_POLICY_CONFORM = "/api/v2/monitor/system/password-policy-conform"
    PERFORMANCE_STATUS = "/api/v2/monitor/system/performance/status"
    PRIVATE_DATA_ENCRYPTION_SET = "/api/v2/monitor/system/private-data-encryption/set"
    PROCESS_KILL = "/api/v2/monitor/system/process/kill"
    RESOLVE_FQDN = "/api/v2/monitor/system/resolve-fqdn"
    RESOURCE_USAGE = "/api/v2/monitor/system/resource/usage"
    RUNNING_PROCESSES = "/api/v2/monitor/system/running-processes"
    SANDBOX_CLOUD_REGIONS = "/api/v2/monitor/system/sandbox/cloud-regions"
    SANDBOX_CONNECTION = "/api/v2/monitor/system/sandbox/connection"
    SANDBOX_DETECT = "/api/v2/monitor/system/sandbox/detect"
    SANDBOX_STATS = "/api/v2/monitor/system/sandbox/stats"
    SANDBOX_STATUS = "/api/v2/monitor/system/sandbox/status"
    SDN_CONNECTOR_NSX_SECURITY_TAGS = "/api/v2/monitor/system/sdn-connector/nsx-security-tags"
    SDN_CONNECTOR_STATUS = "/api/v2/monitor/system/sdn-connector/status"
    SDN_CONNECTOR_UPDATE = "/api/v2/monitor/system/sdn-connector/update"
    SDN_CONNECTOR_VALIDATE_GCP_KEY = "/api/v2/monitor/system/sdn-connector/validate-gcp-key"
    SECURITY_RATING = "/api/v2/monitor/system/security-rating"
    SECURITY_RATING_HISTORY = "/api/v2/monitor/system/security-rating/history"
    SECURITY_RATING_STATUS = "/api/v2/monitor/system/security-rating/status"
    SECURITY_RATING_SUPPORTED_REPORTS = "/api/v2/monitor/system/security-rating/supported-reports"
    SECURITY_RATING_TRIGGER = "/api/v2/monitor/system/security-rating/trigger"
    SENSOR_INFO = "/api/v2/monitor/system/sensor-info"
    STATUS = "/api/v2/monitor/system/status"
    STORAGE = "/api/v2/monitor/system/storage"
    THEME_PERMISSIONS = "/api/v2/monitor/system/theme/permissions"
    TIME = "/api/v2/monitor/system/time"
    TIMEZONE = "/api/v2/monitor/system/timezone"
    TIME_SET = "/api/v2/monitor/system/time/set"
    TRAFFIC_HISTORY_ENABLE_APP_BANDWIDTH_TRACKING = (
        "/api/v2/monitor/system/traffic-history/enable-app-bandwidth-tracking"
    )
    TRAFFIC_HISTORY_INTERFACE = "/api/v2/monitor/system/traffic-history/interface"
    TRAFFIC_HISTORY_TOP_APPLICATIONS = "/api/v2/monitor/system/traffic-history/top-applications"
    TRIGGER_HA_FORCE_RESYNC = "/api/v2/monitor/system/trigger-ha-force-resync"
    TRUSTED_CERT_AUTHORITIES = "/api/v2/monitor/system/trusted-cert-authorities"
    UPGRADE_REPORT_CURRENT = "/api/v2/monitor/system/upgrade-report/current"
    UPGRADE_REPORT_EXISTS = "/api/v2/monitor/system/upgrade-report/exists"
    UPGRADE_REPORT_SAVED = "/api/v2/monitor/system/upgrade-report/saved"
    USB_DEVICE_EJECT = "/api/v2/monitor/system/usb-device/eject"
    USB_LOG = "/api/v2/monitor/system/usb-log"
    USB_LOG_START = "/api/v2/monitor/system/usb-log/start"
    USB_LOG_STOP = "/api/v2/monitor/system/usb-log/stop"
    VDOM_LINK = "/api/v2/monitor/system/vdom-link"
    VDOM_RESOURCE = "/api/v2/monitor/system/vdom-resource"
    VMLICENSE_DOWNLOAD = "/api/v2/monitor/system/vmlicense/download"
    VMLICENSE_DOWNLOAD_EVAL = "/api/v2/monitor/system/vmlicense/download-eval"
    VMLICENSE_UPLOAD = "/api/v2/monitor/system/vmlicense/upload"
    VM_INFORMATION = "/api/v2/monitor/system/vm-information"


class MonitorUser(StrEnum):
    """Monitor API endpoints for user (/api/v2/monitor/user/*) — live state and actions."""

    BANNED = "/api/v2/monitor/user/banned"
    BANNED_ADD_USERS = "/api/v2/monitor/user/banned/add_users"
    BANNED_CHECK = "/api/v2/monitor/user/banned/check"
    BANNED_CLEAR_ALL = "/api/v2/monitor/user/banned/clear_all"
    BANNED_CLEAR_USERS = "/api/v2/monitor/user/banned/clear_users"
    COLLECTED_EMAIL = "/api/v2/monitor/user/collected-email"
    DEVICE_FORTICLIENT_VULNERABILITIES = "/api/v2/monitor/user/device/forticlient-vulnerabilities"
    DEVICE_IOT_QUERY = "/api/v2/monitor/user/device/iot-query"
    DEVICE_PURDUE_LEVEL = "/api/v2/monitor/user/device/purdue-level"
    DEVICE_QUERY = "/api/v2/monitor/user/device/query"
    DEVICE_STATS = "/api/v2/monitor/user/device/stats"
    FIREWALL = "/api/v2/monitor/user/firewall"
    FIREWALL_AUTH = "/api/v2/monitor/user/firewall/auth"
    FIREWALL_CHARTS = "/api/v2/monitor/user/firewall/charts"
    FIREWALL_COUNT = "/api/v2/monitor/user/firewall/count"
    FIREWALL_DEAUTH = "/api/v2/monitor/user/firewall/deauth"
    FORTITOKEN = "/api/v2/monitor/user/fortitoken"
    FORTITOKEN_ACTIVATE = "/api/v2/monitor/user/fortitoken/activate"
    FORTITOKEN_CLOUD_GROUPS = "/api/v2/monitor/user/fortitoken-cloud/groups"
    FORTITOKEN_CLOUD_IDP_CERTS = "/api/v2/monitor/user/fortitoken-cloud/idp-certs"
    FORTITOKEN_CLOUD_REALMS = "/api/v2/monitor/user/fortitoken-cloud/realms"
    FORTITOKEN_CLOUD_STATUS = "/api/v2/monitor/user/fortitoken-cloud/status"
    FORTITOKEN_CLOUD_TRIAL = "/api/v2/monitor/user/fortitoken-cloud/trial"
    FORTITOKEN_CLOUD_USERS = "/api/v2/monitor/user/fortitoken-cloud/users"
    FORTITOKEN_CLOUD_USER_SOURCES = "/api/v2/monitor/user/fortitoken-cloud/user-sources"
    FORTITOKEN_IMPORT_MOBILE = "/api/v2/monitor/user/fortitoken/import-mobile"
    FORTITOKEN_IMPORT_SEED = "/api/v2/monitor/user/fortitoken/import-seed"
    FORTITOKEN_IMPORT_TRIAL = "/api/v2/monitor/user/fortitoken/import-trial"
    FORTITOKEN_PROVISION = "/api/v2/monitor/user/fortitoken/provision"
    FORTITOKEN_REFRESH = "/api/v2/monitor/user/fortitoken/refresh"
    FORTITOKEN_SEND_ACTIVATION = "/api/v2/monitor/user/fortitoken/send-activation"
    FSSO = "/api/v2/monitor/user/fsso"
    FSSO_REFRESH_SERVER = "/api/v2/monitor/user/fsso/refresh-server"
    GUEST_EMAIL = "/api/v2/monitor/user/guest/email"
    GUEST_SMS = "/api/v2/monitor/user/guest/sms"
    INFO_QUERY = "/api/v2/monitor/user/info/query"
    INFO_THUMBNAIL = "/api/v2/monitor/user/info/thumbnail"
    INFO_THUMBNAIL_FILE = "/api/v2/monitor/user/info/thumbnail-file"
    LOCAL_CHANGE_PASSWORD = "/api/v2/monitor/user/local/change-password"
    PASSWORD_POLICY_CONFORM = "/api/v2/monitor/user/password-policy-conform"
    PROXY = "/api/v2/monitor/user/proxy"
    PROXY_COUNT = "/api/v2/monitor/user/proxy/count"
    QUERY_ABORT = "/api/v2/monitor/user/query/abort"
    RADIUS_GET_TEST_CONNECT = "/api/v2/monitor/user/radius/get-test-connect"
    RADIUS_TEST_CONNECT = "/api/v2/monitor/user/radius/test-connect"
    SCIM_GROUPS = "/api/v2/monitor/user/scim/groups"
    SCIM_USERS = "/api/v2/monitor/user/scim/users"
    TACACS_PLUS_TEST = "/api/v2/monitor/user/tacacs-plus/test"


class MonitorUtm(StrEnum):
    """Monitor API endpoints for utm (/api/v2/monitor/utm/*) — live state and actions."""

    ANTIVIRUS_STATS = "/api/v2/monitor/utm/antivirus/stats"
    APPLICATIONS = "/api/v2/monitor/utm/applications"
    APPLICATION_CATEGORIES = "/api/v2/monitor/utm/application-categories"
    APP_LOOKUP = "/api/v2/monitor/utm/app-lookup"
    BLACKLISTED_CERTIFICATES = "/api/v2/monitor/utm/blacklisted-certificates"
    BLACKLISTED_CERTIFICATES_STATISTICS = "/api/v2/monitor/utm/blacklisted-certificates/statistics"
    RATING_LOOKUP = "/api/v2/monitor/utm/rating-lookup"


class MonitorVideofilter(StrEnum):
    """Monitor API endpoints for videofilter (/api/v2/monitor/videofilter/*) — live state and actions."""

    FORTIGUARD_CATEGORIES = "/api/v2/monitor/videofilter/fortiguard-categories"


class MonitorVirtualWan(StrEnum):
    """Monitor API endpoints for virtual-wan (/api/v2/monitor/virtual-wan/*) — live state and actions."""

    HEALTH_CHECK = "/api/v2/monitor/virtual-wan/health-check"
    INTERFACE_LOG = "/api/v2/monitor/virtual-wan/interface-log"
    MEMBERS = "/api/v2/monitor/virtual-wan/members"
    SLADB = "/api/v2/monitor/virtual-wan/sladb"
    SLA_LOG = "/api/v2/monitor/virtual-wan/sla-log"


class MonitorVpn(StrEnum):
    """Monitor API endpoints for vpn (/api/v2/monitor/vpn/*) — live state and actions."""

    IKE_CLEAR = "/api/v2/monitor/vpn/ike/clear"
    IPSEC = "/api/v2/monitor/vpn/ipsec"
    IPSEC_CONNECTION_COUNT = "/api/v2/monitor/vpn/ipsec/connection-count"
    IPSEC_SPEED_TEST_RESULT = "/api/v2/monitor/vpn/ipsec/speed-test-result"
    IPSEC_SPEED_TEST_RUN = "/api/v2/monitor/vpn/ipsec/speed-test-run"
    IPSEC_TUNNEL_DOWN = "/api/v2/monitor/vpn/ipsec/tunnel_down"
    IPSEC_TUNNEL_RESET_STATS = "/api/v2/monitor/vpn/ipsec/tunnel_reset_stats"
    IPSEC_TUNNEL_UP = "/api/v2/monitor/vpn/ipsec/tunnel_up"
    SDN_GATEWAY = "/api/v2/monitor/vpn/sdn/gateway"
    SDN_VALIDATE_AWS_PERMISSIONS = "/api/v2/monitor/vpn/sdn/validate-aws-permissions"
    SSL = "/api/v2/monitor/vpn/ssl"
    SSL_CLEAR_TUNNEL = "/api/v2/monitor/vpn/ssl/clear_tunnel"
    SSL_DELETE = "/api/v2/monitor/vpn/ssl/delete"
    SSL_STATS = "/api/v2/monitor/vpn/ssl/stats"


class MonitorVpnCertificate(StrEnum):
    """Monitor API endpoints for vpn-certificate (/api/v2/monitor/vpn-certificate/*) — live state and actions."""

    CA_IMPORT = "/api/v2/monitor/vpn-certificate/ca/import"
    CERT_NAME_AVAILABLE = "/api/v2/monitor/vpn-certificate/cert-name-available"
    CRL_IMPORT = "/api/v2/monitor/vpn-certificate/crl/import"
    CSR_GENERATE = "/api/v2/monitor/vpn-certificate/csr/generate"
    LOCAL_CREATE = "/api/v2/monitor/vpn-certificate/local/create"
    LOCAL_IMPORT = "/api/v2/monitor/vpn-certificate/local/import"
    REMOTE_IMPORT = "/api/v2/monitor/vpn-certificate/remote/import"


class MonitorWanopt(StrEnum):
    """Monitor API endpoints for wanopt (/api/v2/monitor/wanopt/*) — live state and actions."""

    HISTORY = "/api/v2/monitor/wanopt/history"
    HISTORY_RESET = "/api/v2/monitor/wanopt/history/reset"
    PEER_STATS = "/api/v2/monitor/wanopt/peer_stats"
    PEER_STATS_RESET = "/api/v2/monitor/wanopt/peer_stats/reset"
    WEBCACHE = "/api/v2/monitor/wanopt/webcache"
    WEBCACHE_RESET = "/api/v2/monitor/wanopt/webcache/reset"


class MonitorWebUi(StrEnum):
    """Monitor API endpoints for web-ui (/api/v2/monitor/web-ui/*) — live state and actions."""

    CUSTOM_LANGUAGE_CREATE = "/api/v2/monitor/web-ui/custom-language/create"
    CUSTOM_LANGUAGE_DOWNLOAD = "/api/v2/monitor/web-ui/custom-language/download"
    CUSTOM_LANGUAGE_UPDATE = "/api/v2/monitor/web-ui/custom-language/update"


class MonitorWebcache(StrEnum):
    """Monitor API endpoints for webcache (/api/v2/monitor/webcache/*) — live state and actions."""

    STATS = "/api/v2/monitor/webcache/stats"
    STATS_RESET = "/api/v2/monitor/webcache/stats/reset"


class MonitorWebfilter(StrEnum):
    """Monitor API endpoints for webfilter (/api/v2/monitor/webfilter/*) — live state and actions."""

    CATEGORY_QUOTA = "/api/v2/monitor/webfilter/category-quota"
    CATEGORY_QUOTA_RESET = "/api/v2/monitor/webfilter/category-quota/reset"
    FORTIGUARD_CATEGORIES = "/api/v2/monitor/webfilter/fortiguard-categories"
    MALICIOUS_URLS = "/api/v2/monitor/webfilter/malicious-urls"
    MALICIOUS_URLS_STAT = "/api/v2/monitor/webfilter/malicious-urls/stat"
    OVERRIDE = "/api/v2/monitor/webfilter/override"
    OVERRIDE_DELETE = "/api/v2/monitor/webfilter/override/delete"
    TRUSTED_URLS = "/api/v2/monitor/webfilter/trusted-urls"


class MonitorWebproxy(StrEnum):
    """Monitor API endpoints for webproxy (/api/v2/monitor/webproxy/*) — live state and actions."""

    PACFILE_DOWNLOAD = "/api/v2/monitor/webproxy/pacfile/download"
    PACFILE_UPLOAD = "/api/v2/monitor/webproxy/pacfile/upload"


class MonitorWifi(StrEnum):
    """Monitor API endpoints for wifi (/api/v2/monitor/wifi/*) — live state and actions."""

    AP_CHANNELS = "/api/v2/monitor/wifi/ap_channels"
    AP_NAMES = "/api/v2/monitor/wifi/ap-names"
    AP_PROFILE_CREATE_DEFAULT = "/api/v2/monitor/wifi/ap-profile/create-default"
    AP_STATUS = "/api/v2/monitor/wifi/ap_status"
    CLIENT = "/api/v2/monitor/wifi/client"
    CLIENT_DISASSOCIATE = "/api/v2/monitor/wifi/client/disassociate"
    EUCLID = "/api/v2/monitor/wifi/euclid"
    EUCLID_RESET = "/api/v2/monitor/wifi/euclid/reset"
    FIRMWARE = "/api/v2/monitor/wifi/firmware"
    FIRMWARE_DOWNLOAD = "/api/v2/monitor/wifi/firmware/download"
    FIRMWARE_PUSH = "/api/v2/monitor/wifi/firmware/push"
    FIRMWARE_UPLOAD = "/api/v2/monitor/wifi/firmware/upload"
    INTERFERING_AP = "/api/v2/monitor/wifi/interfering_ap"
    MANAGED_AP = "/api/v2/monitor/wifi/managed_ap"
    MANAGED_AP_LED_BLINK = "/api/v2/monitor/wifi/managed_ap/led-blink"
    MANAGED_AP_RESTART = "/api/v2/monitor/wifi/managed_ap/restart"
    MANAGED_AP_SET_STATUS = "/api/v2/monitor/wifi/managed_ap/set_status"
    MATCHED_DEVICES = "/api/v2/monitor/wifi/matched-devices"
    META = "/api/v2/monitor/wifi/meta"
    NAC_DEVICE_STATS = "/api/v2/monitor/wifi/nac-device/stats"
    NETWORK_CONNECT = "/api/v2/monitor/wifi/network/connect"
    NETWORK_LIST = "/api/v2/monitor/wifi/network/list"
    NETWORK_SCAN = "/api/v2/monitor/wifi/network/scan"
    NETWORK_STATUS = "/api/v2/monitor/wifi/network/status"
    REGION_IMAGE = "/api/v2/monitor/wifi/region-image"
    REGION_IMAGE_UPLOAD = "/api/v2/monitor/wifi/region-image/upload"
    ROGUE_AP = "/api/v2/monitor/wifi/rogue_ap"
    ROGUE_AP_CLEAR_ALL = "/api/v2/monitor/wifi/rogue_ap/clear_all"
    ROGUE_AP_SET_STATUS = "/api/v2/monitor/wifi/rogue_ap/set_status"
    SPECTRUM = "/api/v2/monitor/wifi/spectrum"
    SPECTRUM_KEEP_ALIVE = "/api/v2/monitor/wifi/spectrum/keep-alive"
    SPECTRUM_START = "/api/v2/monitor/wifi/spectrum/start"
    SPECTRUM_STOP = "/api/v2/monitor/wifi/spectrum/stop"
    SSID_GENERATE_KEYS = "/api/v2/monitor/wifi/ssid/generate-keys"
    STATION_CAPABILITY = "/api/v2/monitor/wifi/station-capability"
    STATISTICS = "/api/v2/monitor/wifi/statistics"
    UNASSOCIATED_DEVICES = "/api/v2/monitor/wifi/unassociated-devices"
    VLAN_PROBE = "/api/v2/monitor/wifi/vlan-probe"
    VLAN_PROBE_START = "/api/v2/monitor/wifi/vlan-probe/start"
    VLAN_PROBE_STOP = "/api/v2/monitor/wifi/vlan-probe/stop"


class ServiceLdap(StrEnum):
    """Service API endpoints for ldap (/api/v2/service/ldap/*)."""

    QUERY = "/api/v2/service/ldap/query"


class ServiceSecurityRating(StrEnum):
    """Service API endpoints for security-rating (/api/v2/service/security-rating/*)."""

    INSIGHT_DETAILS = "/api/v2/service/security-rating/insight-details"
    RECOMMENDATIONS = "/api/v2/service/security-rating/recommendations"
    REPORT = "/api/v2/service/security-rating/report"


class ServiceSniffer(StrEnum):
    """Service API endpoints for sniffer (/api/v2/service/sniffer/*)."""

    DELETE = "/api/v2/service/sniffer/delete"
    DOWNLOAD = "/api/v2/service/sniffer/download"
    LIST = "/api/v2/service/sniffer/list"
    META = "/api/v2/service/sniffer/meta"
    START = "/api/v2/service/sniffer/start"
    STOP = "/api/v2/service/sniffer/stop"


class ServiceSystem(StrEnum):
    """Service API endpoints for system (/api/v2/service/system/*)."""

    FABRIC_ADMIN_LOCKOUT_EXISTS_ON_FIRMWARE_UPDATE = (
        "/api/v2/service/system/fabric-admin-lockout-exists-on-firmware-update"
    )
    FABRIC_TIME_IN_SYNC = "/api/v2/service/system/fabric-time-in-sync"
    PSIRT_VULNERABILITIES = "/api/v2/service/system/psirt-vulnerabilities"


class ServiceTopology(StrEnum):
    """Service API endpoints for topology (/api/v2/service/topology/*)."""

    REPORT = "/api/v2/service/topology/report"


__all__ = [
    "CmdbAlertemail",
    "CmdbAntivirus",
    "CmdbApplication",
    "CmdbAuthentication",
    "CmdbAutomation",
    "CmdbCasb",
    "CmdbCertificate",
    "CmdbDiameterFilter",
    "CmdbDlp",
    "CmdbDnsfilter",
    "CmdbDpdk",
    "CmdbEmailfilter",
    "CmdbEndpointControl",
    "CmdbExtender",
    "CmdbExtensionController",
    "CmdbFileFilter",
    "CmdbFirewall",
    "CmdbFirewallIpmacbinding",
    "CmdbFirewallIprope",
    "CmdbFirewallIpropeAppctrl",
    "CmdbFirewallSchedule",
    "CmdbFirewallService",
    "CmdbFirewallShaper",
    "CmdbFirewallSsh",
    "CmdbFirewallSsl",
    "CmdbFirewallWildcardFqdn",
    "CmdbFtpProxy",
    "CmdbGuiNotifications",
    "CmdbHardware",
    "CmdbIcap",
    "CmdbIps",
    "CmdbIpsec",
    "CmdbL2vpnEvpn",
    "CmdbLog",
    "CmdbLogDisk",
    "CmdbLogFortianalyzer",
    "CmdbLogFortianalyzer2",
    "CmdbLogFortianalyzer3",
    "CmdbLogFortianalyzerCloud",
    "CmdbLogFortiguard",
    "CmdbLogMemory",
    "CmdbLogNullDevice",
    "CmdbLogSyslogd",
    "CmdbLogSyslogd2",
    "CmdbLogSyslogd3",
    "CmdbLogSyslogd4",
    "CmdbLogTacacsAccounting",
    "CmdbLogTacacsAccounting2",
    "CmdbLogTacacsAccounting3",
    "CmdbLogWebtrends",
    "CmdbMgmtData",
    "CmdbNsxt",
    "CmdbOaas",
    "CmdbReport",
    "CmdbReportSql",
    "CmdbRouter",
    "CmdbRouterInfo",
    "CmdbRule",
    "CmdbSctpFilter",
    "CmdbSshFilter",
    "CmdbSwitchController",
    "CmdbSwitchControllerAcl",
    "CmdbSwitchControllerAutoConfig",
    "CmdbSwitchControllerInitialConfig",
    "CmdbSwitchControllerPtp",
    "CmdbSwitchControllerQos",
    "CmdbSwitchControllerSecurityPolicy",
    "CmdbSystem",
    "CmdbSystemAutoUpdate",
    "CmdbSystemAutoupdate",
    "CmdbSystemChecksum",
    "CmdbSystemDhcp",
    "CmdbSystemDhcp6",
    "CmdbSystemInfoAdmin",
    "CmdbSystemIpConflict",
    "CmdbSystemLldp",
    "CmdbSystemPerformance",
    "CmdbSystemPerformanceFirewall",
    "CmdbSystemReplacemsg",
    "CmdbSystemSecurityRating",
    "CmdbSystemSessionHelperInfo",
    "CmdbSystemSessionInfo",
    "CmdbSystemSnmp",
    "CmdbSystemSourceIp",
    "CmdbUser",
    "CmdbVideofilter",
    "CmdbVirtualPatch",
    "CmdbVoip",
    "CmdbVpn",
    "CmdbVpnCertificate",
    "CmdbVpnIke",
    "CmdbVpnIpsec",
    "CmdbVpnIpsecStats",
    "CmdbVpnIpsecTunnel",
    "CmdbVpnSsl",
    "CmdbVpnSslWeb",
    "CmdbVpnStatus",
    "CmdbVpnStatusSsl",
    "CmdbWaf",
    "CmdbWanopt",
    "CmdbWebProxy",
    "CmdbWebfilter",
    "CmdbWirelessController",
    "CmdbWirelessControllerHotspot20",
    "CmdbZtna",
    "LogSearch",
    "LogSource",
    "MonitorApp",
    "MonitorAzure",
    "MonitorEndpointControl",
    "MonitorExtenderController",
    "MonitorExtensionController",
    "MonitorFirewall",
    "MonitorFirmware",
    "MonitorFortiguard",
    "MonitorFortiview",
    "MonitorGeoip",
    "MonitorIps",
    "MonitorKeyringList",
    "MonitorLicense",
    "MonitorLog",
    "MonitorNetwork",
    "MonitorRegistration",
    "MonitorRouter",
    "MonitorSdwan",
    "MonitorSwitchController",
    "MonitorSystem",
    "MonitorUser",
    "MonitorUtm",
    "MonitorVideofilter",
    "MonitorVirtualWan",
    "MonitorVpn",
    "MonitorVpnCertificate",
    "MonitorWanopt",
    "MonitorWebUi",
    "MonitorWebcache",
    "MonitorWebfilter",
    "MonitorWebproxy",
    "MonitorWifi",
    "ServiceLdap",
    "ServiceSecurityRating",
    "ServiceSniffer",
    "ServiceSystem",
    "ServiceTopology",
]
