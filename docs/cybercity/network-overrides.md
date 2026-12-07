# Milestone 2B2a: Network overrides and firewall WAN

Superusers can specify a building machine's existing NIC and optional SDN,
tagged bridge or untagged bridge override on the city Proxmox server.
Inherit remains the default. City settings also support an explicit pfSense
WAN network and NIC, independently of the managed LAN. Existing template
WAN remains the default. Names are entered from the network inventory
discovered in City settings; destination node validation occurs at provisioning.

WAN and LAN must not use the same NIC or identical network/tag. Both managed
firewall NIC changes are submitted together on a stopped owned clone.
No running VM is automatically rewired. Machine overrides apply on subsequent
clone provisioning or reset, not merely saving the form. QGA inventory follows
the selected NIC and does not filter override addresses by the primary subnet.

Apply migration 0083 and run provisioning, addressing and override tests.
Existing VM reassignment, dedicated appliance address inventory, additional
NICs and live reachability validation are remaining work. Verify actual
Proxmox networks and pfSense interface assignments before deployment.
