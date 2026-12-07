# Milestone 4D2C2A: maintenance claim recovery

Disabled by default; enable CYBERCITY_MAINTENANCE_RECOVERY_ENABLED after
staging validation. Superuser-only signed review of a claim at least 30
minutes old, with exactly one matching finished attempt and no queued or
running enrollment job. The administrator must independently verify that
the remote operation and worker have stopped and provide a non-secret
inspection reference. Release and audit insertion are atomic, bound to
the claim hash, generation, current attempt evidence and actor. Migration
0097 adds the audit record. No remote calls, no retry, no modification of
attempt status or SOC mappings. Old attempt retry blocks remain effective.

An unfinished applying attempt or stuck worker remains blocked; supervised
reconciliation is a separate task. Age alone never proves safe release.
This workflow is based on administrator attestation, not automatic remote
process verification. Full lifecycle and student allocation serialization
remain incomplete; unattended enrollment remains disabled. Three focused
tests, not executed here. No production changes.
