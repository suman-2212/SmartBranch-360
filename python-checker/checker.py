#!/usr/bin/env python3
"""
SmartBranch 360 — Network Configuration Checker
================================================
Reads network.yaml and/or Cisco show-command outputs,
detects likely configuration problems, and prints a
clear, readable validation report.

Usage:
    python checker.py                        # Check YAML only
    python checker.py --show show_output.txt # Check YAML + show outputs
    python checker.py --help
"""

import yaml
import sys
import os
import ipaddress
import re
from datetime import datetime

# Force UTF-8 output on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


# ─────────────────────────────────────────────
# Colour helpers (works in Windows + Linux)
# ─────────────────────────────────────────────
class C:
    GREEN  = "\033[92m"
    RED    = "\033[91m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    BOLD   = "\033[1m"
    RESET  = "\033[0m"

def ok(msg):    print(f"  {C.GREEN}[PASS]{C.RESET} {msg}")
def fail(msg):  print(f"  {C.RED}[FAIL]{C.RESET} {msg}")
def warn(msg):  print(f"  {C.YELLOW}[WARN]{C.RESET} {msg}")
def info(msg):  print(f"  {C.CYAN}[INFO]{C.RESET} {msg}")


# ─────────────────────────────────────────────
# Report tracker
# ─────────────────────────────────────────────
class Report:
    def __init__(self):
        self.passes  = 0
        self.failures = 0
        self.warnings = 0
        self.findings = []

    def record_pass(self, msg):
        self.passes += 1
        ok(msg)

    def record_fail(self, msg, symptom="", fix=""):
        self.failures += 1
        fail(msg)
        if symptom:
            print(f"           {C.YELLOW}Symptom{C.RESET} : {symptom}")
        if fix:
            print(f"           {C.CYAN}Fix    {C.RESET} : {fix}")
        self.findings.append({
            "type": "FAIL",
            "message": msg,
            "symptom": symptom,
            "fix": fix
        })

    def record_warn(self, msg):
        self.warnings += 1
        warn(msg)
        self.findings.append({"type": "WARN", "message": msg})

    def summary(self):
        print()
        print("=" * 60)
        total = self.passes + self.failures + self.warnings
        print(f"  {C.BOLD}Summary{C.RESET}: {total} checks | "
              f"{C.GREEN}{self.passes} passed{C.RESET} | "
              f"{C.RED}{self.failures} failed{C.RESET} | "
              f"{C.YELLOW}{self.warnings} warnings{C.RESET}")
        print("=" * 60)
        if self.failures == 0:
            print(f"\n  {C.GREEN}{C.BOLD}✓ All checks passed. Network looks good!{C.RESET}")
        else:
            print(f"\n  {C.RED}{C.BOLD}✗ {self.failures} issue(s) found. Fix them before demo.{C.RESET}")
        print()


# ─────────────────────────────────────────────
# YAML Loader
# ─────────────────────────────────────────────
def load_yaml(path: str) -> dict:
    if not os.path.exists(path):
        print(f"\n{C.RED}ERROR: Cannot find {path}{C.RESET}")
        sys.exit(1)
    with open(path, "r") as f:
        return yaml.safe_load(f)


# ─────────────────────────────────────────────
# CHECKER 1 — VLAN Validation
# ─────────────────────────────────────────────
def check_vlans(data: dict, report: Report):
    print(f"\n{C.BOLD}── VLAN Checks ──────────────────────────────────────{C.RESET}")

    required_vlans = {10: "Employee", 20: "Guest", 30: "Server", 99: "Management"}
    vlans = {v["id"]: v for v in data.get("vlans", [])}

    for vlan_id, vlan_name in required_vlans.items():
        if vlan_id in vlans:
            report.record_pass(f"VLAN {vlan_id} ({vlan_name}) defined")
        else:
            report.record_fail(
                f"VLAN {vlan_id} ({vlan_name}) is MISSING",
                symptom=f"{vlan_name} devices will have no logical network",
                fix=f"Add VLAN {vlan_id} to network.yaml and to all switches"
            )

    # Check for unexpected/undefined VLANs
    for vlan_id, vlan in vlans.items():
        if vlan_id not in required_vlans:
            report.record_warn(f"Unexpected VLAN {vlan_id} ({vlan.get('name','?')}) — verify this is intentional")


# ─────────────────────────────────────────────
# CHECKER 2 — IP / Subnet Validation
# ─────────────────────────────────────────────
def check_ip_plan(data: dict, report: Report):
    print(f"\n{C.BOLD}── IP / Subnet Checks ───────────────────────────────{C.RESET}")

    vlans = data.get("vlans", [])
    seen_subnets = []

    for vlan in vlans:
        vlan_id   = vlan.get("id")
        vlan_name = vlan.get("name", "?")
        subnet    = vlan.get("subnet", "")
        gateway   = vlan.get("gateway", "")

        # Validate subnet format
        try:
            network = ipaddress.IPv4Network(subnet, strict=False)
        except ValueError:
            report.record_fail(
                f"VLAN {vlan_id} ({vlan_name}) has invalid subnet: '{subnet}'",
                symptom="Routing will fail for this VLAN",
                fix="Use CIDR notation e.g. 10.10.10.0/24"
            )
            continue

        report.record_pass(f"VLAN {vlan_id} ({vlan_name}) subnet {subnet} is valid")

        # Check for subnet overlaps
        for seen in seen_subnets:
            if network.overlaps(seen):
                report.record_fail(
                    f"VLAN {vlan_id} subnet {subnet} OVERLAPS with {seen}",
                    symptom="Routing ambiguity — packets may be misrouted",
                    fix="Assign a unique, non-overlapping subnet to each VLAN"
                )
        seen_subnets.append(network)

        # Validate gateway is in the subnet
        try:
            gw = ipaddress.IPv4Address(gateway)
            if gw not in network:
                report.record_fail(
                    f"VLAN {vlan_id} gateway {gateway} is NOT in subnet {subnet}",
                    symptom="Devices cannot route traffic — unreachable gateway",
                    fix=f"Set gateway to an address within {subnet} e.g. {list(network.hosts())[0]}"
                )
            else:
                report.record_pass(f"VLAN {vlan_id} gateway {gateway} is within {subnet}")
        except ValueError:
            report.record_fail(
                f"VLAN {vlan_id} has invalid gateway: '{gateway}'",
                symptom="No default gateway — devices cannot route off-subnet",
                fix="Provide a valid IPv4 gateway address"
            )


# ─────────────────────────────────────────────
# CHECKER 3 — DHCP Validation
# ─────────────────────────────────────────────
def check_dhcp(data: dict, report: Report):
    print(f"\n{C.BOLD}── DHCP Checks ──────────────────────────────────────{C.RESET}")

    dhcp_required = {10: "Employee", 20: "Guest"}
    dhcp_static   = {30: "Server", 99: "Management"}

    vlans = {v["id"]: v for v in data.get("vlans", [])}

    for vlan_id, vlan_name in dhcp_required.items():
        vlan = vlans.get(vlan_id)
        if not vlan:
            continue
        if vlan.get("dhcp"):
            start = vlan.get("dhcp_range_start", "")
            end   = vlan.get("dhcp_range_end", "")
            if start and end:
                try:
                    s = ipaddress.IPv4Address(start)
                    e = ipaddress.IPv4Address(end)
                    net = ipaddress.IPv4Network(vlan["subnet"], strict=False)
                    if s not in net or e not in net:
                        report.record_fail(
                            f"VLAN {vlan_id} DHCP range {start}–{end} outside subnet {vlan['subnet']}",
                            symptom="DHCP will assign addresses that don't match the subnet",
                            fix="Ensure DHCP range is within the VLAN subnet"
                        )
                    elif int(e) - int(s) < 10:
                        report.record_warn(
                            f"VLAN {vlan_id} DHCP pool has fewer than 10 addresses ({start}–{end})"
                        )
                    else:
                        report.record_pass(
                            f"VLAN {vlan_id} ({vlan_name}) DHCP range {start} – {end} is valid"
                        )
                except ValueError:
                    report.record_fail(
                        f"VLAN {vlan_id} DHCP range has invalid IP addresses",
                        fix="Use valid IPv4 addresses for dhcp_range_start and dhcp_range_end"
                    )
            else:
                report.record_warn(f"VLAN {vlan_id} ({vlan_name}) DHCP is enabled but range not specified in YAML")
        else:
            report.record_fail(
                f"VLAN {vlan_id} ({vlan_name}) should have DHCP enabled but dhcp: false",
                symptom=f"{vlan_name} PCs will not receive IP addresses automatically",
                fix=f"Set dhcp: true for VLAN {vlan_id} and configure a DHCP pool on R1"
            )

    for vlan_id, vlan_name in dhcp_static.items():
        vlan = vlans.get(vlan_id)
        if not vlan:
            continue
        if not vlan.get("dhcp"):
            report.record_pass(f"VLAN {vlan_id} ({vlan_name}) correctly uses static IPs (no DHCP)")
        else:
            report.record_warn(
                f"VLAN {vlan_id} ({vlan_name}) has DHCP enabled — static IPs are recommended for {vlan_name}"
            )


# ─────────────────────────────────────────────
# CHECKER 4 — Security Rules Validation
# ─────────────────────────────────────────────
def check_security(data: dict, report: Report):
    print(f"\n{C.BOLD}── Security Checks ──────────────────────────────────{C.RESET}")

    security = data.get("security", {})

    # SSH management VLAN check
    ssh_vlan = security.get("ssh_allowed_vlan")
    if ssh_vlan == 99:
        report.record_pass("SSH restricted to VLAN 99 (Management) only")
    elif ssh_vlan:
        report.record_fail(
            f"SSH allowed from VLAN {ssh_vlan} — should be VLAN 99 (Management)",
            symptom="Unauthorized VLANs may SSH into network devices",
            fix="Set ssh_allowed_vlan: 99 and apply VTY access-class SSH_MGMT_ONLY"
        )
    else:
        report.record_fail(
            "SSH management VLAN not defined in network.yaml",
            symptom="SSH access may be unrestricted",
            fix="Add ssh_allowed_vlan: 99 under security section"
        )

    # Guest block check
    blocked = security.get("guest_blocked_vlans", [])
    for target_vlan, name in [(30, "Server"), (99, "Management")]:
        if target_vlan in blocked:
            report.record_pass(f"Guest VLAN 20 → VLAN {target_vlan} ({name}) is BLOCKED ✓")
        else:
            report.record_fail(
                f"Guest VLAN 20 → VLAN {target_vlan} ({name}) is NOT blocked",
                symptom=f"Guest PCs can reach the {name} — security violation",
                fix=f"Add {target_vlan} to guest_blocked_vlans and configure ACL GUEST_BLOCK on R1 G0/0.20"
            )

    # ACL placement check
    acl_iface = security.get("acl_interface", "")
    acl_dir   = security.get("acl_direction", "")
    if acl_iface and acl_dir == "in":
        report.record_pass(f"Guest ACL applied inbound on {acl_iface} (correct direction)")
    else:
        report.record_warn(
            "ACL interface/direction not fully specified in YAML — verify GUEST_BLOCK is applied inbound on G0/0.20"
        )


# ─────────────────────────────────────────────
# CHECKER 5 — NAT Validation
# ─────────────────────────────────────────────
def check_nat(data: dict, report: Report):
    print(f"\n{C.BOLD}── NAT Checks ────────────────────────────────────────{C.RESET}")

    nat = data.get("nat", {})
    outside_iface = nat.get("outside_interface", "")
    inside_vlans  = nat.get("inside_vlans", [])

    if outside_iface:
        report.record_pass(f"NAT outside interface defined: {outside_iface}")
    else:
        report.record_fail(
            "NAT outside interface not defined in network.yaml",
            symptom="All VLANs will lose internet connectivity",
            fix="Add outside_interface: G0/1 under nat section and run: ip nat outside on G0/1"
        )

    required_inside = [10, 20, 30, 99]
    for vlan_id in required_inside:
        if vlan_id in inside_vlans:
            report.record_pass(f"VLAN {vlan_id} included in NAT inside list")
        else:
            report.record_warn(f"VLAN {vlan_id} not listed in nat.inside_vlans — verify ip nat inside on G0/0.{vlan_id}")


# ─────────────────────────────────────────────
# CHECKER 6 — Show Output Analysis (optional)
# ─────────────────────────────────────────────
def check_show_output(show_text: str, data: dict, report: Report):
    print(f"\n{C.BOLD}── Show Output Analysis ─────────────────────────────{C.RESET}")

    required_vlans = [10, 20, 30, 99]
    vlans_in_config = data.get("vlans", [])
    vlan_ids = [v["id"] for v in vlans_in_config]

    # Check trunk output for missing VLANs
    trunk_section = False
    trunk_vlans_found = set()
    for line in show_text.splitlines():
        if "allowed on trunk" in line.lower():
            trunk_section = True
            continue
        if trunk_section and re.search(r'\d', line):
            # Extract VLAN IDs from trunk line
            found = re.findall(r'\b(\d+)\b', line)
            trunk_vlans_found.update(int(v) for v in found if int(v) < 4096)
            trunk_section = False

    for vlan_id in required_vlans:
        if trunk_vlans_found and vlan_id not in trunk_vlans_found:
            report.record_fail(
                f"VLAN {vlan_id} missing from trunk allowed list (from show output)",
                symptom=f"VLAN {vlan_id} devices have no connectivity",
                fix=f"switchport trunk allowed vlan add {vlan_id}"
            )
        elif trunk_vlans_found:
            report.record_pass(f"VLAN {vlan_id} present in trunk (from show output)")

    # Check for NAT outside missing
    if "ip nat outside" not in show_text and "nat outside" in show_text.lower():
        report.record_warn("NAT outside may not be configured on WAN interface — check 'show run int G0/1'")
    elif "ip nat outside" in show_text:
        report.record_pass("NAT outside found in show output")
    else:
        info("No trunk/NAT show output detected — run with full 'show interfaces trunk' output for deeper analysis")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
def main():
    yaml_path = "network.yaml"
    show_path = None

    # Simple argument parsing
    if "--show" in sys.argv:
        idx = sys.argv.index("--show")
        if idx + 1 < len(sys.argv):
            show_path = sys.argv[idx + 1]

    if "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)

    # Header
    print()
    print("=" * 60)
    print(f"  {C.BOLD}{C.CYAN}SmartBranch 360 — Network Validation Report{C.RESET}")
    print(f"  Checked : {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"  Source  : {yaml_path}")
    print("=" * 60)

    # Load config
    data   = load_yaml(yaml_path)
    report = Report()

    info(f"Site: {data.get('site', 'Unknown')}")

    # Run all checkers
    check_vlans(data, report)
    check_ip_plan(data, report)
    check_dhcp(data, report)
    check_security(data, report)
    check_nat(data, report)

    # Optional: show output analysis
    if show_path:
        if os.path.exists(show_path):
            with open(show_path, "r") as f:
                show_text = f.read()
            check_show_output(show_text, data, report)
        else:
            warn(f"Show output file not found: {show_path}")

    # Final summary
    report.summary()

    # Save report to file
    report_path = "sample_report.txt"
    with open(report_path, "w") as f:
        f.write(f"SmartBranch 360 Validation Report\n")
        f.write(f"Generated: {datetime.now()}\n")
        f.write(f"Site: {data.get('site', 'Unknown')}\n\n")
        f.write(f"Passes  : {report.passes}\n")
        f.write(f"Failures: {report.failures}\n")
        f.write(f"Warnings: {report.warnings}\n\n")
        for finding in report.findings:
            f.write(f"[{finding['type']}] {finding['message']}\n")
            if finding.get('symptom'):
                f.write(f"  Symptom: {finding['symptom']}\n")
            if finding.get('fix'):
                f.write(f"  Fix    : {finding['fix']}\n")
            f.write("\n")

    print(f"  Report saved to: {report_path}\n")


if __name__ == "__main__":
    main()
