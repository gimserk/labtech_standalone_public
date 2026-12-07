# Milestone 3D2: DNS Resolver review

The readiness page reads the optional pfREST v2 DNS Resolver settings and
host_overrides endpoints with the existing city-scoped HTTPS profile.
Grant only the required GET permissions. See https://pfrest.org/api-docs/
and confirm the installed schema for enable, host, domain, ip and aliases.

The report compares primary and alias names inside the city suffix with the
generated hostname plan. It preserves all existing records; no writes occur.
Candidate matches are not stable IP reservations or runtime DNS verification.
Malformed entries and uncertain pagination cannot establish absence. At most
2,000 overrides are inspected; completeness requires explicit total evidence.
The generated plan itself can be truncated. Domain overrides, custom
configuration and dynamically registered DHCP DNS names are not inspected.

No migration. Four focused tests. Validate the installed API and test from
a city client before using these observations for acceptance.
