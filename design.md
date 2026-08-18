# SmartBranch 360 — Network Design Document

> Phase 2: Plan the network BEFORE configuring any devices.
> This document defines the topology, VLAN/IP plan, and device assignments.

---

## 2.1 Topology Diagram

```
                        ┌─────────────┐
                        │   INTERNET  │
                        └──────┬──────┘
                               │
                        ┌──────┴──────┐
                        │    CLOUD    │  (Simulates Internet in Packet Tracer)
                        └──────┬──────┘
                               │ WAN link (G0/1)
                        ┌──────┴──────┐
                        │   ROUTER    │  R1  (Router-on-a-Stick + NAT)
                        └──────┬──────┘
                               │ TRUNK (G0/0) — VLANs 10, 20, 30, 99
                        ┌──────┴──────┐
                        │    SW1      │  Core Switch (Layer 2)
                        └──┬───┬───┬──┘
                           │   │   │
              ┌────────────┘   │   └─────────────────┐
              │                │                     │
       ┌──────┴──────┐  ┌──────┴──────┐      ┌──────┴──────┐
       │     SW2     │  │    SRV1     │      │   MGMT PC   │
       │ (Access)    │  │  (Server)   │      │  (Static)   │
       └──┬───────┬──┘  │ VLAN 30     │      │  VLAN 99    │
          │       │     │10.10.30.10  │      │10.10.99.10  │
          │       │     └─────────────┘      └─────────────┘
          │       │
   ┌──────┴──┐  ┌─┴───────────┐
   │Employee │  │     AP1     │  (Wireless Access Point)
   │  PCs    │  │  VLAN 20    │
   │ VLAN 10 │  └──────┬──────┘
   │         │         │
   │ EMP-PC1 │    ┌────┴────┐
   │ EMP-PC2 │    │  Guest  │
   │ EMP-PC3 │    │  PCs    │
   │ EMP-PC4 │    │VLAN 20  │
   └─────────┘    │         │
                  │ GST-PC1 │
                  │ GST-PC2 │
                  └─────────┘
```

**Total devices:** R1, SW1, SW2, AP1, SRV1, MGMT-PC, EMP-PC1~4, GST-PC1~2 = **12 devices**

---

## 2.2 VLAN & IP Address Table

| VLAN ID | VLAN Name  | Subnet          | Gateway      | DHCP Range           | Assigned To         |
|---------|------------|-----------------|--------------|----------------------|---------------------|
| **10**  | EMPLOYEE   | 10.10.10.0/24   | 10.10.10.1   | 10.10.10.10 – .200   | Employee PCs (SW2)  |
| **20**  | GUEST      | 10.10.20.0/24   | 10.10.20.1   | 10.10.20.10 – .200   | AP1 + Guest PCs     |
| **30**  | SERVER     | 10.10.30.0/24   | 10.10.30.1   | Static only          | SRV1                |
| **99**  | MANAGEMENT | 10.10.99.0/24   | 10.10.99.1   | Static only          | MGMT-PC, SVIs       |

### Reserved / Static IPs

| Device    | IP Address     | VLAN | Role                        |
|-----------|----------------|------|-----------------------------|
| R1 G0/0.10| 10.10.10.1     | 10   | Employee VLAN gateway       |
| R1 G0/0.20| 10.10.20.1     | 20   | Guest VLAN gateway          |
| R1 G0/0.30| 10.10.30.1     | 30   | Server VLAN gateway         |
| R1 G0/0.99| 10.10.99.1     | 99   | Management VLAN gateway     |
| SRV1      | 10.10.30.10    | 30   | DNS + File server (static)  |
| MGMT-PC   | 10.10.99.10    | 99   | Admin workstation (static)  |
| SW1 SVI   | 10.10.99.2     | 99   | Switch management IP        |
| SW2 SVI   | 10.10.99.3     | 99   | Switch management IP        |

---

## 2.3 Device-to-VLAN Assignment

| Device    | Type             | Connected To   | Port      | VLAN       | IP               |
|-----------|------------------|----------------|-----------|------------|------------------|
| R1        | Router           | SW1 G0/1       | —         | Trunk      | Per sub-interface|
| SW1       | Core Switch      | R1, SW2, SRV1  | —         | Trunk/Access| 10.10.99.2 (SVI)|
| SW2       | Access Switch    | SW1, AP1, PCs  | —         | Trunk/Access| 10.10.99.3 (SVI)|
| AP1       | Wireless AP      | SW2 Fa0/5      | Access    | VLAN 20    | DHCP             |
| SRV1      | Server           | SW1 Fa0/10     | Access    | VLAN 30    | 10.10.30.10      |
| MGMT-PC   | PC               | SW1 Fa0/11     | Access    | VLAN 99    | 10.10.99.10      |
| EMP-PC1   | PC               | SW2 Fa0/1      | Access    | VLAN 10    | DHCP             |
| EMP-PC2   | PC               | SW2 Fa0/2      | Access    | VLAN 10    | DHCP             |
| EMP-PC3   | PC               | SW2 Fa0/3      | Access    | VLAN 10    | DHCP             |
| EMP-PC4   | PC               | SW2 Fa0/4      | Access    | VLAN 10    | DHCP             |
| GST-PC1   | Laptop (Wi-Fi)   | AP1            | Wireless  | VLAN 20    | DHCP             |
| GST-PC2   | Laptop (Wi-Fi)   | AP1            | Wireless  | VLAN 20    | DHCP             |

---

## 2.4 Link Types

| Link               | Type    | VLANs Carried         |
|--------------------|---------|-----------------------|
| R1 G0/0 → SW1 G0/1| Trunk   | 10, 20, 30, 99        |
| SW1 G0/2 → SW2 G0/1| Trunk  | 10, 20, 30, 99        |
| SW1 Fa0/10 → SRV1  | Access | VLAN 30               |
| SW1 Fa0/11 → MGMT-PC| Access| VLAN 99               |
| SW2 Fa0/1–4 → EMPs | Access | VLAN 10               |
| SW2 Fa0/5 → AP1    | Access | VLAN 20               |
| R1 G0/1 → Cloud    | WAN    | Untagged (NAT outside)|

---

## 2.5 Services Plan

| Service         | Where Configured | Details                                      |
|-----------------|------------------|----------------------------------------------|
| DHCP            | R1               | One pool per VLAN (10, 20); server/mgmt static|
| DNS             | SRV1             | 10.10.30.10 — internal; 8.8.8.8 for guest   |
| NAT/PAT         | R1               | All inside VLANs → G0/1 (overload)           |
| Inter-VLAN routing | R1 (RoaS)   | Sub-interfaces on G0/0                       |

---

## 2.6 Security Plan (Pre-ACL Design)

| Rule | From VLAN     | To                  | Action | Method        |
|------|---------------|---------------------|--------|---------------|
| 1    | Guest (20)    | Server VLAN (30)    | DENY   | Extended ACL  |
| 2    | Guest (20)    | Management VLAN (99)| DENY   | Extended ACL  |
| 3    | Any           | Internet            | PERMIT | NAT           |
| 4    | Employee (10) | Server VLAN (30)    | PERMIT | Default route |
| 5    | Non-MGMT      | SSH on R1/SW1/SW2   | DENY   | VTY ACL       |
| 6    | MGMT (99)     | SSH on R1/SW1/SW2   | PERMIT | VTY ACL       |

---

## Status

- [x] Topology diagram drawn
- [x] VLAN table defined
- [x] IP address plan complete
- [x] Device-to-VLAN mapping done
- [x] Link types specified
- [x] Services plan documented
- [x] Security rules pre-designed
