# Milestone 3C1: DHCP lease visibility

On Infrastructure readiness, select Refresh DHCP leases. The optional
pfREST v2 API key requires GET /api/v2/status/dhcp_server/leases permission.
See https://pfrest.org/api-docs/ and the DHCPServerLease model documentation.
Only rows matching the configured logical interface and usable IPv4 subnet
are shown. Lease dates and statuses are provider text, not normalized UTC.

Registered ESP32s are matched by MAC; building VMs are advisory IP matches
against fresh inherited-network QGA observations. No infrastructure VM MAC
inventory exists yet. Static devices and external DHCP server leases may be
missing. Duplicate lease addresses can include historical records; no
active conflict or competing DHCP service is established by this report.

Bounded on-demand inventory, no persistence, no lease release or writes.
The provider can paginate or limit results; this is a sample, not complete
inventory. Validate installed pfREST schema and actual DHCP backend before
using the report for acceptance. No migration. Three focused mocked tests.
