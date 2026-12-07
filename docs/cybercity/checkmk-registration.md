# Milestone 4C1: guarded Checkmk host registration

Disabled by default. Set CYBERCITY_CHECKMK_REGISTRATION_ENABLED = True only
after staging verification. Explicit city Checkmk profile requires
allow_enrollment: True and enrollment_folder: "~city1" (existing non-root
folder; no automatic folder creation). Enable the city enrollment policy.
Use a dedicated automation account, least privilege, verified TLS and site.
The expected API is POST domain-types/host_config/collections/all and GET
objects/host_config/{name}. Verify request/readback shapes, folder encoding,
404 semantics and duplicate creation behavior against the installed site's
REST API documentation before enabling. A 404 is treated as absent only
under the assumption of a correctly configured API/account. Exclusive
maintenance and independent site identity checks are required.

Stable guest IPv4 attestation and live owned VM/NIC observations are required.
Dedicated appliance address is checked separately; connector URL aliases
are not independently proven to address that appliance. Signed ten-minute
review, committed audit claim, unique token digest and fresh checks precede
one create-only request. No automatic retry, replacement, deletion, discovery,
activation, agent installation or SOC mapping. Configuration readback is not
monitoring health. Uncertain/configured attempts block repeats pending
operator reconciliation. External changes may race with checks. Synchronous
provider calls can exceed web worker timeout. Migration 0091 and four focused
tests; actual API and database behavior require staging validation.
