# FAULT CARD #5 — NAT Misconfiguration (Internet Broken)

---

## Fault Description
Remove `ip nat outside` from the WAN interface (G0/1), breaking
internet access for all VLANs while internal traffic still works.

## How to Inject (Packet Tracer)
On **R1** CLI:
```
enable
configure terminal
interface GigabitEthernet0/1
 no ip nat outside
end
```

---

## Symptom
- Employee can ping Server (10.10.30.10) ✅ — internal works
- Employee CANNOT ping 8.8.8.8 ❌ — internet broken
- Guest CANNOT reach internet ❌
- All internal (VLAN-to-VLAN) communication still works

---

## Evidence / Diagnosis Commands
```
! On Employee PC:
C:\> ping 10.10.30.10
Reply from 10.10.30.10    ✅  (internal works)

C:\> ping 8.8.8.8
Request timed out.        ❌  (internet broken)

! On R1:
R1# show ip nat translations
(empty — no translations being created)

R1# show run int G0/1
interface GigabitEthernet0/1
 ip address dhcp
 description WAN-TO-INTERNET
 no ip nat outside          ← MISSING 'ip nat outside'!

R1# show run | include nat
 ip nat inside source list 1 interface GigabitEthernet0/1 overload
 ip nat inside  (on sub-interfaces)
 ← 'ip nat outside' missing from G0/1
```

---

## Root Cause
NAT requires both `ip nat inside` (on LAN interfaces) AND
`ip nat outside` (on the WAN interface).
Without `ip nat outside` on G0/1, the router does not perform
address translation, so packets cannot reach the internet.
The PS explicitly lists NAT issues as an example fault scenario.

---

## Fix
On **R1** CLI:
```
enable
configure terminal
interface GigabitEthernet0/1
 ip nat outside
end
write memory
```

---

## Verification
```
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
icmp 203.0.113.1:1    10.10.10.10:1      8.8.8.8:1          8.8.8.8:1

! On Employee PC:
C:\> ping 8.8.8.8
Reply from 8.8.8.8    ✅

! On Guest PC:
C:\> ping 8.8.8.8
Reply from 8.8.8.8    ✅
```
