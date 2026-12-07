# M2B2B: Offline network maintenance and infrastructure IP inspection

Superusers can discover WAN and machine override networks in their forms.
Save the desired policy, stop the target VM, and click Apply network policy.
Building machines must also be unassigned. The explicit POST action checks
ownership, actual stopped status, destination network availability, Proxmox
configuration lock and optimistic digest. It does not delete or start guests.
If a change cannot be confirmed, inspect Proxmox before retrying.

During maintenance, prohibit concurrent power operations in LabTech and
Proxmox; existing lifecycle paths do not all share a common operation lock.
No automatic rollback is attempted on an ambiguous provider response.

Running city services offer Discover LAN IP, a read-only on-demand QGA check.
A pfSense template without QGA support will report unavailable; its WAN IP
is not queried without a managed LAN policy. Observations are not persisted
and do not establish DHCP or physical connectivity. All five roles use the
same city-scoped mechanism.

No migration required. Run app.test_cybercity_network_maintenance and
existing provisioning regressions. Live acceptance is still required.
Additional NIC creation, automatic service IP polling, common lifecycle
locking, DHCP/DNS configuration and network reachability checks remain.
