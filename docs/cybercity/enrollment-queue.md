# Milestone 4D1: provisioning enrollment work

Migration 0093 adds persistent local work items keyed by machine, VMID and
connector. Enable CYBERCITY_ENROLLMENT_QUEUE_ENABLED=True and the city's
enroll_on_provision policy. After a successful building clone starts, queue
one item per enabled connector. Duplicate callbacks are idempotent at the
database level. The enrollment page also permits an administrator to queue
an existing running VM, or recover a missed queue write. Queue failure is
logged and does not change successful VM provisioning status.

This is an administrator review queue, not a Celery remote enrollment job.
It does not invoke Wazuh, Checkmk, install agents, activate changes, or
automatically assign credentials. Existing approval flows remain intact.
States are derived from local policy, machine status, recent cached IP
and existing mappings; not live health. VMID changes are flagged as
superseded; same-VMID rebuilds require a later generation-aware reset hook.
No guarantee of atomicity between VM start and work creation. No automatic
backfill or retry; use manual queue action if missed. Four focused tests
and updated mocked provisioning tests; CI and live verification outstanding.
