# Milestone 3B2B: Experimental automatic DHCP deployment

Disabled by default. Do not enable on a production city before verifying the
installed pfREST schema and performing disposable-firewall acceptance tests.
Set CYBERCITY_DHCP_WRITES_ENABLED = True and add allow_dhcp_write: True to
the specific server-side city profile only after that validation. Grant the
dedicated API credential the minimum DHCP PATCH privilege. The adapter
assumes the installed endpoint accepts a logical id and apply=true in the
PATCH body; verify this contract and actual runtime behavior before enabling.

Apply migration 0084. Generate a fresh proposal, confirm the manual encrypted
backup, conflict inspection and maintenance window, enter the backup reference
and type APPLY DHCP. No raw backup or credential is stored. The audit row is
committed before the write and retains prior and desired primary fields.
A city row lock serializes LabTech deployment claims. A unique token digest
prevents reuse. External edits and other lifecycle actions are not locked.

Only the fixed DHCP endpoint and primary enable/range fields are written.
Afterward the configuration is reread; this is not runtime lease verification.
Ambiguous failures block subsequent automatic deployments. There is deliberately
no automatic retry, rollback, or UI to clear an unresolved deployment yet.
Investigate from the pfSense console, restore the secured backup if required,
and have an authorized site operator reconcile the audit record after verifying
the actual configuration. Do not delete records to bypass the guard.
City deletion is protected while audit records exist.

Run app.test_cybercity_dhcp_deployment and existing DHCP/pfSense tests.
Database concurrency, installed API schema, recovery and actual lease delivery
need further integration tests. The backup reference is an operator attestation,
not verified backup storage. No automatic LAN, WAN or firewall rule changes.
