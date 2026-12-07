# Milestone 4B2B: Linux helper and attempt ledger

Install deploy/cybercity/labtech-wazuh-enroll as root:root mode 0750 at
/usr/local/sbin/labtech-wazuh-enroll. Requires Python 3, systemd, GNU timeout,
QGA and preinstalled Wazuh agent. Provision /etc/labtech as root-owned
non-writable by other users; populate wazuh-manager with the authorized IPv4
and wazuh-enrollment-ca.pem with the dedicated trusted enrollment CA.
Preconfigure the agent ossec.conf to use only that manager. Stop agent and
ensure clean unregistered template with no client keys or attempt marker.
Inject authd.pass securely per guest, root-owned mode 0640 or 0600; never
bake credentials into clones. Configure manager to require password
authentication, trusted certificate and reject duplicate registration rather
than replacing agents. Verify installed agent-auth CLI and CA trust behavior
on staging; this helper validates CA trust but does not independently pin
a certificate fingerprint. Use dedicated CA and verify the network endpoint.
See https://documentation.wazuh.com/current/user-manual/reference/tools/agent-auth.html
and the official password authentication and manager identity guides.

The helper refuses existing keys and active agent, creates a one-shot marker,
calls agent-auth with CA and no password argv, then starts the agent.
No guest output other than fixed success marker. No package installation,
Windows support or automatic cleanup. The manager must enforce duplicate
protection. An uncertain attempt requires console and manager inspection;
do not remove markers or ledger records as a routine retry mechanism.

Migration 0090 adds a persistent attempt ledger and unique signed-token
digest. A durable transaction commits the attempt before guest invocation.
Requested/applying/uncertain attempts block subsequent attempts for that
machine identity. Successful request is not verified registration; use the
existing adoption workflow. Administrative reconciliation UI remains pending.
Two authorization tests added; helper and concurrency require staging testing.
