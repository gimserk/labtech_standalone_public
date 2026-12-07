# Milestone 3D3A: stable address attestations and create-only proposals

Migration 0086 adds city-scoped DNS assignment records. Administrators record
an existing static configuration or DHCP reservation, including a non-secret
reference. This is an attestation, not independent verification or a reservation
creation tool. Use addresses outside the dynamic pool; gateway belongs to
pfSense. Database constraints prevent duplicate local addresses, names and
asset assignments. Removing an attestation never deletes DNS.

The preview uses the current hostname plan, city configuration and pfREST
resolver inventory. Changed city settings, renamed assets, conflicts or
disagreeing eligible QGA observations require reconfirmation. Only absent
names in a complete inventory with resolver enabled can be proposed for
creation. Existing records are never proposed for replacement or deletion.
Do not infer completeness of dynamic DHCP names or custom configuration.
No automated writes or guest changes. Before manual creation, recheck the
firewall, verify stable address ownership and test resolution on a city client.

Four focused tests. Live pfREST schema, database and end-to-end behavior
require validation. Next: guarded create-only publication and runtime tests.
