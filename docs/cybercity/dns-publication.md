# Milestone 3D3B: experimental create-only DNS publication

Disabled by default. Set CYBERCITY_DNS_WRITES_ENABLED = True and
allow_dns_write: True in the explicit city profile only after validating
the installed pfREST schema and testing on a disposable firewall.
The assumed POST endpoint is /api/v2/services/dns_resolver/host_override
with host, domain, ip array and apply=true. Verify endpoint, permissions,
response schema, duplicate-name behavior and runtime apply semantics in
the installed package. See https://pfrest.org/api-docs/.

Migration 0087 records publication attempts before the write. The signed
ten-minute review binds the administrator, city, name, address attestation,
configuration fingerprints and target. Each request creates at most one
record. It rechecks the complete sampled override inventory and resolver
state. Existing names are never deliberately patched or deleted.

External changes between read and POST remain possible; exclusive
maintenance is required, and completeness of dynamic/custom DNS is not
established by the API. The backup and maintenance checks are attestations.
An uncertain outcome blocks subsequent DNS publications until an authorized
operator reconciles the record. No automatic retry, rollback or delete.
Configuration readback is not client resolution testing. City deletion is
protected by publication history. Four mocked tests; live schema, database
concurrency and full regression validation remain outstanding.
