# Milestone 4C2B: single-host discovery

Official REST API documentation: https://docs.checkmk.com/latest/en/rest_api.html
documents POST service_discovery_run/actions/start/invoke with host_name and
mode refresh, and 303 for background discovery. This implementation never
follows redirects or claims completion from the response. Refresh may change
service definitions; use only a newly created LabTech-managed host.
Enable CYBERCITY_CHECKMK_DISCOVERY_ENABLED only after confirming installed
site API compatibility and disabling any site rules that automatically
activate changes. Requires registration prerequisites, current matching
host configuration and a configured registration ledger entry.
Signed review, durable attempt claim and unique token digest guard one request.
Previous requested/uncertain/applying attempts block further discovery;
reconciliation UI is pending. No automatic retry, completion polling or
activation. Inspect actual discovery completion and pending changes in
native Checkmk. Activation remains manual: site-wide changes may include
unrelated work even with foreign changes disabled. Migration 0092 and three
focused tests. No live deployment performed.
