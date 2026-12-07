# Milestone 4C2A: monitoring verification and mapping

Enable CYBERCITY_CHECKMK_VERIFICATION_ENABLED only after staging validation.
The registration flag and explicit enrollment policy are also required.
Uses the existing host configuration verification and fresh owned-VM
network checks. Reads pending changes from the dedicated Checkmk site,
and exact-host live service states with checked/last_check fields.
Expected API schemas and timestamp representation must be verified against
the installed Checkmk version. Unexpected responses fail closed.
The pending changes collection is bounded and checks advertised pagination;
a limited-permission account may not expose all pending changes. Use an
account with appropriate site-wide visibility and independently review
the site. No remote discovery or activation requests are sent.

Perform service discovery and activate only reviewed changes in Checkmk's
native interface. Never activate unrelated changes solely for enrollment.
Review in LabTech, verify actual agent identity and monitoring connection,
and save the existing SOC mapping using the signed ten-minute review.
Requires zero observed pending changes and at least one checked service
within 15 minutes. These are observations, not complete health certification.
Existing custom mappings are preserved. No migration. Three focused tests.
Automatic discovery and activation remain separate future work.
