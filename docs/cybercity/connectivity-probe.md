# Milestone 3E1: inside-city connectivity probe

Disabled by default. Set CYBERCITY_CONNECTIVITY_PROBES_ENABLED = True only
on a controlled deployment after validating QGA guest-exec. Choose a dedicated
unassigned Linux building VM with Python 3, GNU timeout and QGA. The managed
primary NIC and guest IPv4 must match the city network. The operator must
reserve this VM for maintenance; active_user checks are not an exclusive
reservation or proof that no person is using it.

Targets are restricted to stable, current infrastructure DNS attestations.
Probe TCP 22 for management, 443 for Wazuh and Checkmk, and configured MQTT
port for control; firewall gets DNS only. These are default expectations,
not proof of actual service port configuration. DNS uses the guest's normal
IPv4 resolver. Fixed argv and fixed Python program, no arbitrary shell,
no port scans, no external targets selected by the request. At most five
checks with a guest timeout. Guest output is bounded. This synchronous
request may exceed web worker timeouts on slow providers; move to a worker
before larger rollout. Guest reports can be influenced by guest operators.

Physical acceptance still requires a real student client, ESP32 enrollment
and MQTT test, DHCP lease renewal and competing server inspection. TCP
success is not TLS or application-level validation. No migration. Four
focused tests. Validate actual Proxmox response envelopes on staging.
