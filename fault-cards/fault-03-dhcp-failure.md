# FAULT CARD #3 — DHCP Pool Misconfiguration

---

## Fault Description
Exclude too many addresses from the Guest DHCP pool so no addresses can be assigned.

## How to Inject (Packet Tracer)
On **R1** CLI:
```
enable
configure terminal
no ip dhcp excluded-address 10.10.20.1 10.10.20.9
ip dhcp excluded-address 10.10.20.1 10.10.20.250
end
```
This excludes nearly the entire pool, leaving no assignable addresses.

---

## Symptom
- Guest PCs receive APIPA address (169.254.x.x)
- Guest PCs get no DHCP lease
- `ipconfig /renew` fails

---

## Evidence / Diagnosis Commands
```
! On R1:
R1# show ip dhcp pool

Pool GUEST:
 Utilization mark (high/low)    : 100 / 0
 Subnet size (first/next)       : 0 / 0
 Total addresses                : 254
 Leased addresses               : 0
 Available addresses            : 0    ← No free addresses!

R1# show ip dhcp excluded-addresses
 10.10.20.1    10.10.20.250           ← Excluded range too wide

! On Guest PC:
C:\> ipconfig
   IPv4 Address: 169.254.x.x          ← APIPA = DHCP failed
```

---

## Root Cause
The DHCP exclusion range `10.10.20.1 – 10.10.20.250` leaves only
addresses .251–.254 available (4 addresses), and if DHCP handshakes
fail due to a race, effectively zero usable addresses exist.
The intended exclusion should be only `.1–.9`.

---

## Fix
On **R1** CLI:
```
enable
configure terminal
no ip dhcp excluded-address 10.10.20.1 10.10.20.250
ip dhcp excluded-address 10.10.20.1 10.10.20.9
end
write memory
```

---

## Verification
```
R1# show ip dhcp pool GUEST
 Available addresses: 190

! On Guest PC:
C:\> ipconfig /renew
   IPv4 Address: 10.10.20.10    ✅
   Default Gateway: 10.10.20.1  ✅
```
