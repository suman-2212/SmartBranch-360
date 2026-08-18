# FAULT CARD #1 — Wrong Default Gateway

---

## Fault Description
Change an Employee PC's default gateway to an incorrect value.

## How to Inject (Packet Tracer)
1. Click on **EMP-PC1**
2. Go to **Desktop → IP Configuration**
3. Change Default Gateway from `10.10.10.1` to `10.10.10.254`

---

## Symptom
- Employee PC cannot reach the server
- Employee PC cannot reach the internet
- Ping to gateway fails: `Request timed out`

---

## Evidence / Diagnosis Commands
```
C:\> ping 10.10.10.1
Request timed out.

C:\> ping 10.10.30.10
Request timed out.

C:\> ipconfig
   Default Gateway: 10.10.10.254   ← WRONG
```

---

## Root Cause
The default gateway `10.10.10.254` does not exist on the network.
The router sub-interface for VLAN 10 is `10.10.10.1`.
Traffic destined for other subnets cannot be forwarded.

---

## Fix
1. Click **EMP-PC1 → Desktop → IP Configuration**
2. Set Default Gateway to `10.10.10.1`

---

## Verification
```
C:\> ping 10.10.10.1
Reply from 10.10.10.1

C:\> ping 10.10.30.10
Reply from 10.10.30.10
```
