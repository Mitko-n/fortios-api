"""Quickstart example: list FortiGate firewall policies (rules), addresses, and address groups."""

from utils_api import find_credentials_file, print_data

from fortios_api import CmdbFirewall, FortiGateClient

CONFIG_PATH = find_credentials_file(start_dir=__file__)


def main() -> None:
    with FortiGateClient(config_path=CONFIG_PATH) as client:
        # 1. Verify connectivity
        status = client.test_connection()
        print_data(
            {"version": status.get("version"), "serial": status.get("serial")},
            title="Connected to FortiGate",
        )

        # 2. List firewall policies (rules)
        policies_resp = client.get(CmdbFirewall.POLICY)
        policies = policies_resp.get("results", [])
        print_data(
            policies,
            title=f"\nFirewall Policies ({len(policies)}):",
            include=["policyid", "name", "action", "status"],
            numbering=True,
        )

        # 3. List firewall addresses
        addresses_resp = client.get(CmdbFirewall.ADDRESS)
        addresses = addresses_resp.get("results", [])
        print_data(
            addresses,
            title=f"\nFirewall Addresses ({len(addresses)}):",
            include=["name", "type", "subnet", "fqdn"],
            numbering=True,
        )

        # 4. List firewall address groups
        groups_resp = client.get(CmdbFirewall.ADDRGRP)
        groups = groups_resp.get("results", [])
        print_data(
            groups,
            title=f"\nFirewall Address Groups ({len(groups)}):",
            include=["name", "member"],
            numbering=True,
        )


if __name__ == "__main__":
    main()
