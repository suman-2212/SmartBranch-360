# FAULT CARD #4 — ACL Blocking DNS Traffic

---

## Fault Description
Add an ACL rule that blocks UDP/TCP port 53 (DNS) traffic from the Employee VLAN,
preventing DNS resolution even though IP connectivity works.

## How to Inject (Packet Tracer)
On **R1** CLI:
```
enable
configure terminal
ip access-list extended DNS_BLOCK
 deny   udp 10.10.10.0 0.0.0.255 any eq 53
 deny   tcp 10.10.10.0 0.0.0.255 any eq 53
 permit ip any any

interface GigabitEthernet0/0.10
 ip access-group DNS_BLOCK in
end
```

---

## Symptom
- Employee PC can ping IP addresses (10.10.30.10 works)
- Employee PC CANNOT resolve domain names
- Browser shows "DNS_PROBE_FINISHED_NXDOMAIN"
- `nslookup` times out

---

## Evidence / Diagnosis Commands
```
! On Employee PC:
C:\> ping 10.10.30.10
Reply from 10.10.30.10    ✅  (IP works)

C:\> nslookup server.smartbranch.local
DNS request timed out.    ❌  (DNS broken)

! On R1:
R1# show ip access-lists DNS_BLOCK
Extended IP access list DNS_BLOCK
  10 deny udp 10.10.10.0 0.0.0.255 any eq domain  (5 matches)
  20 deny tcp 10.10.10.0 0.0.0.255 any eq domain  (3 matches)
  30 permit ip any any

R1# show run int G0/0.10
  ip access-group DNS_BLOCK in    ← ACL applied here
```

---

## Root Cause
An ACL explicitly denying port 53 (DNS) traffic was applied inbound
on the Employee VLAN sub-interface. DNS queries from Employee PCs
are dropped before reaching the server.
The PS explicitly lists "ACL blocking DNS" as an example fault type.

---

## Fix
On **R1** CLI:
```
enable
configure terminal
interface GigabitEthernet0/0.10
 no ip access-group DNS_BLOCK in

no ip access-list extended DNS_BLOCK
end
write memory
```

---

## Verification
```
! On Employee PC:
C:\> nslookup server.smartbranch.local
Server: 10.10.30.10
Address: 10.10.30.10
Name: server.smartbranch.local    ✅
```
