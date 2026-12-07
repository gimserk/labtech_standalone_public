# Milestone 4B1: adoption of already enrolled Wazuh agents

Set CYBERCITY_WAZUH_ADOPTION_ENABLED = True only after staging verification.
Requires explicit per-city connector opt-in, enabled enrollment policy,
dedicated appliance, managed primary attachment, an unassigned running VM,
current stable address attestation, and existing active agent using the
deterministic name. The manager query requires exact unique name, active
status and matching observed IPv4. Confirm agent identity independently
from guest console; name/address can be spoofed and do not prove identity.
Signed review expires after ten minutes and is revalidated before mapping.
Existing bindings are preserved; no agent key is retrieved or persisted.
No remote enrollment, installation, rekey, deletion or lifecycle hook.
Manager authentication uses existing server-side credentials. API filters
and response shape must be tested against the deployed Wazuh version.
No migration; three focused tests. Synchronous provider checks may be slow.
Next: credential-safe guest enrollment and lifecycle reconciliation.
