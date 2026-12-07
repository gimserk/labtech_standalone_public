# City network attachment — milestone 2A

Existing cities default to Keep template networking (no NIC changes).
A superuser can edit the city, select the Proxmox server and network mode,
and discover existing applied networks. Discovery reads node network inventory
with type=any_bridge, including local VNets. It never creates or changes SDN.

SDN VNet and untagged bridge modes require a blank VLAN field. Tagged bridge
mode requires a VLAN-aware bridge and VLAN 1–4094. Select the existing
pfSense LAN NIC (default net1); WAN is not modified. Other city clones use
net0. Source templates must already contain those NICs.

New clones and reset/recovery provisioning validate the selected server and
actual target node before attachment. Only stopped owned clones are rewired;
existing live VMs are not bulk migrated. Additional inherited NICs are left
untouched: review template network topology before classroom use.

Before a reset, verify the target template and network are still available.
Apply the Django migration and run app.test_cybercity_network plus existing
Cyber City provisioning/reset tests. Live-test one disposable clone in each
mode; confirm DHCP, physical network access and isolation manually. API
permissions and VNet visibility vary by Proxmox installation.

Remaining milestone 2 work: per-machine overrides, explicit WAN selection,
address/subnet inventory, QGA IP discovery, overlap and isolation checks,
existing VM migration workflow, and DHCP provider/readiness validation.
This PR is not proof of network isolation or production readiness.
