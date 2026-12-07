# Milestone 4B2A: preinstalled guest enrollment helper contract

This PR adds the orchestration interface, not the helper itself. Do not enable
CYBERCITY_WAZUH_GUEST_ENROLLMENT_ENABLED until a trusted helper has been
installed and tested in the Linux template. Requires preinstalled Wazuh,
QGA, GNU timeout, and root-owned /usr/local/sbin/labtech-wazuh-enroll.
The helper must accept only --manager IPv4 and --agent-name deterministic
identity, validate against trusted locally provisioned manager configuration,
require authenticated TLS enrollment, refuse existing client keys or existing
registration and be idempotent. Secrets must stay in root-only guest files,
never argv, stdout, API response or template images. Use per-guest secure
provisioning rather than cloning shared secrets. On successful request print
exactly LABTECH_WAZUH_ENROLLMENT_REQUESTED; do not print credentials.

The orchestrator validates dedicated Wazuh appliance and guest addresses
against current stable attestations, verifies owned VM and NIC, and requires
signed operator confirmation. The helper is invoked synchronously; a timeout
is uncertain. Existing mappings block invocation. The helper must provide
replay/idempotency protection; signed review alone is not single-use.
No durable attempt history yet, no automated retry, no automatic mapping,
no agent package installation, no Windows support. Use existing Wazuh adoption
after independently verifying identity and active status. Do not enable
until helper and staging checks are complete. Three focused tests.
