# Milestone 3C2: virtual NIC reconciliation

The DHCP inventory now samples the current Proxmox NIC configurations of
owned building VMs and all five infrastructure roles on the managed city
network. Ownership requires the deterministic or exact legacy reset clone
name, unique VMID, matching QEMU type and current config name, and exclusion
of the source template. MAC extraction requires the expected primary
network attachment, no inherited VLAN trunk or mismatched tag, and a
connected NIC. Overrides on other networks are excluded; the firewall WAN
is not inspected for matching LAN leases.

The report distinguishes registered ESP32 MAC matches, owned VM NIC MAC
matches and cached VM IP candidates. Shared MACs, conflicting IP candidates
and historical duplicate lease IPs are advisory signals. No MAC is proof of
guest identity or online presence. No scan or DHCP release is performed.

Inspection is on demand and synchronous, bounded to 100 building clones
plus five appliances, with one cluster inventory request. Slow providers
may require a future background worker and persisted inventory. No migration.
Run app.test_cybercity_device_reconciliation and the existing DHCP tests;
validate current=1 behavior on the installed Proxmox release. Active
competing DHCP detection still requires evidence from the broadcast domain.
