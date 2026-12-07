# Milestone 3D1: internal DNS namespace

Migration 0085 adds an optional city DNS domain. A superuser can configure it
in city settings; use a unique test suffix such as city1.test or a delegated
domain you control. Do not use .local (mDNS). Duplicate exact city suffixes
are rejected by the form and the planner; overlapping suffixes and concurrent
configuration edits still require operator review.

Infrastructure readiness > Generate hostname plan lists fixed infrastructure
names, building VM names, and registered ESP32 names. Labels derive from
asset names; collisions (including truncation and normalization) are flagged.
Renaming an asset changes its proposed hostname. The inventory is limited to
500 machines and 500 ESP32s, and reports truncation. The gateway is intent;
eligible recent QGA addresses are observations, not reservations. Other
addresses remain unknown. There are no DNS writes, queries, reservations,
or guest hostname changes. No pfREST DNS schema is assumed in this phase.

Next: inspect resolver and existing overrides; require stable IP assignment
and validate from a city client before publishing DNS changes.
Run app.test_cybercity_dns_plan and existing application tests.
