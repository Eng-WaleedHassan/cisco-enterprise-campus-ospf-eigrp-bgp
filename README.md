# Cisco Enterprise 3-Tier Campus & Dual-Homed BGP WAN Design (CCNP Enterprise)

Enterprise Cisco IOS / IOS-XE configuration templates and Python compliance auditing covering **Core/Distribution/Access Switching**, **Rapid-PVST+ & LACP EtherChannel**, **HSRP Active/Standby with Uplink Tracking**, **OSPF Area 0 & Safe EIGRP↔OSPF Route-Tag Redistribution**, **Dual-Homed eBGP Traffic Engineering (Local-Pref & AS-Path Prepend)**, **WAN QoS**, and **Layer-2 Security (DHCP Snooping, DAI, Port-Security, BPDU Guard)**.

## Reference Architecture

![Cisco Enterprise Campus Architecture](docs/images/architecture.png)

## Implementation Workflow

![Cisco Campus Rollout Flow](docs/images/deployment-flow.png)

## Quick Start (Compliance Audit)

```bash
python3 automation/cisco_compliance_auditor.py --config cisco/access-layer-l2-security.cfg --output reports/cisco-compliance.md
```


## Operational Notes from Production

- Always tag redistributed routes in both directions between EIGRP and OSPF to prevent suboptimal routing loops during link flaps; set HSRP preempt delay minimum to 90 seconds on core switches so OSPF converges before active takeover.

## Real-World Enterprise Context (Saudi Arabia & Egypt)

3-tier enterprise campus network for a 1,500-user headquarters in Riyadh or New Cairo using dual Catalyst 9500 cores, Catalyst 9300 distribution/access stacks, and dual-ISP eBGP edge (STC + Mobily in KSA / WE + Vodafone Business in Egypt).

## Prerequisites & Target Environment

| Requirement | Specification |
|---|---|
| **Hardware / OS** | Cisco Catalyst 9500/9300 & Catalyst 8300 Edge running IOS-XE 17.9+ |
| **Access** | SSHv2 / Console access with TACACS+/RADIUS admin privileges + TFTP/SFTP backup server |
| **Automation** | Python 3.10+ on management jump host (`netmiko` / `textfsm` for compliance audits) |
| **Ports** | TCP 22 (SSH), TCP 179 (BGP), IP Proto 88 (EIGRP) / 89 (OSPF), UDP 1985 (HSRP) |

## Quick-Start Implementation Steps

1. **Clone & Review Parameters:**
   ```bash
   git clone https://github.com/Eng-WaleedHassan/cisco-enterprise-campus-ospf-eigrp-bgp.git
   cd cisco-enterprise-campus-ospf-eigrp-bgp
   ```
2. **Stage & Apply Network/Firewall Configurations:**
   Take a full configuration backup first, update site IPs/ASNs/PSKs in `cisco/access-layer-l2-security.cfg`, `cisco/branch-access-sw-vlans-stp.cfg`, `cisco/core-eigrp-ospf-redistribution.cfg`, and apply during the Friday 02:00–05:00 maintenance window.
3. **Execute Python Tooling / Audits:**
   ```bash
   python3 automation/cisco_compliance_auditor.py
   ```

## Post-Deployment Verification Commands

```bash
show ip ospf neighbor && show ip route summary
show standby brief && show ip bgp summary
show spanning-tree summary && show etherchannel summary
```

## KSA & Egypt Multi-Site Topology & IP Plan

![cisco-enterprise-campus-ospf-eigrp-bgp Topology](docs/images/topology-and-matrix.png)

## Enterprise IP Addressing & VLAN Allocation Plan (KSA & Egypt)

| Site / Segment | Subnet / CIDR | VLAN | Purpose & Security Zone |
|---|---|---|---|
| **Riyadh HQ — Core Servers & AD** | `10.10.10.0/24` | VLAN 10 | Domain Controllers, AD CS PKI, DNS/DHCP, Management |
| **Riyadh HQ — ERP & App Tier** | `10.10.20.0/24` | VLAN 20 | SQL Always On, VMware vCenter, ERP/SharePoint/RDS |
| **Riyadh HQ — Backup & Storage** | `10.10.30.0/24` | VLAN 30 | Veeam v12 Hardened Linux Immutable Repo, iSCSI/vSAN |
| **Cairo Operations / DR Site** | `10.20.10.0/24` | VLAN 10 | Cairo Local DC, Branch File Sync, Secondary Firewall |
| **Regional Branches (Jeddah/Dammam/Alex)** | `10.30.0.0/16` | VLAN 40 | Branch Users, POS/Kiosk, Branch Switching & Wi-Fi |
| **Azure UAE North Hub & Spokes** | `10.100.0.0/16` | Cloud VNet | GatewaySubnet, Azure Firewall, Private Endpoints, AVD |
| **Isolated OT / Medical IoT / Quarantine** | `10.90.0.0/24` | VLAN 90/999 | Zero-Trust Isolated Zone (No Direct Internet Egress) |


## Notion Workspace Integration

Import the bundled `notion/` folder (`notion/Notion-Project-Hub.md` + `notion/implementation-tasks.csv`) directly into **Notion** (*Settings → Import → Markdown & CSV*) for an interactive project hub and task board.

## Author, Services & Direct Contact

**Waleed Abdel Wanis Hassan Hassanin** — *Senior IT Infrastructure & Systems Engineer | Founder of ServaSpace*  
12+ years of hands-on enterprise experience across **Saudi Arabia (Riyadh — Council of Cooperative Societies, 2015–2024; Al Sabiqat Technical Consultant, 2024–Present)** and **Egypt (Cairo — Independent Senior Consultant & Founder of ServaSpace)**.

- **Personal CV & Portfolio Website:** [https://waleedhassan.servaspace.com](https://waleedhassan.servaspace.com) *(Official ATS Executive CV & PDF)*
- **Enterprise IT & Cloud Services:** [https://servaspace.com](https://servaspace.com)
- **WhatsApp (Primary):** [+20 103 7777 823](https://wa.me/201037777823)
- **WhatsApp (Secondary):** [+20 155 44 82 882](https://wa.me/201554482882)
- **LinkedIn:** [https://www.linkedin.com/in/Eng-WaleedHassan](https://www.linkedin.com/in/Eng-WaleedHassan)
- **GitHub:** [https://github.com/Eng-WaleedHassan](https://github.com/Eng-WaleedHassan)
- **Email:** [eng.waleedhassan12@gmail.com](mailto:eng.waleedhassan12@gmail.com)
- **Certifications:** Fortinet NSE 4 FortiOS (2026) | Microsoft SC-300, AZ-104, MD-102 (2026) | Cisco CCNP Enterprise | MCSE (Cloud, Productivity, SharePoint, Server) | MCSA | Veeam & VMware Enterprise Specialist
