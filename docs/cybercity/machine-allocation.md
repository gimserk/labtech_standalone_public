# Milestone 4D2C2B: shared allocation foundation

Migration 0098 adds a database check constraint forbidding simultaneous
active_user and maintenance_claim, including direct ORM writes. Before
migration inspect existing rows for conflicts and resolve them manually;
migration intentionally fails if conflicts exist. No data is silently changed.

The internal allocation service exposes available_machines, reserve and
release. Reserve uses a row lock and conditional update bound to city,
VMID, generation, running status and maintenance availability. Existing
one-to-one active_user uniqueness prevents one user claiming two machines.
Release checks user, city, VMID and generation; no remote operation.
No student-facing route is exposed: future classroom lab callers must
enforce course membership, scheduling and console authorization. A stale
release for the same user and same generation can still affect a later
reservation; session-specific reservation tokens are a future requirement.

Queue and worker readiness exclude held maintenance claims. This is not
complete lifecycle serialization: existing non-reset machine actions and
external Proxmox changes still require safeguards. Unattended enrollment
remains disabled. Three focused tests; full regression and database
constraint behavior require validation.
