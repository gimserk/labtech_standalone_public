# Milestone 4D2A: authorized background execution

Migration 0094 adds a persistent job history. Enable both
CYBERCITY_ENROLLMENT_QUEUE_ENABLED and CYBERCITY_ENROLLMENT_WORKER_ENABLED
only after staging validation. Existing city policy, connector-specific
flags, current queue item, running unassigned VM and recent guest address
inventory are required. From the original signed Wazuh or Checkmk review,
select Run in background. The worker revalidates actor, token, VMID, policy
and queue eligibility, then invokes the original guarded execution adapter.
It never creates a new authorization. The ten-minute review expiry still
applies; delayed jobs may expire. Celery receives the signed review, not
connector credentials; protect broker access and disable payload logging.
Job claim is conditional; duplicate deliveries do not execute again.
Durable adapter attempt ledgers still guard remote operations. No retry.
A worker crash may leave queued/running state or a dispatch failure;
inspect job and adapter ledgers before any recovery. No automated recovery
or exclusive student reservation, and state can race with external actions.
Requested/configured is not verified monitoring. Discovery and activation
are not run by this worker. Same-VMID rebuild detection remains pending.
This is operator-authorized execution, not unattended enrollment. Four
focused tests; CI, worker startup and integration testing outstanding.
