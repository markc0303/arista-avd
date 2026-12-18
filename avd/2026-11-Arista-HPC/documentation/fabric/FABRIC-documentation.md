# FABRIC

## Table of Contents

- [Fabric Switches and Management IP](#fabric-switches-and-management-ip)
  - [Fabric Switches with inband Management IP](#fabric-switches-with-inband-management-ip)
- [Fabric Topology](#fabric-topology)
- [Fabric IP Allocation](#fabric-ip-allocation)
  - [Fabric Point-To-Point Links](#fabric-point-to-point-links)
  - [Point-To-Point Links Node Allocation](#point-to-point-links-node-allocation)
  - [Loopback Interfaces (BGP EVPN Peering)](#loopback-interfaces-bgp-evpn-peering)
  - [Loopback0 Interfaces Node Allocation](#loopback0-interfaces-node-allocation)
  - [VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)](#vtep-loopback-vxlan-tunnel-source-interfaces-vteps-only)
  - [VTEP Loopback Node allocation](#vtep-loopback-node-allocation)

## Fabric Switches and Management IP

| POD | Type | Node | Management IP | Platform | Provisioned in CloudVision | Serial Number |
| --- | ---- | ---- | ------------- | -------- | -------------------------- | ------------- |
| FABRIC | l3leaf | n3-ethf-br01 | 10.219.32.50/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-br02 | 10.219.32.51/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf01 | 10.219.32.4/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf02 | 10.219.32.5/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf03 | 10.219.32.6/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf04 | 10.219.32.7/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf05 | 10.219.32.8/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf06 | 10.219.32.9/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf07 | 10.219.32.10/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf08 | 10.219.32.11/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf09 | 10.219.32.12/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf10 | 10.219.32.13/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf11 | 10.219.32.14/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf12 | 10.219.32.15/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf13 | 10.219.32.16/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf14 | 10.219.32.17/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf15 | 10.219.32.18/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf16 | 10.219.32.19/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf17 | 10.219.32.20/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf18 | 10.219.32.21/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf19 | 10.219.32.22/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf20 | 10.219.32.23/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf21 | 10.219.32.24/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf22 | 10.219.32.25/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf23 | 10.219.32.26/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf24 | 10.219.32.27/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf25 | 10.219.32.28/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf26 | 10.219.32.29/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf27 | 10.219.32.30/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf28 | 10.219.32.31/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf29 | 10.219.32.32/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf30 | 10.219.32.33/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf31 | 10.219.32.34/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf32 | 10.219.32.35/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf33 | 10.219.32.36/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf34 | 10.219.32.37/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf35 | 10.219.32.38/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf36 | 10.219.32.39/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf37 | 10.219.32.40/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf38 | 10.219.32.41/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf39 | 10.219.32.42/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf40 | 10.219.32.43/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf41 | 10.219.32.44/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf42 | 10.219.32.45/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf43 | 10.219.32.46/22 | 7050X3 | Provisioned | - |
| FABRIC | l3leaf | n3-ethf-lf44 | 10.219.32.47/22 | 7050X3 | Provisioned | - |
| FABRIC | spine | n3-ethf-sp01 | 10.219.32.1/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | spine | n3-ethf-sp02 | 10.219.32.2/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | spine | n3-ethf-sp03 | 10.219.32.3/22 | 7060DX5-64 | Provisioned | - |
| FABRIC | l3leaf | n3-eths-lf01 | 10.219.32.48/22 | 7050CX3 | Provisioned | - |
| FABRIC | l3leaf | n3-eths-lf02 | 10.219.32.49/22 | 7050CX3 | Provisioned | - |

> Provision status is based on Ansible inventory declaration and do not represent real status from CloudVision.

### Fabric Switches with inband Management IP

| POD | Type | Node | Management IP | Inband Interface |
| --- | ---- | ---- | ------------- | ---------------- |

## Fabric Topology

| Type | Node | Node Interface | Peer Type | Peer Node | Peer Interface |
| ---- | ---- | -------------- | --------- | --------- | -------------- |
| l3leaf | n3-ethf-br01 | Ethernet31/1 | mlag_peer | n3-ethf-br02 | Ethernet31/1 |
| l3leaf | n3-ethf-br01 | Ethernet32/1 | mlag_peer | n3-ethf-br02 | Ethernet32/1 |
| l3leaf | n3-ethf-br01 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet58/5 |
| l3leaf | n3-ethf-br01 | Ethernet52/1 | spine | n3-ethf-sp02 | Ethernet58/5 |
| l3leaf | n3-ethf-br02 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet60/3 |
| l3leaf | n3-ethf-br02 | Ethernet52/1 | spine | n3-ethf-sp02 | Ethernet60/3 |
| l3leaf | n3-ethf-lf01 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet1/1 |
| l3leaf | n3-ethf-lf01 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet2/1 |
| l3leaf | n3-ethf-lf01 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet3/1 |
| l3leaf | n3-ethf-lf01 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet4/1 |
| l3leaf | n3-ethf-lf01 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet1/1 |
| l3leaf | n3-ethf-lf01 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet2/1 |
| l3leaf | n3-ethf-lf01 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet3/1 |
| l3leaf | n3-ethf-lf01 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet4/1 |
| l3leaf | n3-ethf-lf01 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet1/1 |
| l3leaf | n3-ethf-lf01 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet2/1 |
| l3leaf | n3-ethf-lf01 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet3/1 |
| l3leaf | n3-ethf-lf01 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet4/1 |
| l3leaf | n3-ethf-lf01 | Ethernet63/1 | mlag_peer | n3-ethf-lf02 | Ethernet63/1 |
| l3leaf | n3-ethf-lf01 | Ethernet64/1 | mlag_peer | n3-ethf-lf02 | Ethernet64/1 |
| l3leaf | n3-ethf-lf02 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet5/1 |
| l3leaf | n3-ethf-lf02 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet6/1 |
| l3leaf | n3-ethf-lf02 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet7/1 |
| l3leaf | n3-ethf-lf02 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet8/1 |
| l3leaf | n3-ethf-lf02 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet5/1 |
| l3leaf | n3-ethf-lf02 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet6/1 |
| l3leaf | n3-ethf-lf02 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet7/1 |
| l3leaf | n3-ethf-lf02 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet8/1 |
| l3leaf | n3-ethf-lf02 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet5/1 |
| l3leaf | n3-ethf-lf02 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet6/1 |
| l3leaf | n3-ethf-lf02 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet7/1 |
| l3leaf | n3-ethf-lf02 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet8/1 |
| l3leaf | n3-ethf-lf03 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet9/1 |
| l3leaf | n3-ethf-lf03 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet10/1 |
| l3leaf | n3-ethf-lf03 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet11/1 |
| l3leaf | n3-ethf-lf03 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet12/1 |
| l3leaf | n3-ethf-lf03 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet9/1 |
| l3leaf | n3-ethf-lf03 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet10/1 |
| l3leaf | n3-ethf-lf03 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet11/1 |
| l3leaf | n3-ethf-lf03 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet12/1 |
| l3leaf | n3-ethf-lf03 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet9/1 |
| l3leaf | n3-ethf-lf03 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet10/1 |
| l3leaf | n3-ethf-lf03 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet11/1 |
| l3leaf | n3-ethf-lf03 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet12/1 |
| l3leaf | n3-ethf-lf03 | Ethernet63/1 | mlag_peer | n3-ethf-lf04 | Ethernet63/1 |
| l3leaf | n3-ethf-lf03 | Ethernet64/1 | mlag_peer | n3-ethf-lf04 | Ethernet64/1 |
| l3leaf | n3-ethf-lf04 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet13/1 |
| l3leaf | n3-ethf-lf04 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet14/1 |
| l3leaf | n3-ethf-lf04 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet15/1 |
| l3leaf | n3-ethf-lf04 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet16/1 |
| l3leaf | n3-ethf-lf04 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet13/1 |
| l3leaf | n3-ethf-lf04 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet14/1 |
| l3leaf | n3-ethf-lf04 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet15/1 |
| l3leaf | n3-ethf-lf04 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet16/1 |
| l3leaf | n3-ethf-lf04 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet13/1 |
| l3leaf | n3-ethf-lf04 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet14/1 |
| l3leaf | n3-ethf-lf04 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet15/1 |
| l3leaf | n3-ethf-lf04 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet16/1 |
| l3leaf | n3-ethf-lf05 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet17/1 |
| l3leaf | n3-ethf-lf05 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet18/1 |
| l3leaf | n3-ethf-lf05 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet19/1 |
| l3leaf | n3-ethf-lf05 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet20/1 |
| l3leaf | n3-ethf-lf05 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet17/1 |
| l3leaf | n3-ethf-lf05 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet18/1 |
| l3leaf | n3-ethf-lf05 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet19/1 |
| l3leaf | n3-ethf-lf05 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet20/1 |
| l3leaf | n3-ethf-lf05 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet17/1 |
| l3leaf | n3-ethf-lf05 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet18/1 |
| l3leaf | n3-ethf-lf05 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet19/1 |
| l3leaf | n3-ethf-lf05 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet20/1 |
| l3leaf | n3-ethf-lf05 | Ethernet63/1 | mlag_peer | n3-ethf-lf06 | Ethernet63/1 |
| l3leaf | n3-ethf-lf05 | Ethernet64/1 | mlag_peer | n3-ethf-lf06 | Ethernet64/1 |
| l3leaf | n3-ethf-lf06 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet21/1 |
| l3leaf | n3-ethf-lf06 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet22/1 |
| l3leaf | n3-ethf-lf06 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet23/1 |
| l3leaf | n3-ethf-lf06 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet24/1 |
| l3leaf | n3-ethf-lf06 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet21/1 |
| l3leaf | n3-ethf-lf06 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet22/1 |
| l3leaf | n3-ethf-lf06 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet23/1 |
| l3leaf | n3-ethf-lf06 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet24/1 |
| l3leaf | n3-ethf-lf06 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet21/1 |
| l3leaf | n3-ethf-lf06 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet22/1 |
| l3leaf | n3-ethf-lf06 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet23/1 |
| l3leaf | n3-ethf-lf06 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet24/1 |
| l3leaf | n3-ethf-lf07 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet25/1 |
| l3leaf | n3-ethf-lf07 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet26/1 |
| l3leaf | n3-ethf-lf07 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet27/1 |
| l3leaf | n3-ethf-lf07 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet28/1 |
| l3leaf | n3-ethf-lf07 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet25/1 |
| l3leaf | n3-ethf-lf07 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet26/1 |
| l3leaf | n3-ethf-lf07 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet27/1 |
| l3leaf | n3-ethf-lf07 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet28/1 |
| l3leaf | n3-ethf-lf07 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet25/1 |
| l3leaf | n3-ethf-lf07 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet26/1 |
| l3leaf | n3-ethf-lf07 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet27/1 |
| l3leaf | n3-ethf-lf07 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet28/1 |
| l3leaf | n3-ethf-lf07 | Ethernet63/1 | mlag_peer | n3-ethf-lf08 | Ethernet63/1 |
| l3leaf | n3-ethf-lf07 | Ethernet64/1 | mlag_peer | n3-ethf-lf08 | Ethernet64/1 |
| l3leaf | n3-ethf-lf08 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet29/1 |
| l3leaf | n3-ethf-lf08 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet30/1 |
| l3leaf | n3-ethf-lf08 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet31/1 |
| l3leaf | n3-ethf-lf08 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet32/1 |
| l3leaf | n3-ethf-lf08 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet29/1 |
| l3leaf | n3-ethf-lf08 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet30/1 |
| l3leaf | n3-ethf-lf08 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet31/1 |
| l3leaf | n3-ethf-lf08 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet32/1 |
| l3leaf | n3-ethf-lf08 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet29/1 |
| l3leaf | n3-ethf-lf08 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet30/1 |
| l3leaf | n3-ethf-lf08 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet31/1 |
| l3leaf | n3-ethf-lf08 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet32/1 |
| l3leaf | n3-ethf-lf09 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet33/1 |
| l3leaf | n3-ethf-lf09 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet34/1 |
| l3leaf | n3-ethf-lf09 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet35/1 |
| l3leaf | n3-ethf-lf09 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet36/1 |
| l3leaf | n3-ethf-lf09 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet33/1 |
| l3leaf | n3-ethf-lf09 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet34/1 |
| l3leaf | n3-ethf-lf09 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet35/1 |
| l3leaf | n3-ethf-lf09 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet36/1 |
| l3leaf | n3-ethf-lf09 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet33/1 |
| l3leaf | n3-ethf-lf09 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet34/1 |
| l3leaf | n3-ethf-lf09 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet35/1 |
| l3leaf | n3-ethf-lf09 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet36/1 |
| l3leaf | n3-ethf-lf09 | Ethernet63/1 | mlag_peer | n3-ethf-lf10 | Ethernet63/1 |
| l3leaf | n3-ethf-lf09 | Ethernet64/1 | mlag_peer | n3-ethf-lf10 | Ethernet64/1 |
| l3leaf | n3-ethf-lf10 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet37/1 |
| l3leaf | n3-ethf-lf10 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet38/1 |
| l3leaf | n3-ethf-lf10 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet39/1 |
| l3leaf | n3-ethf-lf10 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet40/1 |
| l3leaf | n3-ethf-lf10 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet37/1 |
| l3leaf | n3-ethf-lf10 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet38/1 |
| l3leaf | n3-ethf-lf10 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet39/1 |
| l3leaf | n3-ethf-lf10 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet40/1 |
| l3leaf | n3-ethf-lf10 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet37/1 |
| l3leaf | n3-ethf-lf10 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet38/1 |
| l3leaf | n3-ethf-lf10 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet39/1 |
| l3leaf | n3-ethf-lf10 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet40/1 |
| l3leaf | n3-ethf-lf11 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet41/1 |
| l3leaf | n3-ethf-lf11 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet42/1 |
| l3leaf | n3-ethf-lf11 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet43/1 |
| l3leaf | n3-ethf-lf11 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet44/1 |
| l3leaf | n3-ethf-lf11 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet41/1 |
| l3leaf | n3-ethf-lf11 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet42/1 |
| l3leaf | n3-ethf-lf11 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet43/1 |
| l3leaf | n3-ethf-lf11 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet44/1 |
| l3leaf | n3-ethf-lf11 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet41/1 |
| l3leaf | n3-ethf-lf11 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet42/1 |
| l3leaf | n3-ethf-lf11 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet43/1 |
| l3leaf | n3-ethf-lf11 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet44/1 |
| l3leaf | n3-ethf-lf11 | Ethernet63/1 | mlag_peer | n3-ethf-lf12 | Ethernet63/1 |
| l3leaf | n3-ethf-lf11 | Ethernet64/1 | mlag_peer | n3-ethf-lf12 | Ethernet64/1 |
| l3leaf | n3-ethf-lf12 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet45/1 |
| l3leaf | n3-ethf-lf12 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet46/1 |
| l3leaf | n3-ethf-lf12 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet47/1 |
| l3leaf | n3-ethf-lf12 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet48/1 |
| l3leaf | n3-ethf-lf12 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet45/1 |
| l3leaf | n3-ethf-lf12 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet46/1 |
| l3leaf | n3-ethf-lf12 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet47/1 |
| l3leaf | n3-ethf-lf12 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet48/1 |
| l3leaf | n3-ethf-lf12 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet45/1 |
| l3leaf | n3-ethf-lf12 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet46/1 |
| l3leaf | n3-ethf-lf12 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet47/1 |
| l3leaf | n3-ethf-lf12 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet48/1 |
| l3leaf | n3-ethf-lf13 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet49/1 |
| l3leaf | n3-ethf-lf13 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet50/1 |
| l3leaf | n3-ethf-lf13 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet51/1 |
| l3leaf | n3-ethf-lf13 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet52/1 |
| l3leaf | n3-ethf-lf13 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet49/1 |
| l3leaf | n3-ethf-lf13 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet50/1 |
| l3leaf | n3-ethf-lf13 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet51/1 |
| l3leaf | n3-ethf-lf13 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet52/1 |
| l3leaf | n3-ethf-lf13 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet49/1 |
| l3leaf | n3-ethf-lf13 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet50/1 |
| l3leaf | n3-ethf-lf13 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet51/1 |
| l3leaf | n3-ethf-lf13 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet52/1 |
| l3leaf | n3-ethf-lf13 | Ethernet63/1 | mlag_peer | n3-ethf-lf14 | Ethernet63/1 |
| l3leaf | n3-ethf-lf13 | Ethernet64/1 | mlag_peer | n3-ethf-lf14 | Ethernet64/1 |
| l3leaf | n3-ethf-lf14 | Ethernet51/1 | spine | n3-ethf-sp01 | Ethernet53/1 |
| l3leaf | n3-ethf-lf14 | Ethernet52/1 | spine | n3-ethf-sp01 | Ethernet54/1 |
| l3leaf | n3-ethf-lf14 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet55/1 |
| l3leaf | n3-ethf-lf14 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet56/1 |
| l3leaf | n3-ethf-lf14 | Ethernet55/1 | spine | n3-ethf-sp02 | Ethernet53/1 |
| l3leaf | n3-ethf-lf14 | Ethernet56/1 | spine | n3-ethf-sp02 | Ethernet54/1 |
| l3leaf | n3-ethf-lf14 | Ethernet57/1 | spine | n3-ethf-sp02 | Ethernet55/1 |
| l3leaf | n3-ethf-lf14 | Ethernet58/1 | spine | n3-ethf-sp02 | Ethernet56/1 |
| l3leaf | n3-ethf-lf14 | Ethernet59/1 | spine | n3-ethf-sp03 | Ethernet53/1 |
| l3leaf | n3-ethf-lf14 | Ethernet60/1 | spine | n3-ethf-sp03 | Ethernet54/1 |
| l3leaf | n3-ethf-lf14 | Ethernet61/1 | spine | n3-ethf-sp03 | Ethernet55/1 |
| l3leaf | n3-ethf-lf14 | Ethernet62/1 | spine | n3-ethf-sp03 | Ethernet56/1 |
| l3leaf | n3-ethf-lf15 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet57/1 |
| l3leaf | n3-ethf-lf15 | Ethernet55/1 | mlag_peer | n3-ethf-lf16 | Ethernet55/1 |
| l3leaf | n3-ethf-lf15 | Ethernet56/1 | mlag_peer | n3-ethf-lf16 | Ethernet56/1 |
| l3leaf | n3-ethf-lf16 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet57/1 |
| l3leaf | n3-ethf-lf17 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet57/3 |
| l3leaf | n3-ethf-lf17 | Ethernet55/1 | mlag_peer | n3-ethf-lf18 | Ethernet55/1 |
| l3leaf | n3-ethf-lf17 | Ethernet56/1 | mlag_peer | n3-ethf-lf18 | Ethernet56/1 |
| l3leaf | n3-ethf-lf18 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet57/3 |
| l3leaf | n3-ethf-lf19 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet57/5 |
| l3leaf | n3-ethf-lf19 | Ethernet55/1 | mlag_peer | n3-ethf-lf20 | Ethernet55/1 |
| l3leaf | n3-ethf-lf19 | Ethernet56/1 | mlag_peer | n3-ethf-lf20 | Ethernet56/1 |
| l3leaf | n3-ethf-lf20 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet57/5 |
| l3leaf | n3-ethf-lf21 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet57/7 |
| l3leaf | n3-ethf-lf21 | Ethernet55/1 | mlag_peer | n3-ethf-lf22 | Ethernet55/1 |
| l3leaf | n3-ethf-lf21 | Ethernet56/1 | mlag_peer | n3-ethf-lf22 | Ethernet56/1 |
| l3leaf | n3-ethf-lf22 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet57/7 |
| l3leaf | n3-ethf-lf23 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet58/1 |
| l3leaf | n3-ethf-lf23 | Ethernet55/1 | mlag_peer | n3-ethf-lf24 | Ethernet55/1 |
| l3leaf | n3-ethf-lf23 | Ethernet56/1 | mlag_peer | n3-ethf-lf24 | Ethernet56/1 |
| l3leaf | n3-ethf-lf24 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet58/1 |
| l3leaf | n3-ethf-lf25 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet58/3 |
| l3leaf | n3-ethf-lf25 | Ethernet55/1 | mlag_peer | n3-ethf-lf26 | Ethernet55/1 |
| l3leaf | n3-ethf-lf25 | Ethernet56/1 | mlag_peer | n3-ethf-lf26 | Ethernet56/1 |
| l3leaf | n3-ethf-lf26 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet58/3 |
| l3leaf | n3-ethf-lf27 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet59/1 |
| l3leaf | n3-ethf-lf27 | Ethernet55/1 | mlag_peer | n3-ethf-lf28 | Ethernet55/1 |
| l3leaf | n3-ethf-lf27 | Ethernet56/1 | mlag_peer | n3-ethf-lf28 | Ethernet56/1 |
| l3leaf | n3-ethf-lf28 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet59/1 |
| l3leaf | n3-ethf-lf29 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet59/3 |
| l3leaf | n3-ethf-lf29 | Ethernet55/1 | mlag_peer | n3-ethf-lf30 | Ethernet55/1 |
| l3leaf | n3-ethf-lf29 | Ethernet56/1 | mlag_peer | n3-ethf-lf30 | Ethernet56/1 |
| l3leaf | n3-ethf-lf30 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet59/3 |
| l3leaf | n3-ethf-lf31 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet59/5 |
| l3leaf | n3-ethf-lf31 | Ethernet55/1 | mlag_peer | n3-ethf-lf32 | Ethernet55/1 |
| l3leaf | n3-ethf-lf31 | Ethernet56/1 | mlag_peer | n3-ethf-lf32 | Ethernet56/1 |
| l3leaf | n3-ethf-lf32 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet59/5 |
| l3leaf | n3-ethf-lf33 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet59/7 |
| l3leaf | n3-ethf-lf33 | Ethernet55/1 | mlag_peer | n3-ethf-lf34 | Ethernet55/1 |
| l3leaf | n3-ethf-lf33 | Ethernet56/1 | mlag_peer | n3-ethf-lf34 | Ethernet56/1 |
| l3leaf | n3-ethf-lf34 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet59/7 |
| l3leaf | n3-ethf-lf35 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet60/1 |
| l3leaf | n3-ethf-lf35 | Ethernet55/1 | mlag_peer | n3-ethf-lf36 | Ethernet55/1 |
| l3leaf | n3-ethf-lf35 | Ethernet56/1 | mlag_peer | n3-ethf-lf36 | Ethernet56/1 |
| l3leaf | n3-ethf-lf36 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet60/1 |
| l3leaf | n3-ethf-lf37 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet63/1 |
| l3leaf | n3-ethf-lf37 | Ethernet55/1 | mlag_peer | n3-ethf-lf38 | Ethernet55/1 |
| l3leaf | n3-ethf-lf37 | Ethernet56/1 | mlag_peer | n3-ethf-lf38 | Ethernet56/1 |
| l3leaf | n3-ethf-lf38 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet63/1 |
| l3leaf | n3-ethf-lf39 | Ethernet54/1 | spine | n3-ethf-sp01 | Ethernet61/1 |
| l3leaf | n3-ethf-lf39 | Ethernet55/1 | mlag_peer | n3-ethf-lf40 | Ethernet55/1 |
| l3leaf | n3-ethf-lf39 | Ethernet56/1 | mlag_peer | n3-ethf-lf40 | Ethernet56/1 |
| l3leaf | n3-ethf-lf40 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet61/1 |
| l3leaf | n3-ethf-lf41 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet61/3 |
| l3leaf | n3-ethf-lf41 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet61/3 |
| l3leaf | n3-ethf-lf41 | Ethernet55/1 | mlag_peer | n3-ethf-lf42 | Ethernet55/1 |
| l3leaf | n3-ethf-lf41 | Ethernet56/1 | mlag_peer | n3-ethf-lf42 | Ethernet56/1 |
| l3leaf | n3-ethf-lf42 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet61/5 |
| l3leaf | n3-ethf-lf42 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet61/5 |
| l3leaf | n3-ethf-lf43 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet61/7 |
| l3leaf | n3-ethf-lf43 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet61/7 |
| l3leaf | n3-ethf-lf43 | Ethernet55/1 | mlag_peer | n3-ethf-lf44 | Ethernet55/1 |
| l3leaf | n3-ethf-lf43 | Ethernet56/1 | mlag_peer | n3-ethf-lf44 | Ethernet56/1 |
| l3leaf | n3-ethf-lf44 | Ethernet53/1 | spine | n3-ethf-sp01 | Ethernet62/1 |
| l3leaf | n3-ethf-lf44 | Ethernet54/1 | spine | n3-ethf-sp02 | Ethernet62/1 |
| spine | n3-ethf-sp01 | Ethernet64/1 | l3leaf | n3-eths-lf01 | Ethernet30/1 |
| spine | n3-ethf-sp02 | Ethernet64/1 | l3leaf | n3-eths-lf02 | Ethernet30/1 |
| l3leaf | n3-eths-lf01 | Ethernet31/1 | mlag_peer | n3-eths-lf02 | Ethernet31/1 |
| l3leaf | n3-eths-lf01 | Ethernet32/1 | mlag_peer | n3-eths-lf02 | Ethernet32/1 |

## Fabric IP Allocation

### Fabric Point-To-Point Links

| Uplink IPv4 Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ---------------- | ------------------- | ------------------ | ------------------ |
| 10.216.0.0/22 | 1024 | 416 | 40.63 % |
| 10.216.2.0/24 | 256 | 80 | 31.25 % |

### Point-To-Point Links Node Allocation

| Node | Node Interface | Node IP Address | Peer Node | Peer Interface | Peer IP Address |
| ---- | -------------- | --------------- | --------- | -------------- | --------------- |
| n3-ethf-br01 | Ethernet51/1 | 10.216.2.185/31 | n3-ethf-sp01 | Ethernet58/5 | 10.216.2.184/31 |
| n3-ethf-br01 | Ethernet52/1 | 10.216.2.187/31 | n3-ethf-sp02 | Ethernet58/5 | 10.216.2.186/31 |
| n3-ethf-br02 | Ethernet51/1 | 10.216.2.189/31 | n3-ethf-sp01 | Ethernet60/3 | 10.216.2.188/31 |
| n3-ethf-br02 | Ethernet52/1 | 10.216.2.191/31 | n3-ethf-sp02 | Ethernet60/3 | 10.216.2.190/31 |
| n3-ethf-lf01 | Ethernet51/1 | 10.216.0.1/31 | n3-ethf-sp01 | Ethernet1/1 | 10.216.0.0/31 |
| n3-ethf-lf01 | Ethernet52/1 | 10.216.0.3/31 | n3-ethf-sp01 | Ethernet2/1 | 10.216.0.2/31 |
| n3-ethf-lf01 | Ethernet53/1 | 10.216.0.5/31 | n3-ethf-sp01 | Ethernet3/1 | 10.216.0.4/31 |
| n3-ethf-lf01 | Ethernet54/1 | 10.216.0.7/31 | n3-ethf-sp01 | Ethernet4/1 | 10.216.0.6/31 |
| n3-ethf-lf01 | Ethernet55/1 | 10.216.0.9/31 | n3-ethf-sp02 | Ethernet1/1 | 10.216.0.8/31 |
| n3-ethf-lf01 | Ethernet56/1 | 10.216.0.11/31 | n3-ethf-sp02 | Ethernet2/1 | 10.216.0.10/31 |
| n3-ethf-lf01 | Ethernet57/1 | 10.216.0.13/31 | n3-ethf-sp02 | Ethernet3/1 | 10.216.0.12/31 |
| n3-ethf-lf01 | Ethernet58/1 | 10.216.0.15/31 | n3-ethf-sp02 | Ethernet4/1 | 10.216.0.14/31 |
| n3-ethf-lf01 | Ethernet59/1 | 10.216.0.17/31 | n3-ethf-sp03 | Ethernet1/1 | 10.216.0.16/31 |
| n3-ethf-lf01 | Ethernet60/1 | 10.216.0.19/31 | n3-ethf-sp03 | Ethernet2/1 | 10.216.0.18/31 |
| n3-ethf-lf01 | Ethernet61/1 | 10.216.0.21/31 | n3-ethf-sp03 | Ethernet3/1 | 10.216.0.20/31 |
| n3-ethf-lf01 | Ethernet62/1 | 10.216.0.23/31 | n3-ethf-sp03 | Ethernet4/1 | 10.216.0.22/31 |
| n3-ethf-lf02 | Ethernet51/1 | 10.216.0.25/31 | n3-ethf-sp01 | Ethernet5/1 | 10.216.0.24/31 |
| n3-ethf-lf02 | Ethernet52/1 | 10.216.0.27/31 | n3-ethf-sp01 | Ethernet6/1 | 10.216.0.26/31 |
| n3-ethf-lf02 | Ethernet53/1 | 10.216.0.29/31 | n3-ethf-sp01 | Ethernet7/1 | 10.216.0.28/31 |
| n3-ethf-lf02 | Ethernet54/1 | 10.216.0.31/31 | n3-ethf-sp01 | Ethernet8/1 | 10.216.0.30/31 |
| n3-ethf-lf02 | Ethernet55/1 | 10.216.0.33/31 | n3-ethf-sp02 | Ethernet5/1 | 10.216.0.32/31 |
| n3-ethf-lf02 | Ethernet56/1 | 10.216.0.35/31 | n3-ethf-sp02 | Ethernet6/1 | 10.216.0.34/31 |
| n3-ethf-lf02 | Ethernet57/1 | 10.216.0.37/31 | n3-ethf-sp02 | Ethernet7/1 | 10.216.0.36/31 |
| n3-ethf-lf02 | Ethernet58/1 | 10.216.0.39/31 | n3-ethf-sp02 | Ethernet8/1 | 10.216.0.38/31 |
| n3-ethf-lf02 | Ethernet59/1 | 10.216.0.41/31 | n3-ethf-sp03 | Ethernet5/1 | 10.216.0.40/31 |
| n3-ethf-lf02 | Ethernet60/1 | 10.216.0.43/31 | n3-ethf-sp03 | Ethernet6/1 | 10.216.0.42/31 |
| n3-ethf-lf02 | Ethernet61/1 | 10.216.0.45/31 | n3-ethf-sp03 | Ethernet7/1 | 10.216.0.44/31 |
| n3-ethf-lf02 | Ethernet62/1 | 10.216.0.47/31 | n3-ethf-sp03 | Ethernet8/1 | 10.216.0.46/31 |
| n3-ethf-lf03 | Ethernet51/1 | 10.216.0.49/31 | n3-ethf-sp01 | Ethernet9/1 | 10.216.0.48/31 |
| n3-ethf-lf03 | Ethernet52/1 | 10.216.0.51/31 | n3-ethf-sp01 | Ethernet10/1 | 10.216.0.50/31 |
| n3-ethf-lf03 | Ethernet53/1 | 10.216.0.53/31 | n3-ethf-sp01 | Ethernet11/1 | 10.216.0.52/31 |
| n3-ethf-lf03 | Ethernet54/1 | 10.216.0.55/31 | n3-ethf-sp01 | Ethernet12/1 | 10.216.0.54/31 |
| n3-ethf-lf03 | Ethernet55/1 | 10.216.0.57/31 | n3-ethf-sp02 | Ethernet9/1 | 10.216.0.56/31 |
| n3-ethf-lf03 | Ethernet56/1 | 10.216.0.59/31 | n3-ethf-sp02 | Ethernet10/1 | 10.216.0.58/31 |
| n3-ethf-lf03 | Ethernet57/1 | 10.216.0.61/31 | n3-ethf-sp02 | Ethernet11/1 | 10.216.0.60/31 |
| n3-ethf-lf03 | Ethernet58/1 | 10.216.0.63/31 | n3-ethf-sp02 | Ethernet12/1 | 10.216.0.62/31 |
| n3-ethf-lf03 | Ethernet59/1 | 10.216.0.65/31 | n3-ethf-sp03 | Ethernet9/1 | 10.216.0.64/31 |
| n3-ethf-lf03 | Ethernet60/1 | 10.216.0.67/31 | n3-ethf-sp03 | Ethernet10/1 | 10.216.0.66/31 |
| n3-ethf-lf03 | Ethernet61/1 | 10.216.0.69/31 | n3-ethf-sp03 | Ethernet11/1 | 10.216.0.68/31 |
| n3-ethf-lf03 | Ethernet62/1 | 10.216.0.71/31 | n3-ethf-sp03 | Ethernet12/1 | 10.216.0.70/31 |
| n3-ethf-lf04 | Ethernet51/1 | 10.216.0.73/31 | n3-ethf-sp01 | Ethernet13/1 | 10.216.0.72/31 |
| n3-ethf-lf04 | Ethernet52/1 | 10.216.0.75/31 | n3-ethf-sp01 | Ethernet14/1 | 10.216.0.74/31 |
| n3-ethf-lf04 | Ethernet53/1 | 10.216.0.77/31 | n3-ethf-sp01 | Ethernet15/1 | 10.216.0.76/31 |
| n3-ethf-lf04 | Ethernet54/1 | 10.216.0.79/31 | n3-ethf-sp01 | Ethernet16/1 | 10.216.0.78/31 |
| n3-ethf-lf04 | Ethernet55/1 | 10.216.0.81/31 | n3-ethf-sp02 | Ethernet13/1 | 10.216.0.80/31 |
| n3-ethf-lf04 | Ethernet56/1 | 10.216.0.83/31 | n3-ethf-sp02 | Ethernet14/1 | 10.216.0.82/31 |
| n3-ethf-lf04 | Ethernet57/1 | 10.216.0.85/31 | n3-ethf-sp02 | Ethernet15/1 | 10.216.0.84/31 |
| n3-ethf-lf04 | Ethernet58/1 | 10.216.0.87/31 | n3-ethf-sp02 | Ethernet16/1 | 10.216.0.86/31 |
| n3-ethf-lf04 | Ethernet59/1 | 10.216.0.89/31 | n3-ethf-sp03 | Ethernet13/1 | 10.216.0.88/31 |
| n3-ethf-lf04 | Ethernet60/1 | 10.216.0.91/31 | n3-ethf-sp03 | Ethernet14/1 | 10.216.0.90/31 |
| n3-ethf-lf04 | Ethernet61/1 | 10.216.0.93/31 | n3-ethf-sp03 | Ethernet15/1 | 10.216.0.92/31 |
| n3-ethf-lf04 | Ethernet62/1 | 10.216.0.95/31 | n3-ethf-sp03 | Ethernet16/1 | 10.216.0.94/31 |
| n3-ethf-lf05 | Ethernet51/1 | 10.216.0.97/31 | n3-ethf-sp01 | Ethernet17/1 | 10.216.0.96/31 |
| n3-ethf-lf05 | Ethernet52/1 | 10.216.0.99/31 | n3-ethf-sp01 | Ethernet18/1 | 10.216.0.98/31 |
| n3-ethf-lf05 | Ethernet53/1 | 10.216.0.101/31 | n3-ethf-sp01 | Ethernet19/1 | 10.216.0.100/31 |
| n3-ethf-lf05 | Ethernet54/1 | 10.216.0.103/31 | n3-ethf-sp01 | Ethernet20/1 | 10.216.0.102/31 |
| n3-ethf-lf05 | Ethernet55/1 | 10.216.0.105/31 | n3-ethf-sp02 | Ethernet17/1 | 10.216.0.104/31 |
| n3-ethf-lf05 | Ethernet56/1 | 10.216.0.107/31 | n3-ethf-sp02 | Ethernet18/1 | 10.216.0.106/31 |
| n3-ethf-lf05 | Ethernet57/1 | 10.216.0.109/31 | n3-ethf-sp02 | Ethernet19/1 | 10.216.0.108/31 |
| n3-ethf-lf05 | Ethernet58/1 | 10.216.0.111/31 | n3-ethf-sp02 | Ethernet20/1 | 10.216.0.110/31 |
| n3-ethf-lf05 | Ethernet59/1 | 10.216.0.113/31 | n3-ethf-sp03 | Ethernet17/1 | 10.216.0.112/31 |
| n3-ethf-lf05 | Ethernet60/1 | 10.216.0.115/31 | n3-ethf-sp03 | Ethernet18/1 | 10.216.0.114/31 |
| n3-ethf-lf05 | Ethernet61/1 | 10.216.0.117/31 | n3-ethf-sp03 | Ethernet19/1 | 10.216.0.116/31 |
| n3-ethf-lf05 | Ethernet62/1 | 10.216.0.119/31 | n3-ethf-sp03 | Ethernet20/1 | 10.216.0.118/31 |
| n3-ethf-lf06 | Ethernet51/1 | 10.216.0.121/31 | n3-ethf-sp01 | Ethernet21/1 | 10.216.0.120/31 |
| n3-ethf-lf06 | Ethernet52/1 | 10.216.0.123/31 | n3-ethf-sp01 | Ethernet22/1 | 10.216.0.122/31 |
| n3-ethf-lf06 | Ethernet53/1 | 10.216.0.125/31 | n3-ethf-sp01 | Ethernet23/1 | 10.216.0.124/31 |
| n3-ethf-lf06 | Ethernet54/1 | 10.216.0.127/31 | n3-ethf-sp01 | Ethernet24/1 | 10.216.0.126/31 |
| n3-ethf-lf06 | Ethernet55/1 | 10.216.0.129/31 | n3-ethf-sp02 | Ethernet21/1 | 10.216.0.128/31 |
| n3-ethf-lf06 | Ethernet56/1 | 10.216.0.131/31 | n3-ethf-sp02 | Ethernet22/1 | 10.216.0.130/31 |
| n3-ethf-lf06 | Ethernet57/1 | 10.216.0.133/31 | n3-ethf-sp02 | Ethernet23/1 | 10.216.0.132/31 |
| n3-ethf-lf06 | Ethernet58/1 | 10.216.0.135/31 | n3-ethf-sp02 | Ethernet24/1 | 10.216.0.134/31 |
| n3-ethf-lf06 | Ethernet59/1 | 10.216.0.137/31 | n3-ethf-sp03 | Ethernet21/1 | 10.216.0.136/31 |
| n3-ethf-lf06 | Ethernet60/1 | 10.216.0.139/31 | n3-ethf-sp03 | Ethernet22/1 | 10.216.0.138/31 |
| n3-ethf-lf06 | Ethernet61/1 | 10.216.0.141/31 | n3-ethf-sp03 | Ethernet23/1 | 10.216.0.140/31 |
| n3-ethf-lf06 | Ethernet62/1 | 10.216.0.143/31 | n3-ethf-sp03 | Ethernet24/1 | 10.216.0.142/31 |
| n3-ethf-lf07 | Ethernet51/1 | 10.216.0.145/31 | n3-ethf-sp01 | Ethernet25/1 | 10.216.0.144/31 |
| n3-ethf-lf07 | Ethernet52/1 | 10.216.0.147/31 | n3-ethf-sp01 | Ethernet26/1 | 10.216.0.146/31 |
| n3-ethf-lf07 | Ethernet53/1 | 10.216.0.149/31 | n3-ethf-sp01 | Ethernet27/1 | 10.216.0.148/31 |
| n3-ethf-lf07 | Ethernet54/1 | 10.216.0.151/31 | n3-ethf-sp01 | Ethernet28/1 | 10.216.0.150/31 |
| n3-ethf-lf07 | Ethernet55/1 | 10.216.0.153/31 | n3-ethf-sp02 | Ethernet25/1 | 10.216.0.152/31 |
| n3-ethf-lf07 | Ethernet56/1 | 10.216.0.155/31 | n3-ethf-sp02 | Ethernet26/1 | 10.216.0.154/31 |
| n3-ethf-lf07 | Ethernet57/1 | 10.216.0.157/31 | n3-ethf-sp02 | Ethernet27/1 | 10.216.0.156/31 |
| n3-ethf-lf07 | Ethernet58/1 | 10.216.0.159/31 | n3-ethf-sp02 | Ethernet28/1 | 10.216.0.158/31 |
| n3-ethf-lf07 | Ethernet59/1 | 10.216.0.161/31 | n3-ethf-sp03 | Ethernet25/1 | 10.216.0.160/31 |
| n3-ethf-lf07 | Ethernet60/1 | 10.216.0.163/31 | n3-ethf-sp03 | Ethernet26/1 | 10.216.0.162/31 |
| n3-ethf-lf07 | Ethernet61/1 | 10.216.0.165/31 | n3-ethf-sp03 | Ethernet27/1 | 10.216.0.164/31 |
| n3-ethf-lf07 | Ethernet62/1 | 10.216.0.167/31 | n3-ethf-sp03 | Ethernet28/1 | 10.216.0.166/31 |
| n3-ethf-lf08 | Ethernet51/1 | 10.216.0.169/31 | n3-ethf-sp01 | Ethernet29/1 | 10.216.0.168/31 |
| n3-ethf-lf08 | Ethernet52/1 | 10.216.0.171/31 | n3-ethf-sp01 | Ethernet30/1 | 10.216.0.170/31 |
| n3-ethf-lf08 | Ethernet53/1 | 10.216.0.173/31 | n3-ethf-sp01 | Ethernet31/1 | 10.216.0.172/31 |
| n3-ethf-lf08 | Ethernet54/1 | 10.216.0.175/31 | n3-ethf-sp01 | Ethernet32/1 | 10.216.0.174/31 |
| n3-ethf-lf08 | Ethernet55/1 | 10.216.0.177/31 | n3-ethf-sp02 | Ethernet29/1 | 10.216.0.176/31 |
| n3-ethf-lf08 | Ethernet56/1 | 10.216.0.179/31 | n3-ethf-sp02 | Ethernet30/1 | 10.216.0.178/31 |
| n3-ethf-lf08 | Ethernet57/1 | 10.216.0.181/31 | n3-ethf-sp02 | Ethernet31/1 | 10.216.0.180/31 |
| n3-ethf-lf08 | Ethernet58/1 | 10.216.0.183/31 | n3-ethf-sp02 | Ethernet32/1 | 10.216.0.182/31 |
| n3-ethf-lf08 | Ethernet59/1 | 10.216.0.185/31 | n3-ethf-sp03 | Ethernet29/1 | 10.216.0.184/31 |
| n3-ethf-lf08 | Ethernet60/1 | 10.216.0.187/31 | n3-ethf-sp03 | Ethernet30/1 | 10.216.0.186/31 |
| n3-ethf-lf08 | Ethernet61/1 | 10.216.0.189/31 | n3-ethf-sp03 | Ethernet31/1 | 10.216.0.188/31 |
| n3-ethf-lf08 | Ethernet62/1 | 10.216.0.191/31 | n3-ethf-sp03 | Ethernet32/1 | 10.216.0.190/31 |
| n3-ethf-lf09 | Ethernet51/1 | 10.216.0.193/31 | n3-ethf-sp01 | Ethernet33/1 | 10.216.0.192/31 |
| n3-ethf-lf09 | Ethernet52/1 | 10.216.0.195/31 | n3-ethf-sp01 | Ethernet34/1 | 10.216.0.194/31 |
| n3-ethf-lf09 | Ethernet53/1 | 10.216.0.197/31 | n3-ethf-sp01 | Ethernet35/1 | 10.216.0.196/31 |
| n3-ethf-lf09 | Ethernet54/1 | 10.216.0.199/31 | n3-ethf-sp01 | Ethernet36/1 | 10.216.0.198/31 |
| n3-ethf-lf09 | Ethernet55/1 | 10.216.0.201/31 | n3-ethf-sp02 | Ethernet33/1 | 10.216.0.200/31 |
| n3-ethf-lf09 | Ethernet56/1 | 10.216.0.203/31 | n3-ethf-sp02 | Ethernet34/1 | 10.216.0.202/31 |
| n3-ethf-lf09 | Ethernet57/1 | 10.216.0.205/31 | n3-ethf-sp02 | Ethernet35/1 | 10.216.0.204/31 |
| n3-ethf-lf09 | Ethernet58/1 | 10.216.0.207/31 | n3-ethf-sp02 | Ethernet36/1 | 10.216.0.206/31 |
| n3-ethf-lf09 | Ethernet59/1 | 10.216.0.209/31 | n3-ethf-sp03 | Ethernet33/1 | 10.216.0.208/31 |
| n3-ethf-lf09 | Ethernet60/1 | 10.216.0.211/31 | n3-ethf-sp03 | Ethernet34/1 | 10.216.0.210/31 |
| n3-ethf-lf09 | Ethernet61/1 | 10.216.0.213/31 | n3-ethf-sp03 | Ethernet35/1 | 10.216.0.212/31 |
| n3-ethf-lf09 | Ethernet62/1 | 10.216.0.215/31 | n3-ethf-sp03 | Ethernet36/1 | 10.216.0.214/31 |
| n3-ethf-lf10 | Ethernet51/1 | 10.216.0.217/31 | n3-ethf-sp01 | Ethernet37/1 | 10.216.0.216/31 |
| n3-ethf-lf10 | Ethernet52/1 | 10.216.0.219/31 | n3-ethf-sp01 | Ethernet38/1 | 10.216.0.218/31 |
| n3-ethf-lf10 | Ethernet53/1 | 10.216.0.221/31 | n3-ethf-sp01 | Ethernet39/1 | 10.216.0.220/31 |
| n3-ethf-lf10 | Ethernet54/1 | 10.216.0.223/31 | n3-ethf-sp01 | Ethernet40/1 | 10.216.0.222/31 |
| n3-ethf-lf10 | Ethernet55/1 | 10.216.0.225/31 | n3-ethf-sp02 | Ethernet37/1 | 10.216.0.224/31 |
| n3-ethf-lf10 | Ethernet56/1 | 10.216.0.227/31 | n3-ethf-sp02 | Ethernet38/1 | 10.216.0.226/31 |
| n3-ethf-lf10 | Ethernet57/1 | 10.216.0.229/31 | n3-ethf-sp02 | Ethernet39/1 | 10.216.0.228/31 |
| n3-ethf-lf10 | Ethernet58/1 | 10.216.0.231/31 | n3-ethf-sp02 | Ethernet40/1 | 10.216.0.230/31 |
| n3-ethf-lf10 | Ethernet59/1 | 10.216.0.233/31 | n3-ethf-sp03 | Ethernet37/1 | 10.216.0.232/31 |
| n3-ethf-lf10 | Ethernet60/1 | 10.216.0.235/31 | n3-ethf-sp03 | Ethernet38/1 | 10.216.0.234/31 |
| n3-ethf-lf10 | Ethernet61/1 | 10.216.0.237/31 | n3-ethf-sp03 | Ethernet39/1 | 10.216.0.236/31 |
| n3-ethf-lf10 | Ethernet62/1 | 10.216.0.239/31 | n3-ethf-sp03 | Ethernet40/1 | 10.216.0.238/31 |
| n3-ethf-lf11 | Ethernet51/1 | 10.216.0.241/31 | n3-ethf-sp01 | Ethernet41/1 | 10.216.0.240/31 |
| n3-ethf-lf11 | Ethernet52/1 | 10.216.0.243/31 | n3-ethf-sp01 | Ethernet42/1 | 10.216.0.242/31 |
| n3-ethf-lf11 | Ethernet53/1 | 10.216.0.245/31 | n3-ethf-sp01 | Ethernet43/1 | 10.216.0.244/31 |
| n3-ethf-lf11 | Ethernet54/1 | 10.216.0.247/31 | n3-ethf-sp01 | Ethernet44/1 | 10.216.0.246/31 |
| n3-ethf-lf11 | Ethernet55/1 | 10.216.0.249/31 | n3-ethf-sp02 | Ethernet41/1 | 10.216.0.248/31 |
| n3-ethf-lf11 | Ethernet56/1 | 10.216.0.251/31 | n3-ethf-sp02 | Ethernet42/1 | 10.216.0.250/31 |
| n3-ethf-lf11 | Ethernet57/1 | 10.216.0.253/31 | n3-ethf-sp02 | Ethernet43/1 | 10.216.0.252/31 |
| n3-ethf-lf11 | Ethernet58/1 | 10.216.0.255/31 | n3-ethf-sp02 | Ethernet44/1 | 10.216.0.254/31 |
| n3-ethf-lf11 | Ethernet59/1 | 10.216.1.1/31 | n3-ethf-sp03 | Ethernet41/1 | 10.216.1.0/31 |
| n3-ethf-lf11 | Ethernet60/1 | 10.216.1.3/31 | n3-ethf-sp03 | Ethernet42/1 | 10.216.1.2/31 |
| n3-ethf-lf11 | Ethernet61/1 | 10.216.1.5/31 | n3-ethf-sp03 | Ethernet43/1 | 10.216.1.4/31 |
| n3-ethf-lf11 | Ethernet62/1 | 10.216.1.7/31 | n3-ethf-sp03 | Ethernet44/1 | 10.216.1.6/31 |
| n3-ethf-lf12 | Ethernet51/1 | 10.216.1.9/31 | n3-ethf-sp01 | Ethernet45/1 | 10.216.1.8/31 |
| n3-ethf-lf12 | Ethernet52/1 | 10.216.1.11/31 | n3-ethf-sp01 | Ethernet46/1 | 10.216.1.10/31 |
| n3-ethf-lf12 | Ethernet53/1 | 10.216.1.13/31 | n3-ethf-sp01 | Ethernet47/1 | 10.216.1.12/31 |
| n3-ethf-lf12 | Ethernet54/1 | 10.216.1.15/31 | n3-ethf-sp01 | Ethernet48/1 | 10.216.1.14/31 |
| n3-ethf-lf12 | Ethernet55/1 | 10.216.1.17/31 | n3-ethf-sp02 | Ethernet45/1 | 10.216.1.16/31 |
| n3-ethf-lf12 | Ethernet56/1 | 10.216.1.19/31 | n3-ethf-sp02 | Ethernet46/1 | 10.216.1.18/31 |
| n3-ethf-lf12 | Ethernet57/1 | 10.216.1.21/31 | n3-ethf-sp02 | Ethernet47/1 | 10.216.1.20/31 |
| n3-ethf-lf12 | Ethernet58/1 | 10.216.1.23/31 | n3-ethf-sp02 | Ethernet48/1 | 10.216.1.22/31 |
| n3-ethf-lf12 | Ethernet59/1 | 10.216.1.25/31 | n3-ethf-sp03 | Ethernet45/1 | 10.216.1.24/31 |
| n3-ethf-lf12 | Ethernet60/1 | 10.216.1.27/31 | n3-ethf-sp03 | Ethernet46/1 | 10.216.1.26/31 |
| n3-ethf-lf12 | Ethernet61/1 | 10.216.1.29/31 | n3-ethf-sp03 | Ethernet47/1 | 10.216.1.28/31 |
| n3-ethf-lf12 | Ethernet62/1 | 10.216.1.31/31 | n3-ethf-sp03 | Ethernet48/1 | 10.216.1.30/31 |
| n3-ethf-lf13 | Ethernet51/1 | 10.216.1.33/31 | n3-ethf-sp01 | Ethernet49/1 | 10.216.1.32/31 |
| n3-ethf-lf13 | Ethernet52/1 | 10.216.1.35/31 | n3-ethf-sp01 | Ethernet50/1 | 10.216.1.34/31 |
| n3-ethf-lf13 | Ethernet53/1 | 10.216.1.37/31 | n3-ethf-sp01 | Ethernet51/1 | 10.216.1.36/31 |
| n3-ethf-lf13 | Ethernet54/1 | 10.216.1.39/31 | n3-ethf-sp01 | Ethernet52/1 | 10.216.1.38/31 |
| n3-ethf-lf13 | Ethernet55/1 | 10.216.1.41/31 | n3-ethf-sp02 | Ethernet49/1 | 10.216.1.40/31 |
| n3-ethf-lf13 | Ethernet56/1 | 10.216.1.43/31 | n3-ethf-sp02 | Ethernet50/1 | 10.216.1.42/31 |
| n3-ethf-lf13 | Ethernet57/1 | 10.216.1.45/31 | n3-ethf-sp02 | Ethernet51/1 | 10.216.1.44/31 |
| n3-ethf-lf13 | Ethernet58/1 | 10.216.1.47/31 | n3-ethf-sp02 | Ethernet52/1 | 10.216.1.46/31 |
| n3-ethf-lf13 | Ethernet59/1 | 10.216.1.49/31 | n3-ethf-sp03 | Ethernet49/1 | 10.216.1.48/31 |
| n3-ethf-lf13 | Ethernet60/1 | 10.216.1.51/31 | n3-ethf-sp03 | Ethernet50/1 | 10.216.1.50/31 |
| n3-ethf-lf13 | Ethernet61/1 | 10.216.1.53/31 | n3-ethf-sp03 | Ethernet51/1 | 10.216.1.52/31 |
| n3-ethf-lf13 | Ethernet62/1 | 10.216.1.55/31 | n3-ethf-sp03 | Ethernet52/1 | 10.216.1.54/31 |
| n3-ethf-lf14 | Ethernet51/1 | 10.216.1.57/31 | n3-ethf-sp01 | Ethernet53/1 | 10.216.1.56/31 |
| n3-ethf-lf14 | Ethernet52/1 | 10.216.1.59/31 | n3-ethf-sp01 | Ethernet54/1 | 10.216.1.58/31 |
| n3-ethf-lf14 | Ethernet53/1 | 10.216.1.61/31 | n3-ethf-sp01 | Ethernet55/1 | 10.216.1.60/31 |
| n3-ethf-lf14 | Ethernet54/1 | 10.216.1.63/31 | n3-ethf-sp01 | Ethernet56/1 | 10.216.1.62/31 |
| n3-ethf-lf14 | Ethernet55/1 | 10.216.1.65/31 | n3-ethf-sp02 | Ethernet53/1 | 10.216.1.64/31 |
| n3-ethf-lf14 | Ethernet56/1 | 10.216.1.67/31 | n3-ethf-sp02 | Ethernet54/1 | 10.216.1.66/31 |
| n3-ethf-lf14 | Ethernet57/1 | 10.216.1.69/31 | n3-ethf-sp02 | Ethernet55/1 | 10.216.1.68/31 |
| n3-ethf-lf14 | Ethernet58/1 | 10.216.1.71/31 | n3-ethf-sp02 | Ethernet56/1 | 10.216.1.70/31 |
| n3-ethf-lf14 | Ethernet59/1 | 10.216.1.73/31 | n3-ethf-sp03 | Ethernet53/1 | 10.216.1.72/31 |
| n3-ethf-lf14 | Ethernet60/1 | 10.216.1.75/31 | n3-ethf-sp03 | Ethernet54/1 | 10.216.1.74/31 |
| n3-ethf-lf14 | Ethernet61/1 | 10.216.1.77/31 | n3-ethf-sp03 | Ethernet55/1 | 10.216.1.76/31 |
| n3-ethf-lf14 | Ethernet62/1 | 10.216.1.79/31 | n3-ethf-sp03 | Ethernet56/1 | 10.216.1.78/31 |
| n3-ethf-lf15 | Ethernet54/1 | 10.216.2.57/31 | n3-ethf-sp01 | Ethernet57/1 | 10.216.2.56/31 |
| n3-ethf-lf16 | Ethernet54/1 | 10.216.2.61/31 | n3-ethf-sp02 | Ethernet57/1 | 10.216.2.60/31 |
| n3-ethf-lf17 | Ethernet54/1 | 10.216.2.65/31 | n3-ethf-sp01 | Ethernet57/3 | 10.216.2.64/31 |
| n3-ethf-lf18 | Ethernet54/1 | 10.216.2.69/31 | n3-ethf-sp02 | Ethernet57/3 | 10.216.2.68/31 |
| n3-ethf-lf19 | Ethernet54/1 | 10.216.2.73/31 | n3-ethf-sp01 | Ethernet57/5 | 10.216.2.72/31 |
| n3-ethf-lf20 | Ethernet54/1 | 10.216.2.77/31 | n3-ethf-sp02 | Ethernet57/5 | 10.216.2.76/31 |
| n3-ethf-lf21 | Ethernet54/1 | 10.216.2.81/31 | n3-ethf-sp01 | Ethernet57/7 | 10.216.2.80/31 |
| n3-ethf-lf22 | Ethernet54/1 | 10.216.2.85/31 | n3-ethf-sp02 | Ethernet57/7 | 10.216.2.84/31 |
| n3-ethf-lf23 | Ethernet54/1 | 10.216.2.89/31 | n3-ethf-sp01 | Ethernet58/1 | 10.216.2.88/31 |
| n3-ethf-lf24 | Ethernet54/1 | 10.216.2.93/31 | n3-ethf-sp02 | Ethernet58/1 | 10.216.2.92/31 |
| n3-ethf-lf25 | Ethernet54/1 | 10.216.2.97/31 | n3-ethf-sp01 | Ethernet58/3 | 10.216.2.96/31 |
| n3-ethf-lf26 | Ethernet54/1 | 10.216.2.101/31 | n3-ethf-sp02 | Ethernet58/3 | 10.216.2.100/31 |
| n3-ethf-lf27 | Ethernet54/1 | 10.216.2.105/31 | n3-ethf-sp01 | Ethernet59/1 | 10.216.2.104/31 |
| n3-ethf-lf28 | Ethernet54/1 | 10.216.2.109/31 | n3-ethf-sp02 | Ethernet59/1 | 10.216.2.108/31 |
| n3-ethf-lf29 | Ethernet54/1 | 10.216.2.113/31 | n3-ethf-sp01 | Ethernet59/3 | 10.216.2.112/31 |
| n3-ethf-lf30 | Ethernet54/1 | 10.216.2.117/31 | n3-ethf-sp02 | Ethernet59/3 | 10.216.2.116/31 |
| n3-ethf-lf31 | Ethernet54/1 | 10.216.2.121/31 | n3-ethf-sp01 | Ethernet59/5 | 10.216.2.120/31 |
| n3-ethf-lf32 | Ethernet54/1 | 10.216.2.125/31 | n3-ethf-sp02 | Ethernet59/5 | 10.216.2.124/31 |
| n3-ethf-lf33 | Ethernet54/1 | 10.216.2.129/31 | n3-ethf-sp01 | Ethernet59/7 | 10.216.2.128/31 |
| n3-ethf-lf34 | Ethernet54/1 | 10.216.2.133/31 | n3-ethf-sp02 | Ethernet59/7 | 10.216.2.132/31 |
| n3-ethf-lf35 | Ethernet54/1 | 10.216.2.137/31 | n3-ethf-sp01 | Ethernet60/1 | 10.216.2.136/31 |
| n3-ethf-lf36 | Ethernet54/1 | 10.216.2.141/31 | n3-ethf-sp02 | Ethernet60/1 | 10.216.2.140/31 |
| n3-ethf-lf37 | Ethernet54/1 | 10.216.2.145/31 | n3-ethf-sp01 | Ethernet63/1 | 10.216.2.144/31 |
| n3-ethf-lf38 | Ethernet54/1 | 10.216.2.149/31 | n3-ethf-sp02 | Ethernet63/1 | 10.216.2.148/31 |
| n3-ethf-lf39 | Ethernet54/1 | 10.216.2.153/31 | n3-ethf-sp01 | Ethernet61/1 | 10.216.2.152/31 |
| n3-ethf-lf40 | Ethernet54/1 | 10.216.2.157/31 | n3-ethf-sp02 | Ethernet61/1 | 10.216.2.156/31 |
| n3-ethf-lf41 | Ethernet53/1 | 10.216.2.161/31 | n3-ethf-sp01 | Ethernet61/3 | 10.216.2.160/31 |
| n3-ethf-lf41 | Ethernet54/1 | 10.216.2.163/31 | n3-ethf-sp02 | Ethernet61/3 | 10.216.2.162/31 |
| n3-ethf-lf42 | Ethernet53/1 | 10.216.2.165/31 | n3-ethf-sp01 | Ethernet61/5 | 10.216.2.164/31 |
| n3-ethf-lf42 | Ethernet54/1 | 10.216.2.167/31 | n3-ethf-sp02 | Ethernet61/5 | 10.216.2.166/31 |
| n3-ethf-lf43 | Ethernet53/1 | 10.216.2.169/31 | n3-ethf-sp01 | Ethernet61/7 | 10.216.2.168/31 |
| n3-ethf-lf43 | Ethernet54/1 | 10.216.2.171/31 | n3-ethf-sp02 | Ethernet61/7 | 10.216.2.170/31 |
| n3-ethf-lf44 | Ethernet53/1 | 10.216.2.173/31 | n3-ethf-sp01 | Ethernet62/1 | 10.216.2.172/31 |
| n3-ethf-lf44 | Ethernet54/1 | 10.216.2.175/31 | n3-ethf-sp02 | Ethernet62/1 | 10.216.2.174/31 |
| n3-ethf-sp01 | Ethernet64/1 | 10.216.2.176/31 | n3-eths-lf01 | Ethernet30/1 | 10.216.2.177/31 |
| n3-ethf-sp02 | Ethernet64/1 | 10.216.2.180/31 | n3-eths-lf02 | Ethernet30/1 | 10.216.2.181/31 |

### Loopback Interfaces (BGP EVPN Peering)

| Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------- | ------------------- | ------------------ | ------------------ |
| 10.216.254.0/24 | 256 | 51 | 19.93 % |

### Loopback0 Interfaces Node Allocation

| POD | Node | Loopback0 |
| --- | ---- | --------- |
| FABRIC | n3-ethf-br01 | 10.216.254.50/32 |
| FABRIC | n3-ethf-br02 | 10.216.254.51/32 |
| FABRIC | n3-ethf-lf01 | 10.216.254.4/32 |
| FABRIC | n3-ethf-lf02 | 10.216.254.5/32 |
| FABRIC | n3-ethf-lf03 | 10.216.254.6/32 |
| FABRIC | n3-ethf-lf04 | 10.216.254.7/32 |
| FABRIC | n3-ethf-lf05 | 10.216.254.8/32 |
| FABRIC | n3-ethf-lf06 | 10.216.254.9/32 |
| FABRIC | n3-ethf-lf07 | 10.216.254.10/32 |
| FABRIC | n3-ethf-lf08 | 10.216.254.11/32 |
| FABRIC | n3-ethf-lf09 | 10.216.254.12/32 |
| FABRIC | n3-ethf-lf10 | 10.216.254.13/32 |
| FABRIC | n3-ethf-lf11 | 10.216.254.14/32 |
| FABRIC | n3-ethf-lf12 | 10.216.254.15/32 |
| FABRIC | n3-ethf-lf13 | 10.216.254.16/32 |
| FABRIC | n3-ethf-lf14 | 10.216.254.17/32 |
| FABRIC | n3-ethf-lf15 | 10.216.254.18/32 |
| FABRIC | n3-ethf-lf16 | 10.216.254.19/32 |
| FABRIC | n3-ethf-lf17 | 10.216.254.20/32 |
| FABRIC | n3-ethf-lf18 | 10.216.254.21/32 |
| FABRIC | n3-ethf-lf19 | 10.216.254.22/32 |
| FABRIC | n3-ethf-lf20 | 10.216.254.23/32 |
| FABRIC | n3-ethf-lf21 | 10.216.254.24/32 |
| FABRIC | n3-ethf-lf22 | 10.216.254.25/32 |
| FABRIC | n3-ethf-lf23 | 10.216.254.26/32 |
| FABRIC | n3-ethf-lf24 | 10.216.254.27/32 |
| FABRIC | n3-ethf-lf25 | 10.216.254.28/32 |
| FABRIC | n3-ethf-lf26 | 10.216.254.29/32 |
| FABRIC | n3-ethf-lf27 | 10.216.254.30/32 |
| FABRIC | n3-ethf-lf28 | 10.216.254.31/32 |
| FABRIC | n3-ethf-lf29 | 10.216.254.32/32 |
| FABRIC | n3-ethf-lf30 | 10.216.254.33/32 |
| FABRIC | n3-ethf-lf31 | 10.216.254.34/32 |
| FABRIC | n3-ethf-lf32 | 10.216.254.35/32 |
| FABRIC | n3-ethf-lf33 | 10.216.254.36/32 |
| FABRIC | n3-ethf-lf34 | 10.216.254.37/32 |
| FABRIC | n3-ethf-lf35 | 10.216.254.38/32 |
| FABRIC | n3-ethf-lf36 | 10.216.254.39/32 |
| FABRIC | n3-ethf-lf37 | 10.216.254.40/32 |
| FABRIC | n3-ethf-lf38 | 10.216.254.41/32 |
| FABRIC | n3-ethf-lf39 | 10.216.254.42/32 |
| FABRIC | n3-ethf-lf40 | 10.216.254.43/32 |
| FABRIC | n3-ethf-lf41 | 10.216.254.44/32 |
| FABRIC | n3-ethf-lf42 | 10.216.254.45/32 |
| FABRIC | n3-ethf-lf43 | 10.216.254.46/32 |
| FABRIC | n3-ethf-lf44 | 10.216.254.47/32 |
| FABRIC | n3-ethf-sp01 | 10.216.254.1/32 |
| FABRIC | n3-ethf-sp02 | 10.216.254.2/32 |
| FABRIC | n3-ethf-sp03 | 10.216.254.3/32 |
| FABRIC | n3-eths-lf01 | 10.216.254.48/32 |
| FABRIC | n3-eths-lf02 | 10.216.254.49/32 |

### VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)

| VTEP Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------------ | ------------------- | ------------------ | ------------------ |
| 10.216.255.0/24 | 256 | 48 | 18.75 % |

### VTEP Loopback Node allocation

| POD | Node | Loopback1 |
| --- | ---- | --------- |
| FABRIC | n3-ethf-br01 | 10.216.255.50/32 |
| FABRIC | n3-ethf-br02 | 10.216.255.50/32 |
| FABRIC | n3-ethf-lf01 | 10.216.255.4/32 |
| FABRIC | n3-ethf-lf02 | 10.216.255.4/32 |
| FABRIC | n3-ethf-lf03 | 10.216.255.6/32 |
| FABRIC | n3-ethf-lf04 | 10.216.255.6/32 |
| FABRIC | n3-ethf-lf05 | 10.216.255.8/32 |
| FABRIC | n3-ethf-lf06 | 10.216.255.8/32 |
| FABRIC | n3-ethf-lf07 | 10.216.255.10/32 |
| FABRIC | n3-ethf-lf08 | 10.216.255.10/32 |
| FABRIC | n3-ethf-lf09 | 10.216.255.12/32 |
| FABRIC | n3-ethf-lf10 | 10.216.255.12/32 |
| FABRIC | n3-ethf-lf11 | 10.216.255.14/32 |
| FABRIC | n3-ethf-lf12 | 10.216.255.14/32 |
| FABRIC | n3-ethf-lf13 | 10.216.255.16/32 |
| FABRIC | n3-ethf-lf14 | 10.216.255.16/32 |
| FABRIC | n3-ethf-lf15 | 10.216.255.18/32 |
| FABRIC | n3-ethf-lf16 | 10.216.255.18/32 |
| FABRIC | n3-ethf-lf17 | 10.216.255.20/32 |
| FABRIC | n3-ethf-lf18 | 10.216.255.20/32 |
| FABRIC | n3-ethf-lf19 | 10.216.255.22/32 |
| FABRIC | n3-ethf-lf20 | 10.216.255.22/32 |
| FABRIC | n3-ethf-lf21 | 10.216.255.24/32 |
| FABRIC | n3-ethf-lf22 | 10.216.255.24/32 |
| FABRIC | n3-ethf-lf23 | 10.216.255.26/32 |
| FABRIC | n3-ethf-lf24 | 10.216.255.26/32 |
| FABRIC | n3-ethf-lf25 | 10.216.255.28/32 |
| FABRIC | n3-ethf-lf26 | 10.216.255.28/32 |
| FABRIC | n3-ethf-lf27 | 10.216.255.30/32 |
| FABRIC | n3-ethf-lf28 | 10.216.255.30/32 |
| FABRIC | n3-ethf-lf29 | 10.216.255.32/32 |
| FABRIC | n3-ethf-lf30 | 10.216.255.32/32 |
| FABRIC | n3-ethf-lf31 | 10.216.255.34/32 |
| FABRIC | n3-ethf-lf32 | 10.216.255.34/32 |
| FABRIC | n3-ethf-lf33 | 10.216.255.36/32 |
| FABRIC | n3-ethf-lf34 | 10.216.255.36/32 |
| FABRIC | n3-ethf-lf35 | 10.216.255.38/32 |
| FABRIC | n3-ethf-lf36 | 10.216.255.38/32 |
| FABRIC | n3-ethf-lf37 | 10.216.255.40/32 |
| FABRIC | n3-ethf-lf38 | 10.216.255.40/32 |
| FABRIC | n3-ethf-lf39 | 10.216.255.42/32 |
| FABRIC | n3-ethf-lf40 | 10.216.255.42/32 |
| FABRIC | n3-ethf-lf41 | 10.216.255.44/32 |
| FABRIC | n3-ethf-lf42 | 10.216.255.44/32 |
| FABRIC | n3-ethf-lf43 | 10.216.255.46/32 |
| FABRIC | n3-ethf-lf44 | 10.216.255.46/32 |
| FABRIC | n3-eths-lf01 | 10.216.255.48/32 |
| FABRIC | n3-eths-lf02 | 10.216.255.48/32 |
