# Milestone 4D3A: periodic local readiness assessment

Migration 0099 stores a timestamp, state and reason on enrollment work.
Enable CYBERCITY_ENROLLMENT_READINESS_ENABLED in the worker and Beat
environment after staging. One Beat schedules a bounded batch of 25
current work items per minute; each item is reassessed no more frequently
than five minutes. Older generations are excluded from periodic polling;
the existing queue displays superseded status.

The worker checks local policy, configured connector, guest eligibility,
maintenance, existing mappings and attempt/job history, cached IP
observations and stable address assignments. It performs no Proxmox,
Wazuh or Checkmk requests. It cannot authorize or execute remote enrollment.
Review_ready means local prerequisites only. Actual enrollment still
requires fresh signed live preflight and administrator approval. Stored
assessments can become stale; display timestamp and current queue state.
No automatic retries, backfill, or unattended remote enrollment. Three
focused tests added; CI and staging validation outstanding.
