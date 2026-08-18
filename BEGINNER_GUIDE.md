# SmartBranch 360 — Complete Beginner's Step-by-Step Guide
# For someone who has never used Packet Tracer before

---

## BEFORE YOU START — What is Packet Tracer?

Packet Tracer is a free program made by Cisco.
It lets you build a FAKE network on your computer —
routers, switches, PCs — without needing real hardware.

You drag devices onto a screen, connect them with virtual cables,
type commands into their terminals, and test if the network works.

---

## STEP 0 — Install Packet Tracer (if not already installed)

1. Go to: https://www.netacad.com
2. Create a free account
3. Download "Cisco Packet Tracer" for Windows
4. Install it normally (Next → Next → Finish)
5. Open Packet Tracer
6. Log in with your Cisco NetAcad account

You will see a big empty grey workspace.
That is where you will build the network.

---

## STEP 1 — Add the Router (R1)

### What is a Router?
A router connects different networks together.
In our project, it connects Employee, Guest, Server, and Management networks,
and also connects to the internet.

### How to add it:
1. Look at the **bottom left** of Packet Tracer
2. You will see icons: Routers, Switches, End Devices, etc.
3. Click the **Router icon** (looks like a cylinder with arrows)
4. In the panel next to it, find **"2911"**
5. **Click and drag** the 2911 onto the workspace
6. Double-click on its label and rename it: **R1**

---

## STEP 2 — Add Switch 1 (SW1)

### What is a Switch?
A switch connects multiple devices in the same building.
Think of it like a power strip for network cables.

### How to add it:
1. Click the **Switch icon** at the bottom left
2. Find **"2960"**
3. Drag it onto the workspace, **below R1**
4. Rename it: **SW1**

---

## STEP 3 — Add Switch 2 (SW2)

1. Drag another **2960 switch** onto the workspace
2. Place it **below and to the left of SW1**
3. Rename it: **SW2**

---

## STEP 4 — Add the Server (SRV1)

### What is a Server?
A server provides services — like DNS (turning names into IP addresses).

### How to add it:
1. Click the **End Devices icon** (looks like a PC)
2. Find **"Server-PT"**
3. Drag it to the **right side**, next to SW1
4. Rename it: **SRV1**

---

## STEP 5 — Add the Management PC (MGMT-PC)

1. In End Devices, find **"PC-PT"**
2. Drag it next to SRV1
3. Rename it: **MGMT-PC**

---

## STEP 6 — Add Employee PCs (EMP-PC1 to EMP-PC4)

1. Drag 4 more **PC-PT** devices
2. Place them below SW2
3. Rename them: **EMP-PC1**, **EMP-PC2**, **EMP-PC3**, **EMP-PC4**

---

## STEP 7 — Add Guest Laptops (GST-PC1, GST-PC2)

1. In End Devices, find **"Laptop-PT"**
2. Drag 2 laptops onto the workspace
3. Rename them: **GST-PC1**, **GST-PC2**

---

## STEP 8 — Add the Wireless Access Point (AP1)

### What is an Access Point?
It is like a Wi-Fi router. It creates a wireless network for the guest laptops.

### How to add it:
1. Click **Network Devices** → **Wireless Devices**
2. Find **"Access Point"** (AP)
3. Drag it near the guest laptops
4. Rename it: **AP1**

---

## STEP 9 — Add the Cloud (Internet)

### What is the Cloud device?
In Packet Tracer, the "Cloud" simulates the internet.

### How to add it:
1. Click **Network Devices** → **WAN Emulation**
2. Find **"Cloud-PT"**
3. Drag it **above R1**
4. Rename it: **INTERNET**

---

## STEP 10 — Connect the Devices with Cables

### What is a cable?
In Packet Tracer, cables connect devices just like real ethernet cables.

### Which cable to use?
Use **"Copper Straight-Through"** for most connections.
It looks like a solid line.

### How to connect:
1. Click the **lightning bolt icon** at the bottom (Connections)
2. Click **"Copper Straight-Through"** (solid line, not dashed)
3. Click on the **first device** → a popup shows its ports → pick a port
4. Click on the **second device** → pick a port
5. A cable appears between them

### Make these connections one by one:

```
CONNECTION 1: R1 → SW1
  Click R1 → choose GigabitEthernet0/0
  Click SW1 → choose GigabitEthernet0/1

CONNECTION 2: R1 → INTERNET (Cloud)
  Click R1 → choose GigabitEthernet0/1
  Click INTERNET → choose any available port (e.g., Coax7 or Eth6)

CONNECTION 3: SW1 → SW2
  Click SW1 → choose GigabitEthernet0/2
  Click SW2 → choose GigabitEthernet0/1

CONNECTION 4: SW1 → SRV1
  Click SW1 → choose FastEthernet0/10
  Click SRV1 → choose FastEthernet0

CONNECTION 5: SW1 → MGMT-PC
  Click SW1 → choose FastEthernet0/11
  Click MGMT-PC → choose FastEthernet0

CONNECTION 6: SW2 → EMP-PC1
  Click SW2 → choose FastEthernet0/1
  Click EMP-PC1 → choose FastEthernet0

CONNECTION 7: SW2 → EMP-PC2
  Click SW2 → choose FastEthernet0/2
  Click EMP-PC2 → choose FastEthernet0

CONNECTION 8: SW2 → EMP-PC3
  Click SW2 → choose FastEthernet0/3
  Click EMP-PC3 → choose FastEthernet0

CONNECTION 9: SW2 → EMP-PC4
  Click SW2 → choose FastEthernet0/4
  Click EMP-PC4 → choose FastEthernet0

CONNECTION 10: SW2 → AP1
  Click SW2 → choose FastEthernet0/5
  Click AP1 → choose Port0 (the wired port)
```

### What the green/red dots mean:
- 🟢 Green dot on a cable = link is UP (good)
- 🔴 Red dot = link is DOWN (problem)
- 🟡 Orange dot = link is initialising (wait a few seconds)

After connecting everything, wait ~10 seconds for all dots to turn green.

---

## STEP 11 — Save the File

1. Press **Ctrl+S**
2. Navigate to: `d:\SmartBranch 360\SmartBranch360\packet-tracer\`
3. Name it: **SmartBranch360.pkt**
4. Click Save

---

## STEP 12 — Configure Switch SW1

### What does "configure" mean?
You type commands into the device's terminal (like a command prompt).
This tells the switch what to do.

### We have already written the commands for you.
The file `configs/sw1_config.txt` has everything.

### How to paste the config:
1. **Click on SW1** in Packet Tracer
2. A window opens. Click the **"CLI"** tab at the top
3. You will see a black terminal screen
4. Press **Enter** once — you might see: `Switch>`
5. Now open `d:\SmartBranch 360\SmartBranch360\configs\sw1_config.txt` in Notepad
6. Press **Ctrl+A** to select all, then **Ctrl+C** to copy
7. Go back to Packet Tracer SW1 CLI
8. **Right-click** in the black terminal → click **"Paste"**
   (or press Ctrl+V — but Packet Tracer sometimes needs right-click → Paste)
9. Wait a few seconds while all commands run

### Verify it worked:
Type this in the SW1 CLI and press Enter:
```
show vlan brief
```
You should see:
```
VLAN Name                             Status    Ports
---- -------------------------------- --------- ------
1    default                          active
10   EMPLOYEE                         active    ...
20   GUEST                            active    ...
30   SERVER                           active    ...
99   MANAGEMENT                       active    ...
```
If you see VLANs 10, 20, 30, 99 — SW1 is configured correctly ✅

---

## STEP 13 — Configure Switch SW2

1. **Click on SW2**
2. Click the **"CLI"** tab
3. Press **Enter**
4. Open `configs/sw2_config.txt` in Notepad
5. Select all → Copy → Right-click in CLI → Paste
6. Wait for commands to finish

### Verify:
Type:
```
show vlan brief
```
You should see VLANs 10, 20, 30, 99 ✅

Also type:
```
show interfaces trunk
```
You should see Gi0/1 as a trunk port with VLANs 10,20,30,99 ✅

---

## STEP 14 — Configure Router R1

1. **Click on R1**
2. Click **"CLI"** tab
3. Press **Enter**
4. Open `configs/r1_config.txt` in Notepad
5. Select all → Copy → Right-click in CLI → Paste
6. Wait — this takes a bit longer (30–60 seconds) because of the crypto key generation

### ⚠️ Important: When you see this prompt during paste:
```
How many bits in the modulus [512]: 
```
Just press **Enter** to accept the default, OR the config already specifies 1024.

### Verify:
Type:
```
show ip interface brief
```
You should see something like:
```
Interface              IP-Address      OK? Method Status
GigabitEthernet0/0.10  10.10.10.1      YES manual up
GigabitEthernet0/0.20  10.10.20.1      YES manual up
GigabitEthernet0/0.30  10.10.30.1      YES manual up
GigabitEthernet0/0.99  10.10.99.1      YES manual up
GigabitEthernet0/1     (DHCP or IP)    YES        up
```
If all sub-interfaces show an IP address — R1 is configured ✅

---

## STEP 15 — Configure the Server (SRV1) — GUI, No Typing

### Set its IP address:
1. Click on **SRV1**
2. Click the **"Desktop"** tab
3. Click **"IP Configuration"**
4. Fill in:
   ```
   IP Address : 10.10.30.10
   Subnet Mask: 255.255.255.0
   Default GW : 10.10.30.1
   DNS Server : 10.10.30.10
   ```
5. Click the X to close

### Turn on DNS service:
1. Click on **SRV1**
2. Click the **"Services"** tab
3. Click **"DNS"** in the left menu
4. Click **"On"** to enable DNS
5. In the Name field type: `server.smartbranch.local`
6. In the Address field type: `10.10.30.10`
7. Click **"Add"**

---

## STEP 16 — Configure MGMT-PC — GUI

1. Click on **MGMT-PC**
2. Click **"Desktop"** tab
3. Click **"IP Configuration"**
4. Select **"Static"**
5. Fill in:
   ```
   IP Address : 10.10.99.10
   Subnet Mask: 255.255.255.0
   Default GW : 10.10.99.1
   DNS Server : 10.10.30.10
   ```

---

## STEP 17 — Configure AP1 (Wireless Access Point)

1. Click on **AP1**
2. Click **"Config"** tab
3. Click **"Port 1"** (the wireless radio) in the left menu
4. Find **"SSID"** field
5. Change it to: `SmartBranch-Guest`
6. Leave security as **"Disabled"** (open Wi-Fi, for simplicity)

---

## STEP 18 — Connect Guest Laptops to Wi-Fi

### For GST-PC1:
1. Click **GST-PC1**
2. Click **"Config"** tab
3. Click **"Wireless0"** in the left menu
4. Under SSID, type: `SmartBranch-Guest`
5. Click **"Connect"** (or it connects automatically)
6. Click **"Desktop"** tab → **"IP Configuration"** → select **"DHCP"**

### For GST-PC2:
Same steps as above.

---

## STEP 19 — Set Employee PCs to DHCP

For each of EMP-PC1, EMP-PC2, EMP-PC3, EMP-PC4:
1. Click the PC
2. Click **"Desktop"** tab
3. Click **"IP Configuration"**
4. Select **"DHCP"**
5. Wait a moment — you should see it get an IP like `10.10.10.x`

---

## STEP 20 — TEST: Verify Employee PC Gets DHCP

1. Click **EMP-PC1**
2. Click **"Desktop"** tab
3. Click **"Command Prompt"**
4. Type:
   ```
   ipconfig
   ```
5. Press Enter

You should see:
```
FastEthernet0 Connection:
   IP Address: 10.10.10.10
   Subnet Mask: 255.255.255.0
   Default Gateway: 10.10.10.1
```
If you see `10.10.10.x` — DHCP is working ✅
If you see `0.0.0.0` — wait 10 more seconds and try again

---

## STEP 21 — TEST: Employee Can Reach Server

In EMP-PC1 Command Prompt:
```
ping 10.10.30.10
```
You should see:
```
Reply from 10.10.30.10: bytes=32 time=1ms TTL=254
Reply from 10.10.30.10: bytes=32 time=1ms TTL=254
```
If you see replies — inter-VLAN routing is working ✅

---

## STEP 22 — TEST: Guest Gets DHCP

1. Click **GST-PC1**
2. Desktop → Command Prompt
3. Type: `ipconfig`
You should see: `IP Address: 10.10.20.x` ✅

---

## STEP 23 — TEST: Guest CANNOT Reach Server (Security)

In GST-PC1 Command Prompt:
```
ping 10.10.30.10
```
You should see:
```
Request timed out.
Request timed out.
```
If it times out — your ACL is working correctly ✅
If it replies — something is wrong with the ACL, tell me.

---

## STEP 24 — TEST: Management PC Can SSH to Router

1. Click **MGMT-PC**
2. Desktop → **"Terminal"** (NOT Command Prompt)
3. Click OK on the default settings
4. Type:
   ```
   ssh -l admin 10.10.99.1
   ```
5. Press Enter
6. It will ask for a password. Type:
   ```
   Admin@360
   ```
7. Press Enter

You should see:
```
R1#
```
You are now inside the router via SSH ✅
Type `exit` to leave.

---

## STEP 25 — TEST: Employee PC Cannot SSH (Security)

1. Click **EMP-PC1**
2. Desktop → Terminal
3. Type:
   ```
   ssh -l admin 10.10.99.1
   ```
You should see:
```
Connection refused
```
or it just times out ✅ — The SSH restriction is working.

---

## ✅ STEP 26 — All Normal Tests Pass?

If all these pass, your network is complete and working:

| Test | Expected |
|------|----------|
| EMP-PC1 gets 10.10.10.x | ✅ DHCP works |
| EMP-PC1 pings 10.10.30.10 | ✅ Routing works |
| GST-PC1 gets 10.10.20.x | ✅ Guest DHCP works |
| GST-PC1 pings 10.10.30.10 → timeout | ✅ Guest blocked |
| MGMT-PC SSH to R1 → success | ✅ SSH works |
| EMP-PC1 SSH to R1 → fails | ✅ SSH restricted |

**Save your file now: Ctrl+S**

---

## STEP 27 — Inject Fault 1 (Wrong Gateway)

1. Click **EMP-PC1**
2. Desktop → IP Configuration
3. Change **Default Gateway** from `10.10.10.1` to `10.10.10.254`
4. Open Command Prompt → type `ping 10.10.30.10` → should FAIL
5. Take a screenshot
6. Fix it: change gateway back to `10.10.10.1`
7. Ping again → should SUCCEED ✅

---

## STEP 28 — Inject Fault 2 (VLAN Missing on Trunk)

1. Click **SW1** → CLI
2. Type these commands one by one:
   ```
   enable
   configure terminal
   interface GigabitEthernet0/2
   switchport trunk allowed vlan remove 20
   end
   ```
3. Click **GST-PC1** → Desktop → IP Configuration → DHCP
   It should FAIL (no IP) ✅ — fault is working
4. Now fix it on SW1 CLI:
   ```
   enable
   configure terminal
   interface GigabitEthernet0/2
   switchport trunk allowed vlan add 20
   end
   ```
5. GST-PC1 → renew DHCP → should get `10.10.20.x` again ✅

---

## STEP 29 — Run the Python Checker

1. Open **Command Prompt** on your REAL Windows computer
   (not inside Packet Tracer — your actual Windows CMD)
2. Type:
   ```
   cd "d:\SmartBranch 360\SmartBranch360\python-checker"
   ```
3. Press Enter
4. Type:
   ```
   python checker.py
   ```
5. Press Enter

You will see a report like:
```
============================================================
  SmartBranch 360 — Network Validation Report
============================================================
  [PASS] VLAN 10 (Employee) defined
  [PASS] VLAN 20 (Guest) defined
  ...
  Summary: 25 checks | 25 passed | 0 failed
  ✓ All checks passed. Network looks good!
```

For the demo video:
- Inject Fault 2 (VLAN missing)
- Show the symptom
- Run `python checker.py` → show it detecting the problem
- Fix it → run again → show 25/25 pass

---

## STEP 30 — Do Faults 3, 4, 5

Follow the same pattern. Open the fault card file, follow the instructions:
- Fault 3: `fault-cards/fault-03-dhcp-failure.md`
- Fault 4: `fault-cards/fault-04-acl-blocks-dns.md`
- Fault 5: `fault-cards/fault-05-nat-issue.md`

Each one:
1. Inject → 2. Observe → 3. Diagnose → 4. Fix → 5. Verify

---

## STEP 31 — Record the Demo Video

Use any screen recorder:
- **Windows built-in**: Press `Win + G` → click Record
- **OBS Studio**: Free, professional
- **Loom**: Free, easy

Structure (10 minutes):
```
0:00 – Introduce: "This is SmartBranch 360..."
1:00 – Show Packet Tracer topology
2:00 – Run normal ping tests (all green)
3:30 – Inject Fault 2 (VLAN missing)
4:30 – Run Python checker → shows [FAIL]
5:30 – Fix in Packet Tracer
6:30 – Run Python checker again → 25/25 PASS
7:30 – Briefly show other faults
9:00 – Conclusion
```

---

## COMMON PROBLEMS & FIXES

| Problem | Fix |
|---------|-----|
| Red dots on cables | Wrong port selected — delete cable and reconnect |
| PC shows 0.0.0.0 IP | Wait 10 sec, then try ipconfig again |
| Can't paste config | Right-click → Paste (not Ctrl+V) in CLI |
| SSH connection refused | Wait 30 sec after pasting R1 config, then try |
| Python error: No module pyyaml | Run: `pip install pyyaml` |
| python not found | Run: `py checker.py` instead of `python checker.py` |

---

## NETWORKING TERMS GLOSSARY (For Beginners)

| Term | Simple Meaning |
|------|----------------|
| Router | Connects different networks. Like a post office sorting mail. |
| Switch | Connects devices in the same network. Like a power strip. |
| VLAN | A virtual separate network on the same physical switch. |
| IP Address | A unique number for each device. Like a home address. |
| Subnet | A group of IP addresses that belong together. |
| Gateway | The router's IP address that devices use to send traffic out. |
| DHCP | Automatically gives IP addresses to devices. |
| DNS | Converts names (google.com) to IP addresses. |
| NAT | Lets many devices share one internet IP address. |
| ACL | A filter that blocks or allows specific traffic. |
| SSH | Secure remote login to a router or switch. |
| Trunk | A cable that carries traffic for multiple VLANs at once. |
| Ping | A test command: "Are you there?" → "Yes I am." |
