# SmartBranch 360 — Requirements Checklist

> Track every required component before opening Packet Tracer.
> Check off each item only after it is fully built and verified.
> Legend: [x] = Done | [~] = Config script ready, needs PT verification | [ ] = Not started

---

## Hardware / Topology

- [~] 1 Router         ← r1_config.txt ready
- [~] 2 Switches       ← sw1_config.txt + sw2_config.txt ready
- [ ] 1 Wireless AP    ← Place in Packet Tracer
- [ ] 1 Server         ← Place in Packet Tracer
- [ ] Internet / Cloud ← Place in Packet Tracer
- [ ] 8+ Endpoints     ← Place in Packet Tracer

---

## VLANs

- [x] Employee VLAN    ← VLAN 10 — 10.10.10.0/24
- [x] Guest VLAN       ← VLAN 20 — 10.10.20.0/24
- [x] Server VLAN      ← VLAN 30 — 10.10.30.0/24
- [x] Management VLAN  ← VLAN 99 — 10.10.99.0/24

---

## Services

- [~] DHCP             ← Configured in r1_config.txt
- [ ] DNS              ← Configure on SRV1 in Packet Tracer
- [~] NAT              ← Configured in r1_config.txt
- [~] Inter-VLAN routing ← Router-on-a-Stick in r1_config.txt

---

## Security

- [~] Guest cannot access Server VLAN     ← ACL GUEST_BLOCK in r1_config.txt
- [~] Guest cannot access Management VLAN ← ACL GUEST_BLOCK in r1_config.txt
- [~] Only Management VLAN can SSH        ← SSH_MGMT_ONLY ACL in all configs

---

## Deliverables

- [x] 5 fault scenarios documented  ← fault-cards/ folder complete
- [x] Python checker script         ← python-checker/checker.py (25/25 checks pass)
- [x] Design document               ← design.md + vlan_design.md + device_vlan_map.md
- [x] Requirements YAML             ← python-checker/network.yaml
- [ ] Demo video (5–10 min)         ← Record after Packet Tracer build
