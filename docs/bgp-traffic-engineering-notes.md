# Dual-Homed BGP Traffic Engineering Notes
- **Outbound control**: Use `local-preference` (higher wins, default 100) inbound from ISP-A (`200`) so all internal subnets exit via the primary fiber circuit.
- **Inbound control**: Use `as-path prepend` outbound toward ISP-B so remote internet peers prefer the shorter AS path via ISP-A unless ISP-A drops.
- **Never become a transit AS**: Always apply an outbound `prefix-list` advertising only your own public CIDR block.
