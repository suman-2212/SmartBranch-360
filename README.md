# SmartBranch 360

> **PROJECT 1 | NETWORKING + PACKET TRACER + PYTHON**
> Build a secure branch office network and prove it works.

---

## 📋 Project Summary

SmartBranch 360 is a branch office network project built in **Cisco Packet Tracer** with a **Python configuration validator**.

The network uses VLAN segmentation, ACL-based security, NAT, DHCP, DNS, and SSH management — all verified through a custom Python checker.

---

## 🏗️ Network Design

### Topology
```
                     [INTERNET / CLOUD]
                            │
                         [ROUTER R1]
                      (NAT + Router-on-a-Stick)
                            │ TRUNK
                         [SW1]
                      /    │    \
                   /       │       \
                [SW2]    [SRV1]  [MGMT-PC]
              /      \   VLAN 30   VLAN 99
         EMPs        AP1
       VLAN 10      VLAN 20
                    (Guest Wi-Fi)
```

### VLAN / IP Plan

| VLAN | Name       | Subnet          | Gateway      | DHCP |
|------|------------|-----------------|--------------|------|
| 10   | Employee   | 10.10.10.0/24   | 10.10.10.1   | ✅   |
| 20   | Guest      | 10.10.20.0/24   | 10.10.20.1   | ✅   |
| 30   | Server     | 10.10.30.0/24   | 10.10.30.1   | ❌ Static |
| 99   | Management | 10.10.99.0/24   | 10.10.99.1   | ❌ Static |

---

## 📁 Project Structure

```
SmartBranch360/
├── README.md                        ← This file
├── requirements.md                  ← Master checklist
├── design.md                        ← Topology + network design
├── vlan_design.md                   ← VLAN/IP/DHCP plan
├── device_vlan_map.md               ← Device-to-VLAN assignments
├── BEGINNER_GUIDE.md                ← Step-by-step build guide
│
├── configs/
│   ├── r1_config.txt                ← Router CLI config (paste into PT)
│   ├── sw1_config.txt               ← SW1 CLI config
│   └── sw2_config.txt               ← SW2 CLI config
│
├── fault-cards/
│   ├── fault-01-wrong-gateway.md
│   ├── fault-02-missing-vlan-trunk.md
│   ├── fault-03-dhcp-failure.md
│   ├── fault-04-acl-blocks-dns.md
│   └── fault-05-nat-issue.md
│
├── python-checker/
│   ├── checker.py                   ← Main validation script
│   ├── network.yaml                 ← Site requirements blueprint
│   ├── requirements.txt             ← Python dependencies
│   └── sample_report.txt           ← Auto-generated report
│
└── packet-tracer/
    └── SmartBranch360.pkt          ← Packet Tracer file (after build)
```

---

## 🔒 Security Rules

| Rule | From | To | Action |
|------|------|----|--------|
| 1 | Guest VLAN 20 | Server VLAN 30 | **DENY** |
| 2 | Guest VLAN 20 | Management VLAN 99 | **DENY** |
| 3 | Non-Management | SSH on R1/SW1/SW2 | **DENY** |
| 4 | Management VLAN 99 | SSH on all devices | **PERMIT** |
| 5 | All VLANs | Internet (NAT) | PERMIT |

---

## 🐍 Python Checker

Validates the network configuration against `network.yaml`:

```bash
cd python-checker
pip install -r requirements.txt
python checker.py
```

**Sample output:**
```
============================================================
  SmartBranch 360 — Network Validation Report
  Checked : 2026-08-18 10:04
============================================================
  [PASS] VLAN 10 (Employee) defined
  [PASS] VLAN 20 (Guest) defined
  [PASS] VLAN 30 (Server) defined
  [PASS] VLAN 99 (Management) defined
  [PASS] SSH restricted to VLAN 99 (Management) only
  [PASS] Guest VLAN 20 → VLAN 30 (Server) is BLOCKED ✓
  ...
  Summary: 25 checks | 25 passed | 0 failed
  ✓ All checks passed. Network looks good!
```

---

## 🔧 5 Fault Scenarios

| # | Fault | Symptom | Fix |
|---|-------|---------|-----|
| 1 | Wrong gateway | PC can't reach other networks | Correct gateway IP |
| 2 | VLAN missing on trunk | Guest gets no DHCP | Add VLAN 20 to trunk |
| 3 | DHCP pool misconfigured | PCs get 169.254.x.x | Fix excluded range |
| 4 | ACL blocks DNS | Names don't resolve | Remove bad ACL rule |
| 5 | NAT broken | No internet access | Add `ip nat outside` |

---

## ✅ Pass Conditions (Grading Criteria)

| Check | Requirement |
|-------|-------------|
| Employee traffic | Gets DHCP, reaches server and internet |
| Guest isolation | Reaches internet but NOT server or management |
| Secure management | Only MGMT-PC can SSH to devices |
| Troubleshooting | Each fault diagnosed with evidence and fixed |
| Automation | Python tool produces readable validation output |

---

## 🛠️ Tools Used

- **Cisco Packet Tracer** — Network simulation
- **Python 3** — Configuration validator
- **PyYAML** — YAML parsing
- **Cisco IOS** — Router/Switch operating system

---

*SmartBranch 360 — Networking Essentials Project*
