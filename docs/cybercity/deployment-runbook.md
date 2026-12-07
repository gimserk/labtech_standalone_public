# Cyber City — deployment and acceptance runbook

## Scope and release gate
This runbook covers milestones 1–12. Feature implementation is not a physical acceptance result. Use the administrator-only Acceptance Review in the city's Operations dashboard; checklist v2 requires all 17 checks to pass with actual evidence. Do not enter credentials, private student data or raw sensitive logs. Record revision, date, operator, test asset and sanitized evidence reference. Reassess after configuration changes or 30 days. The configuration fingerprint is a change detector, not a complete attestation of external provider configuration.

Milestones 8–10 remain partial: student console/session revocation is not established, student-attributed machine evidence and automated practical grading are deferred, and independent backup creation/restore is not integrated into the released web workflow. The separate native backup branch is not a deployed capability. Local VM snapshots do not protect against storage loss.

## 1. Prepare a staging environment
- Use a supported Python version and the project's pinned dependencies. Use Python 3.12 or 3.13 where the current dependency set supports it; do not force unsupported PyO3 builds on Python 3.14.
- Use an isolated database, Redis/broker and media directory, with separate credentials. Never point test commands at production infrastructure. Disable real hardware command dispatch and use mock/test provider credentials or a dedicated disposable test city.
- Verify the deployment revision, configuration and service account permissions. Back up the database, media, configuration/secrets and independent VM backups using the site's approved encrypted backup process. Verify the ability to restore them before production migration.
- Use the existing LabTech installation/update procedure, not a separate Cyber City installer. Run commands from the installed project root with the deployment virtualenv and intended environment loaded.

## 2. Regression and migration gate
In staging, run:
```sh
git rev-parse HEAD
python --version
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --plan
python manage.py test app --pattern 'test_cybercity*.py' --noinput
python manage.py test app --noinput
```
Use the project's configured disposable test database; verify that test settings cannot reach production providers. Retain logs and investigate any nonzero exit. Do not use --fake to bypass migration differences. Run the approved deployment migration procedure only after reviewing the plan and backup. Restart application, workers and the single Celery Beat scheduler through the existing deployment process. Confirm application and worker logs and health. Never claim regression success without actual output.

## 3. Configure infrastructure
- Proxmox: register server endpoint and dedicated least-privilege credentials; verify TLS trust, QEMU template identity, node, available storage, VMID reservations and console allocations. Verify guest agent installation and template network compatibility. Use disposable clones for tests.
- City networking: configure the intended SDN/VLAN/bridge, subnet and gateway. Confirm physical switch/AP attachment and authorized management separation. Validate pfSense LAN/WAN configuration and DHCP authority before enabling DHCP. Check lease renewal, static assignments, DNS resolution and isolation from a real client. Do not deploy competing DHCP services.
- City Services: provision pfSense, control/MQTT, management, Wazuh and Checkmk as applicable. Verify actual application health rather than VM power state alone. Configure city-specific monitoring connectors and credentials; verify no cross-city results. Use the enrollment workspace for reviewed agent registration; never bypass maintenance claims.
- Building VMs: create buildings, select QEMU templates, provision machines and verify expected clone ownership, network attachment and guest agent observations. Review monitor definitions and intended target actions. Verify a benign event on a disposable asset before enabling physical responses.
- ESP32: register the actual device MAC in the intended building; use unique enrollment credentials and authenticated MQTT with TLS where configured. Verify device-specific topics, firmware version, command acknowledgment and reconnect behavior. Test with a harmless LED and disconnected hazardous loads. Do not infer GPIO safety from a firmware report. Confirm safe output behavior during network loss and restore normal state.
- Course workflow: bind published SOC scenarios to assignments and intended teams. Verify course enrollment, student submission, instructor feedback, and explicit grade reconciliation. Do not overwrite existing grades or attribute shared machine observations to individual students.

## 4. Keep pilot features gated
Keep CYBERCITY_COURSE_RESERVATIONS_ENABLED and CYBERCITY_COURSE_RESERVATION_EXPIRY_ENABLED false in production pending session revocation acceptance. Refer to [reservation pilot](reservation-pilot.md). Local database expiry is not Guacamole session termination. Do not enable automated practical grading using shared monitoring data. Keep optional command dispatch, enrollment and recovery feature flags disabled until their specific acceptance procedures pass. Review current settings and environment with the deployment owner rather than replacing all values.

## 5. Operations and recovery
Open city management > Operations dashboard. Review recorded VM state, unresolved SOC alerts, maintenance claims, device freshness, expired reservations and monitor errors. Refresh recorded state; use provider consoles and approved live inspection to confirm incidents. A missing report is not proof of outage.
Use Recovery inventory to inspect snapshots and candidate backups for an owned building VM. VMID matches do not establish backup provenance. Verify independent backup ownership, storage and restoration with the Proxmox administrator. Restore only to a disposable, isolated destination during the drill; do not overwrite a production VM. Verify identity, isolation, guest services and monitoring before returning any recovered asset to service.
For uncertain lifecycle actions use the existing [supervised lifecycle recovery](lifecycle-recovery.md) process; never clear reservations or maintenance claims solely because a request timed out. Inspect provider task history. Keep the separate native backup feature unmerged until reviewed and tested.

## 6. Physical acceptance and sign-off
Open Operations dashboard > Acceptance Review as an administrator. Perform every current checklist item on approved assets. Record pass/fail and sanitized evidence or mark Not tested. The latest result must reflect the current checklist and configuration; no automatic certificate is issued. A failed or incomplete check blocks full physical acceptance. For deliberately disabled pilot features, record the disabled configuration and tested denial, not an assertion that the deferred feature works.
Record deployment revision, test log locations, city name, operator, outstanding issues, owners and corrective actions in the site change record. Reassess after fixes. The software handoff can be complete while physical acceptance remains pending.

## 7. Incident and rollback
Stop new allocations and physical command dispatch through approved operational controls if unsafe behavior is observed. Preserve logs, task history and database reservations. Isolate affected hardware or test network using site procedures. Do not retry destructive operations blindly. If release rollback is necessary, coordinate code, database and media restoration with the database and infrastructure owners; do not blindly reverse migrations. Verify unrelated cities and student data remain unaffected. Repeat acceptance checks before reopening.
