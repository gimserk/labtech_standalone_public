# Milestone 4A: monitoring enrollment policy and identity

Migration 0089 adds one policy per city, disabled by default. Open
Infrastructure readiness > Monitoring enrollment. The explicit
CYBERCITY_SOC_CONNECTIONS city connector must include allow_enrollment: True
before enabling the corresponding policy. Legacy fallback is prohibited for
enrollment. Duplicate endpoint configuration is rejected; DNS aliases and
actual appliance ownership still require independent verification.
A dedicated running appliance record and managed network are required.

Stable proposed agent and host identities are cc-<city PK>-vm-<machine PK>.
They survive VMID and asset-name changes, but are scoped to this LabTech
database; do not share a monitoring server across installations without an
additional namespace. Existing custom mappings are preserved. Eligibility is
based on saved state, not live clone verification or guest network checks.
Inventory is capped at 500 machines. No credentials are shown in the UI.

Lifecycle switches are stored intent only; no external writes, installation,
agent registration, task dispatch or reset hooks are implemented here.
Next: dedicated Wazuh enrollment adapter, credential-safe guest enrollment,
Checkmk registration, then verified lifecycle hooks. Four focused tests.
