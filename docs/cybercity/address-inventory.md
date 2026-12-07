# Milestone 2B1: Address plan and guest IP inventory

Edit City settings to record an optional IPv4 CIDR, gateway, DHCP provider
and DHCP range. These are desired settings only: no guest or DHCP server
is configured by this change. Duplicate managed network attachments on the
same Proxmox server are rejected by the form, except distinct tagged VLANs.
Separate networks may intentionally use overlapping CIDRs; this is not
proof of physical or routed isolation.

The worker polls running building machines independently of monitor enrollment.
It verifies the current clone's exact identity and uses QGA's read-only
network-get-interfaces endpoint. Managed network mode filters results to the
net0 MAC; an optional city subnet further filters addresses. Missing/stale
observations are not shown as current. QGA-reported IPs are guest claims,
not a network reachability or DHCP lease test.

Apply migrations and restart web, worker and beat. The default-enabled
CYBERCITY_IP_INVENTORY_ENABLED setting can be disabled on large deployments.
The scheduler checks every 60 seconds and dispatches at most 25 stale machines.
Run app.test_cybercity_address_inventory, app.test_cybercity_network and
existing clone reset/provisioning regressions before deployment. Reset clone
naming now matches the deterministic identity required by QGA and provisioning.

Still needed: per-machine NIC overrides, WAN selection, explicit existing
VM network migration, appliance IP inventory, authoritative DHCP/DNS checks,
and live physical/student connectivity tests.
