# Monitoring maintenance claims

Migration 0096 adds a durable claim, operation and acquisition timestamp
to building machines. Wazuh guest enrollment, Checkmk registration and
discovery acquire the claim in the same transaction as their existing
attempt ledger. A conditional update requires running, unassigned,
matching VMID and generation and no previous claim. Revalidation checks
ownership before remote operations. Known pre-invocation rejection and
acknowledged requests release only the matching claim; ambiguous outcomes
and worker crashes retain it. Acknowledged discovery can still run on
Checkmk after local claim release; inspect completion separately.

Normal reset queueing and reset claim reject maintenance or student use.
Machine edit/delete/action views check the claim, but non-reset actions
only perform an initial check, not a fully atomic reservation. Student
assignment, admin writes, direct Proxmox actions and network maintenance
are not comprehensively serialized by this patch. Do not enable unattended
enrollment until all mutating paths cooperate with a common claim. No
automatic expiry, forced release UI or retry; inspect affected machine,
manager and attempt history before any recovery. Three focused tests,
not executed in this change. Existing mapping adoption is read-only remote
and not covered by the claim. No production changes.
