# Milestone 3B1: pfSense configuration review

This optional adapter targets the community-maintained pfREST v2 package,
not an assumed built-in CE API. Install a version compatible with the
golden template and restrict API access to the LabTech management network.
See https://pfrest.org/INSTALL_AND_CONFIG/ and
https://pfrest.org/AUTHENTICATION_AND_AUTHORIZATION/ . Use a dedicated API
key with GET privileges for interface and DHCP server inspection only.
Keep login protection enabled. Do not expose the API to student networks.

Configure the existing deployment settings module with explicit per-city
profiles. Example (the environment variable must exist on the web process):

    import os
    CYBERCITY_PFSENSE_CONNECTIONS = {
        1: {
            'url': 'https://firewall-city1.example.internal',
            'api_key': os.environ['CITY1_PFSENSE_API_KEY'],
            'lan_interface': 'lan',
            'ca_bundle': '/etc/ssl/certs/city1-ca.pem',
        },
    }

Use a certificate matching the configured origin. The CA bundle is optional
when the normal trust store suffices. No insecure TLS switch or shared
global credential fallback exists. The operator must verify that each
configured origin is its dedicated city appliance; duplicate origins are
rejected but DNS aliases cannot establish distinct appliance identity.

Open Infrastructure readiness, then Review firewall configuration.
The adapter performs fixed GET requests to /api/v2/interface and
/api/v2/services/dhcp_server using the configured logical LAN ID. It
compares allowlisted LAN static IPv4 address, prefix and primary DHCP
enable/range fields; no writes or full config downloads occur.
Check the installed package's OpenAPI schema at /api/v2/schema/openapi
before deployment. Unsupported schemas and unavailable responses fail closed.

Before future configuration writes, export an encrypted pfSense XML backup
using Diagnostics > Backup & Restore and validate restore procedures:
https://docs.netgate.com/pfsense/en/latest/backup/configuration.html .
This change does not automate backups, lease verification, DNS, additional
pools, runtime DHCP state or configuration application. No migration.
Run app.test_cybercity_pfsense and live-test a disposable firewall.
