# Multi-Branch IPAM & VLAN Addressing Standard

Every site follows a deterministic second-octet site ID (`10.<SITE_ID>.<VLAN_ID>.0/24`) so any engineer can identify the branch and function from an IP address in two seconds during an incident:

- `10.10.x.x` — Headquarters Datacenter (Riyadh / Cairo Primary Hub)
- `10.11.x.x` — Branch 01
- `10.12.x.x` — Branch 02
- `10.20.x.x` — Azure Hub VNet
- `10.21.x.x` — Azure Production Spoke
- `169.254.10.x` — IPsec Tunnel Point-to-Point Transit Links (`/30`)
