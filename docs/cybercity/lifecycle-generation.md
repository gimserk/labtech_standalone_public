# Milestone 4D2B: lifecycle generation protection

Migration 0095 adds a local generation counter to building machines and
enrollment work/jobs. Existing records start at zero. Successful building
provisioning increments the counter atomically with the running transition;
the reset claim increments before destructive replacement, even if reset
fails. Both clear guest address observations and outstanding inventory claims.
IP inventory writes additionally check the generation. Enrollment review
fingerprints now include generation, invalidating older signed reviews.
Queue identity includes generation; a same-VMID rebuild supersedes old work.
Background jobs check generation before adapter execution; adapter review
revalidation checks it again. Existing monitoring mappings and attempt
ledgers are deliberately retained and can block new enrollment until
reconciled. No automatic agent replacement, no remote writes added.

This covers the normal LabTech building provision and clone reset paths.
External Proxmox rebuilds or other manual database changes are not detected.
This is not an exclusive maintenance lease: student allocation or reset
could still race after the final remote preflight. Unattended enrollment
must remain disabled pending exclusive lifecycle claims and reconciliation.
Existing queued jobs signed before deployment will fail review validation.
Tests cover same-VMID supersession and provisioning invalidation; full
regression and live validation remain necessary.
