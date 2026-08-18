# SmartBranch 360 — Device to VLAN Mapping
# Phase 5: Decide which devices belong to which VLAN

---

## 5.1 VLAN Membership Map

```
VLAN 10 — EMPLOYEE
├── EMP-PC1   (SW2 Fa0/1)
├── EMP-PC2   (SW2 Fa0/2)
├── EMP-PC3   (SW2 Fa0/3)
└── EMP-PC4   (SW2 Fa0/4)

VLAN 20 — GUEST
├── AP1       (SW2 Fa0/5)  ← Access Point
├── GST-PC1   (Wi-Fi via AP1)
└── GST-PC2   (Wi-Fi via AP1)

VLAN 30 — SERVER
└── SRV1      (SW1 Fa0/10) ← Static IP: 10.10.30.10

VLAN 99 — MANAGEMENT
├── MGMT-PC   (SW1 Fa0/11) ← Static IP: 10.10.99.10
├── SW1 SVI   (10.10.99.2)
└── SW2 SVI   (10.10.99.3)

ROUTER (R1) — Acts as gateway for ALL VLANs via sub-interfaces
├── G0/0.10 → 10.10.10.1  (Employee gateway)
├── G0/0.20 → 10.10.20.1  (Guest gateway)
├── G0/0.30 → 10.10.30.1  (Server gateway)
├── G0/0.99 → 10.10.99.1  (Management gateway)
└── G0/1    → WAN/NAT outside
```

---

## 5.2 Endpoint Count Verification

| VLAN | VLAN Name  | Endpoints | Devices              |
|------|------------|-----------|----------------------|
| 10   | Employee   | 4         | EMP-PC1 to EMP-PC4   |
| 20   | Guest      | 2+ Wi-Fi  | GST-PC1, GST-PC2     |
| 30   | Server     | 1         | SRV1                 |
| 99   | Management | 1         | MGMT-PC              |
| —    | Network    | 5         | R1, SW1, SW2, AP1    |

**Total endpoints: 8+ ✅** (4 Employee + 2 Guest + 1 Server + 1 Management)

---

## 5.3 Switch Port Assignment Table

### SW1 (Core Switch)

| Port  | Mode   | VLAN      | Connected Device |
|-------|--------|-----------|------------------|
| G0/1  | Trunk  | 10,20,30,99 | R1 G0/0        |
| G0/2  | Trunk  | 10,20,30,99 | SW2 G0/1       |
| Fa0/10| Access | VLAN 30   | SRV1             |
| Fa0/11| Access | VLAN 99   | MGMT-PC          |

### SW2 (Access Switch)

| Port  | Mode   | VLAN      | Connected Device |
|-------|--------|-----------|------------------|
| G0/1  | Trunk  | 10,20,30,99 | SW1 G0/2       |
| Fa0/1 | Access | VLAN 10   | EMP-PC1          |
| Fa0/2 | Access | VLAN 10   | EMP-PC2          |
| Fa0/3 | Access | VLAN 10   | EMP-PC3          |
| Fa0/4 | Access | VLAN 10   | EMP-PC4          |
| Fa0/5 | Access | VLAN 20   | AP1              |

---

## 5.4 IP Summary (Quick Reference)

| Device   | VLAN | IP Address    | Method  |
|----------|------|---------------|---------|
| R1.10    | 10   | 10.10.10.1    | Static  |
| R1.20    | 20   | 10.10.20.1    | Static  |
| R1.30    | 30   | 10.10.30.1    | Static  |
| R1.99    | 99   | 10.10.99.1    | Static  |
| SRV1     | 30   | 10.10.30.10   | Static  |
| MGMT-PC  | 99   | 10.10.99.10   | Static  |
| SW1 SVI  | 99   | 10.10.99.2    | Static  |
| SW2 SVI  | 99   | 10.10.99.3    | Static  |
| EMP-PC1-4| 10   | 10.10.10.10+  | DHCP    |
| GST-PC1-2| 20   | 10.10.20.10+  | DHCP    |
