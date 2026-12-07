# Milestone 4D3B1: existing-clone action protection

Existing running/stopped clone start, stop, backup and restore now use a
durable token-bound maintenance claim and verify ownership via cluster
inventory. Proxmox operations wait up to 90 seconds for task completion;
ambiguous failures retain the claim. Restore increments lifecycle
generation and clears cached network evidence before remote rollback.
Machine editing locks its row, and offline network changes reject
maintenance claims. Existing reset and provisioning paths remain intact.

No schema changes. These synchronous administrator requests can exceed
reverse proxy or Gunicorn timeouts: an interrupted request leaves the
claim held. Supervised recovery for vm_* claims is not yet exposed in
the enrollment recovery UI; do not blindly clear them. Delete, city and
building cascade deletion, external Proxmox actions, error-state Start
and city service operations still need comprehensive serialization.
No unattended remote enrollment enabled. Three focused tests added,
not executed here. Verify existing regression tests and staging behavior.
