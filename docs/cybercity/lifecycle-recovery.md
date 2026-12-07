# Supervised lifecycle recovery (4D3B2B)

Requires both CYBERCITY_MAINTENANCE_RECOVERY_ENABLED and
CYBERCITY_LIFECYCLE_RECOVERY_ENABLED as boolean Django settings.
Use Monitoring enrollment > Machine identities > Review claim recovery.
Only active superusers may review/release. Claims must be at least 30
minutes old, unassigned, on a running/stopped local record, without
outstanding enrollment jobs. Start, stop, backup and restore only.
The review reads owned VM identity, lock status and power state from
Proxmox. The existing ten-minute signed review binds city, actor,
generation, claim digest and evidence; release rechecks under locks,
records the existing immutable-by-workflow audit row and reconciles
local power state. No remote mutation or retry occurs.

The administrator must independently confirm the original request and
all provider tasks have finished. A lock-free VM is not sufficient proof.
Provider reads during the release transaction may delay other operations.
Delete claims are excluded even if the VM exists: absent-VM recovery
requires a distinct audited reservation cleanup. No schema change.
Four focused tests added; CI and live verification outstanding.
