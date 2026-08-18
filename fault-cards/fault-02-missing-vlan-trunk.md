# FAULT CARD #2 — VLAN Missing on Trunk

---

## Fault Description
Remove VLAN 20 (Guest) from the allowed VLAN list on the SW1→SW2 trunk.

## How to Inject (Packet Tracer)
On **SW1** CLI:
```
enable
configure terminal
interface GigabitEthernet0/2
 switchport trunk allowed vlan remove 20
end
```

---

## Symptom
- Guest PCs receive no IP address (APIPA: 169.254.x.x)
- Guest PCs have no connectivity to any destination
- AP1 clients show no connectivity

---

## Evidence / Diagnosis Commands
```
! On SW1:
SW1# show interfaces trunk

Port        Mode    Encapsulation  Status   Native vlan
Gi0/2       on      802.1q         trunking  1

Port        Vlans allowed on trunk
Gi0/2       10,30,99              ← VLAN 20 MISSING!

! On Guest PC:
C:\> ipconfig
   IPv4 Address: 169.254.x.x     ← APIPA = no DHCP
```

---

## Root Cause
VLAN 20 (Guest) is not permitted on the trunk between SW1 and SW2.
Guest DHCP requests cannot reach R1, so no IP is assigned.
This matches the example finding in the Problem Statement.

---

## Fix
On **SW1** CLI:
```
enable
configure terminal
interface GigabitEthernet0/2
 switchport trunk allowed vlan add 20
end
write memory
```

---

## Verification
```
SW1# show interfaces trunk
Port        Vlans allowed on trunk
Gi0/2       10,20,30,99    ← VLAN 20 restored

! On Guest PC — renew IP:
C:\> ipconfig /renew
   IPv4 Address: 10.10.20.x   ✅
```

---

## Python Checker Output (for this fault)
```
[FAIL] VLAN 20 (GUEST) missing on trunk SW1-G0/2
        Symptom : Guest PC has no connectivity
        Fix     : switchport trunk allowed vlan add 20
```
