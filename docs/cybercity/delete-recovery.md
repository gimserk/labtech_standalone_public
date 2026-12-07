# Interrupted deletion recovery: surviving clone

Enable CYBERCITY_DELETE_RECOVERY_ENABLED=True in the environment and
CYBERCITY_MAINTENANCE_RECOVERY_ENABLED=True as a Django setting.
The existing signed recovery review can release a vm_delete claim only
if an owned, unlocked VM still exists, after independent confirmation
that the original request and all provider tasks have ended. It records
audit evidence and reconciles local power state. It does not delete
or retry any VM or free a port.

An absent VM is explicitly distinguished from unavailable provider data.
Neither authorizes cleanup: a limited Proxmox account may not see all
VMs. Preserve the local record, VMID and VNC reservation. Audited
absent-VM cleanup needs stronger provider visibility and reservation
ownership verification; not implemented here. Four focused tests added,
not executed here. No migrations. CI and staging outstanding.


## Milestone 4 operating boundary

Automatic absent-VM reservation cleanup is deferred to Milestone 10.
A retained deletion claim is an intentional quarantine, not permission to
reuse its VMID or port. For an absent VM, an administrator should record
the provider task ID and terminal result, independently verify cluster-wide
inventory with sufficient privileges, check outstanding jobs and all
reservation owners, and escalate to a supervised maintenance procedure.
Do not clear claims or delete database rows by hand as a routine workaround.
If evidence is ambiguous, retain the reservation. No automatic remote retry.

The normal deletion path also rejects malformed inventory rows before local
cleanup. Acceptance requires the deletion guard and recovery tests, enrollment
regression, MariaDB regression, and a disposable staging VM smoke test.
