# SmartBranch 360 — VLAN Design

> Phase 3: Define the four logical networks before any device configuration.

---

## 3.1 VLAN Table

| VLAN ID | Name       | Purpose                          |
|---------|------------|----------------------------------|
| **10**  | Employee   | Wired employee PCs               |
| **20**  | Guest      | Guest Wi-Fi (via Wireless AP)    |
| **30**  | Server     | Internal server (DNS, file share)|
| **99**  | Management | Network administration via SSH   |

---

## 3.2 IP Address Plan (One Subnet per VLAN)

| VLAN | Name       | Network         | Subnet Mask     | Gateway      | Usable Range              | Broadcast      |
|------|------------|-----------------|-----------------|--------------|---------------------------|----------------|
| 10   | Employee   | 10.10.10.0/24   | 255.255.255.0   | 10.10.10.1   | 10.10.10.2 – 10.10.10.254 | 10.10.10.255   |
| 20   | Guest      | 10.10.20.0/24   | 255.255.255.0   | 10.10.20.1   | 10.10.20.2 – 10.10.20.254 | 10.10.20.255   |
| 30   | Server     | 10.10.30.0/24   | 255.255.255.0   | 10.10.30.1   | 10.10.30.2 – 10.10.30.254 | 10.10.30.255   |
| 99   | Management | 10.10.99.0/24   | 255.255.255.0   | 10.10.99.1   | 10.10.99.2 – 10.10.99.254 | 10.10.99.255   |

---

## 3.3 DHCP Plan (Router R1 assigns IPs)

| VLAN | DHCP? | Pool Range               | Excluded (Reserved)     | DNS Server   |
|------|-------|--------------------------|-------------------------|--------------|
| 10   | ✅ Yes | 10.10.10.10 – .200       | 10.10.10.1 – .9         | 10.10.30.10  |
| 20   | ✅ Yes | 10.10.20.10 – .200       | 10.10.20.1 – .9         | 8.8.8.8      |
| 30   | ❌ No  | Static only              | All — manual assignment | —            |
| 99   | ❌ No  | Static only              | All — manual assignment | —            |

> **Why no DHCP for VLAN 30 and 99?**
> Servers and management devices need fixed, predictable IPs. Dynamic addresses would break DNS records and SSH access.

---

## 3.4 Static IP Assignments

| Device    | VLAN | Static IP      | Role                         |
|-----------|------|----------------|------------------------------|
| R1        | 10   | 10.10.10.1     | Employee VLAN gateway        |
| R1        | 20   | 10.10.20.1     | Guest VLAN gateway           |
| R1        | 30   | 10.10.30.1     | Server VLAN gateway          |
| R1        | 99   | 10.10.99.1     | Management VLAN gateway      |
| SRV1      | 30   | 10.10.30.10    | DNS + internal server        |
| MGMT-PC   | 99   | 10.10.99.10    | Admin workstation            |
| SW1 (SVI) | 99   | 10.10.99.2     | Switch 1 management access   |
| SW2 (SVI) | 99   | 10.10.99.3     | Switch 2 management access   |

---

## 3.5 VLAN Isolation Rules (Security Preview)

| VLAN      | Can reach Employee (10) | Can reach Server (30) | Can reach Management (99) | Can reach Internet |
|-----------|-------------------------|-----------------------|---------------------------|--------------------|
| Employee  | ✅ Yes                  | ✅ Yes                | ❌ No (SSH only from 99)  | ✅ Yes             |
| Guest     | ❌ No                   | ❌ **BLOCKED**        | ❌ **BLOCKED**            | ✅ Yes             |
| Server    | ✅ Yes                  | —                     | ❌ No (SSH only from 99)  | ✅ Yes (via NAT)   |
| Management| ✅ Yes                  | ✅ Yes                | —                         | ✅ Yes             |

> ACL rules enforcing Guest isolation will be configured on Router R1, applied **inbound on G0/0.20** (Guest sub-interface).

---

## 3.6 VLAN Checklist

- [x] VLAN 10 — Employee defined (subnet, gateway, DHCP range)
- [x] VLAN 20 — Guest defined (subnet, gateway, DHCP range)
- [x] VLAN 30 — Server defined (subnet, static IP reserved)
- [x] VLAN 99 — Management defined (subnet, static IPs reserved)
- [x] All gateways assigned on Router R1
- [x] DHCP plan documented (VLANs 10 and 20 only)
- [x] Static IPs assigned (SRV1, MGMT-PC, SW1 SVI, SW2 SVI)
- [x] Isolation rules pre-planned for ACL phase
