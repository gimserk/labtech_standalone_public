# Milestone 4D3B2A: guarded deletion

Machine deletion acquires a durable maintenance claim, verifies ownership
cluster-wide, rejects locked/template VMs, waits for stop and delete tasks
and confirms VMID absence before deleting the local record and releasing
its VNC reservation. Failures retain the claim for supervised inspection.
A stopped, unallocated machine record may be removed without contacting
Proxmox only when no VMID, port, reset error, student or maintenance is recorded.

City deletion now requires removing every dedicated utility through City
Services and removing all buildings individually. Building deletion requires
removing every machine individually. Protected city audit history is retained.
These are view-level guards, not a global ORM cascade constraint; direct admin
or external provider changes and concurrent creation paths need further review.
Synchronous provider tasks may outlast web timeouts, retaining claims.
Recovery for vm_delete claims is not implemented in this change.
No migrations; three focused tests, execution and staging validation pending.
