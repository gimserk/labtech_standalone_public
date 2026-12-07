# Milestone 3A: Read-only infrastructure readiness

Open a city as a superuser and select Infrastructure readiness, then Run
readiness checks. The default GET page does not contact Proxmox. The CSRF
protected POST requests a read-only assessment of five configured service VMs.
It verifies ownership, power, managed NIC attachment and guest IP evidence.
The pfSense gateway address is compared with the intended gateway where a
managed WAN and LAN can both be verified. No firewall changes are made.

The assessment also compares recent eligible inherited-network building IP
observations with service observations to flag possible duplicate addresses.
The scan is bounded to 500 running building records. Missing evidence never
becomes a successful test. A valid address plan does not verify DHCP service.

DNS, competing DHCP servers, physical ESP32/student connectivity, routing,
firewall policy and appliance application health remain unverified. QGA
availability depends on the appliance template. The request is synchronous;
large/slow provider responses may require a later worker-based workflow.

No migration. Run app.test_cybercity_infrastructure_readiness and existing
network/provisioning tests, then validate against a disposable city.
