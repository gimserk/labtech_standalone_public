# Milestone 3E2: physical network acceptance

Migration 0088 adds operator-recorded acceptance history. Open Infrastructure
readiness > Physical network acceptance. Test on authorized physical devices
and known endpoints; never scan unrelated networks. Record evidence references
rather than passwords, student information or raw packet captures.

Nine checks cover student attachment, address assignment, competing DHCP,
DNS, authorized VM access, isolation, ESP32 attachment, MQTT and application
services. All nine must be reported pass for an operator-reported pass;
any failure dominates, and untested checks leave the run incomplete.
A signed form binds the city, operator and sampled configuration for two hours.
The latest assessment is marked stale after configuration fingerprint changes
or 30 days. External firewall, switch, DHCP, device firmware and guest changes
are not comprehensively captured; rerun after any relevant change.
History is append-only through this UI, not tamper-proof. No network action,
automatic certification, upload, or classroom access enforcement occurs.

Run app.test_cybercity_acceptance and complete the physical checks before
launch. Four focused tests. Production testing remains an operator task.
