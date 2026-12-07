# Milestone 3B2A: DHCP change review

The infrastructure readiness page generates a primary LAN DHCP proposal
from fresh read-only pfREST responses. The LAN address, prefix and static
mode must match the city plan. Existing range fields must be recognized
before proposing a new range. Other DHCP providers propose disabling
pfSense DHCP only, never enabling another provider.

Export and secure an encrypted XML backup in pfSense Diagnostics > Backup
& Restore, verify console access, inspect existing leases, reservations,
extra pools and competing DHCP servers, and arrange a maintenance window.
The checkboxes record administrator attestations in the submitted request,
not independently verified evidence or persistent audit records.

The signed proposal is bound to city, administrator, endpoint, logical
interface, observed configuration and intended changes. It expires after
ten minutes. Revalidation reads fresh state and rejects changed plans.
The output is manual change instructions with prior values for rollback.
No PATCH or apply requests are sent. Do not treat revalidation as an
exclusive lock on the firewall; verify settings again before manual edits.

pfREST documents singular PATCH and deferred apply operations:
https://pfrest.org/api-docs/ and https://pfrest.org/SWAGGER_AND_OPENAPI/ .
Automatic writes, durable approval/audit records, encrypted backup handling,
live lease/conflict evidence and recovery verification remain outstanding.
No migration. Run app.test_cybercity_dhcp_change_plan.
