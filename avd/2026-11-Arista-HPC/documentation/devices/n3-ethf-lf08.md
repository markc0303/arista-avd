# n3-ethf-lf08

## Table of Contents

- [Management](#management)
  - [Banner](#banner)
  - [Management Interfaces](#management-interfaces)
  - [IP Name Servers](#ip-name-servers)
  - [Domain Lookup](#domain-lookup)
  - [Clock Settings](#clock-settings)
  - [NTP](#ntp)
  - [Management API HTTP](#management-api-http)
- [Authentication](#authentication)
  - [Local Users](#local-users)
  - [Enable Password](#enable-password)
- [MLAG](#mlag)
  - [MLAG Summary](#mlag-summary)
  - [MLAG Device Configuration](#mlag-device-configuration)
- [Spanning Tree](#spanning-tree)
  - [Spanning Tree Summary](#spanning-tree-summary)
  - [Spanning Tree Device Configuration](#spanning-tree-device-configuration)
- [Internal VLAN Allocation Policy](#internal-vlan-allocation-policy)
  - [Internal VLAN Allocation Policy Summary](#internal-vlan-allocation-policy-summary)
  - [Internal VLAN Allocation Policy Device Configuration](#internal-vlan-allocation-policy-device-configuration)
- [VLANs](#vlans)
  - [VLANs Summary](#vlans-summary)
  - [VLANs Device Configuration](#vlans-device-configuration)
- [Interfaces](#interfaces)
  - [Ethernet Interfaces](#ethernet-interfaces)
  - [Port-Channel Interfaces](#port-channel-interfaces)
  - [Loopback Interfaces](#loopback-interfaces)
  - [VLAN Interfaces](#vlan-interfaces)
  - [VXLAN Interface](#vxlan-interface)
- [Routing](#routing)
  - [Service Routing Protocols Model](#service-routing-protocols-model)
  - [Virtual Router MAC Address](#virtual-router-mac-address)
  - [IP Routing](#ip-routing)
  - [IPv6 Routing](#ipv6-routing)
  - [Static Routes](#static-routes)
  - [Router BGP](#router-bgp)
- [BFD](#bfd)
  - [Router BFD](#router-bfd)
- [Multicast](#multicast)
  - [IP IGMP Snooping](#ip-igmp-snooping)
- [Filters](#filters)
  - [Prefix-lists](#prefix-lists)
  - [Route-maps](#route-maps)
- [VRF Instances](#vrf-instances)
  - [VRF Instances Summary](#vrf-instances-summary)
  - [VRF Instances Device Configuration](#vrf-instances-device-configuration)
- [EOS CLI Device Configuration](#eos-cli-device-configuration)

## Management

### Banner

#### Login Banner

```text
You are now accessing an information system of Chunghwa Telecom.
As a condition of access to this system, you agree that your access will be monitored and logged.
Any access without prior authorization might incur legal action taken by Chunghwa Telecom.
```

#### MOTD Banner

```text
Welcome to Arista EOS.
```

### Management Interfaces

#### Management Interfaces Summary

##### IPv4

| Management Interface | Description | Type | VRF | IP Address | Gateway |
| -------------------- | ----------- | ---- | --- | ---------- | ------- |
| Management1 | OOB_MANAGEMENT | oob | MGMT | 10.219.32.11/22 | 10.219.35.254 |

##### IPv6

| Management Interface | Description | Type | VRF | IPv6 Address | IPv6 Gateway | ND RA Disabled | ND RA RX Accept | ND Managed Config Flag | ND Other Config Flag | ND Cache | ND RA DNS Servers |
| -------------------- | ----------- | ---- | --- | ------------ | ------------ | -------------- | --------------- | ---------------------- | -------------------- | -------- | ----------------- |
| Management1 | OOB_MANAGEMENT | oob | MGMT | - | - | - | - | - | - | - | - |

#### Management Interfaces Device Configuration

```eos
!
interface Management1
   description OOB_MANAGEMENT
   no shutdown
   vrf MGMT
   ip address 10.219.32.11/22
```

### IP Name Servers

#### IP Name Servers Summary

| Name Server | VRF | Priority |
| ----------- | --- | -------- |
| 192.168.1.1 | MGMT | - |

#### IP Name Servers Device Configuration

```eos
ip name-server vrf MGMT 192.168.1.1
```

### Domain Lookup

#### DNS Domain Lookup Summary

| Source interface | vrf |
| ---------------- | --- |
| Management1 | MGMT |

#### DNS Domain Lookup Device Configuration

```eos
ip domain lookup vrf MGMT source-interface Management1
```

### Clock Settings

#### Clock Timezone Settings

Clock Timezone is set to **Asia/Taipei**.

#### Clock Device Configuration

```eos
!
clock timezone Asia/Taipei
```

### NTP

#### NTP Summary

##### NTP Local Interface

| Interface | VRF |
| --------- | --- |
| Management1 | MGMT |

##### NTP Servers

NTP servers VRF: MGMT

| Server | Preferred | Burst | iBurst | Version | Min Poll | Max Poll | Local-interface | Source Address | Key |
| ------ | --------- | ----- | ------ | ------- | -------- | -------- | --------------- | -------------- | --- |
| 10.1.9.14 | True | - | - | - | - | - | - | - | - |

#### NTP Device Configuration

```eos
!
ntp local-interface vrf MGMT Management1
ntp server vrf MGMT 10.1.9.14 prefer
```

### Management API HTTP

#### Management API HTTP Summary

| HTTP | HTTPS | UNIX-Socket | Default Services | Session Timeout |
| ---- | ----- | ----------- | ---------------- | --------------- |
| False | True | - | - | 1440 minutes |

#### Management API VRF Access

| VRF Name | IPv4 ACL | IPv6 ACL |
| -------- | -------- | -------- |
| MGMT | - | - |

#### Management API HTTP Device Configuration

```eos
!
management api http-commands
   protocol https
   no shutdown
   !
   vrf MGMT
      no shutdown
```

## Authentication

### Local Users

#### Local Users Summary

| User | Privilege | Role | Disabled | Shell |
| ---- | --------- | ---- | -------- | ----- |
| admin | 15 | network-admin | False | - |
| arista | 15 | network-admin | False | - |

#### Local Users Device Configuration

```eos
!
username admin privilege 15 role network-admin secret sha512 <removed>
username arista privilege 15 role network-admin secret sha512 <removed>
```

### Enable Password

Enable password has been disabled

## MLAG

### MLAG Summary

| Domain-id | Local-interface | Peer-address | Peer-link |
| --------- | --------------- | ------------ | --------- |
| DC1_L3_LEAFB-ML7 | Vlan4094 | 10.255.252.12 | Port-Channel631 |

Dual primary detection is disabled.

### MLAG Device Configuration

```eos
!
mlag configuration
   domain-id DC1_L3_LEAFB-ML7
   local-interface Vlan4094
   peer-address 10.255.252.12
   peer-link Port-Channel631
   reload-delay mlag 300
   reload-delay non-mlag 330
```

## Spanning Tree

### Spanning Tree Summary

STP mode: **mstp**

#### MSTP Instance and Priority

| Instance(s) | Priority |
| -------- | -------- |
| 0 | 4096 |

#### Global Spanning-Tree Settings

- Spanning Tree disabled for VLANs: **4093-4094**

### Spanning Tree Device Configuration

```eos
!
spanning-tree mode mstp
no spanning-tree vlan-id 4093-4094
spanning-tree mst 0 priority 4096
```

## Internal VLAN Allocation Policy

### Internal VLAN Allocation Policy Summary

| Policy Allocation | Range Beginning | Range Ending |
| ----------------- | --------------- | ------------ |
| ascending | 1006 | 1199 |

### Internal VLAN Allocation Policy Device Configuration

```eos
!
vlan internal order ascending range 1006 1199
```

## VLANs

### VLANs Summary

| VLAN ID | Name | Trunk Groups |
| ------- | ---- | ------------ |
| 4093 | MLAG_L3 | MLAG |
| 4094 | MLAG | MLAG |

### VLANs Device Configuration

```eos
!
vlan 4093
   name MLAG_L3
   trunk group MLAG
!
vlan 4094
   name MLAG
   trunk group MLAG
```

## Interfaces

### Ethernet Interfaces

#### Ethernet Interfaces Summary

##### L2

| Interface | Description | Mode | VLANs | Native VLAN | Trunk Group | Channel-Group |
| --------- | ----------- | ---- | ----- | ----------- | ----------- | ------------- |
| Ethernet63/1 | MLAG_n3-ethf-lf07_Ethernet63/1 | *trunk | *- | *- | *MLAG | 631 |
| Ethernet64/1 | MLAG_n3-ethf-lf07_Ethernet64/1 | *trunk | *- | *- | *MLAG | 631 |

*Inherited from Port-Channel Interface

##### IPv4

| Interface | Description | Channel Group | IP Address | VRF | MTU | Shutdown | ACL In | ACL Out |
| --------- | ----------- | ------------- | ---------- | --- | --- | -------- | ------ | ------- |
| Ethernet51/1 | P2P_n3-ethf-sp01_Ethernet29/1 | - | 10.216.0.169/31 | default | 9214 | False | - | - |
| Ethernet52/1 | P2P_n3-ethf-sp01_Ethernet30/1 | - | 10.216.0.171/31 | default | 9214 | False | - | - |
| Ethernet53/1 | P2P_n3-ethf-sp01_Ethernet31/1 | - | 10.216.0.173/31 | default | 9214 | False | - | - |
| Ethernet54/1 | P2P_n3-ethf-sp01_Ethernet32/1 | - | 10.216.0.175/31 | default | 9214 | False | - | - |
| Ethernet55/1 | P2P_n3-ethf-sp02_Ethernet29/1 | - | 10.216.0.177/31 | default | 9214 | False | - | - |
| Ethernet56/1 | P2P_n3-ethf-sp02_Ethernet30/1 | - | 10.216.0.179/31 | default | 9214 | False | - | - |
| Ethernet57/1 | P2P_n3-ethf-sp02_Ethernet31/1 | - | 10.216.0.181/31 | default | 9214 | False | - | - |
| Ethernet58/1 | P2P_n3-ethf-sp02_Ethernet32/1 | - | 10.216.0.183/31 | default | 9214 | False | - | - |
| Ethernet59/1 | P2P_n3-ethf-sp03_Ethernet29/1 | - | 10.216.0.185/31 | default | 9214 | False | - | - |
| Ethernet60/1 | P2P_n3-ethf-sp03_Ethernet30/1 | - | 10.216.0.187/31 | default | 9214 | False | - | - |
| Ethernet61/1 | P2P_n3-ethf-sp03_Ethernet31/1 | - | 10.216.0.189/31 | default | 9214 | False | - | - |
| Ethernet62/1 | P2P_n3-ethf-sp03_Ethernet32/1 | - | 10.216.0.191/31 | default | 9214 | False | - | - |

#### Ethernet Interfaces Device Configuration

```eos
!
interface Ethernet51/1
   description P2P_n3-ethf-sp01_Ethernet29/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.169/31
!
interface Ethernet52/1
   description P2P_n3-ethf-sp01_Ethernet30/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.171/31
!
interface Ethernet53/1
   description P2P_n3-ethf-sp01_Ethernet31/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.173/31
!
interface Ethernet54/1
   description P2P_n3-ethf-sp01_Ethernet32/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.175/31
!
interface Ethernet55/1
   description P2P_n3-ethf-sp02_Ethernet29/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.177/31
!
interface Ethernet56/1
   description P2P_n3-ethf-sp02_Ethernet30/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.179/31
!
interface Ethernet57/1
   description P2P_n3-ethf-sp02_Ethernet31/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.181/31
!
interface Ethernet58/1
   description P2P_n3-ethf-sp02_Ethernet32/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.183/31
!
interface Ethernet59/1
   description P2P_n3-ethf-sp03_Ethernet29/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.185/31
!
interface Ethernet60/1
   description P2P_n3-ethf-sp03_Ethernet30/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.187/31
!
interface Ethernet61/1
   description P2P_n3-ethf-sp03_Ethernet31/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.189/31
!
interface Ethernet62/1
   description P2P_n3-ethf-sp03_Ethernet32/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.191/31
!
interface Ethernet63/1
   description MLAG_n3-ethf-lf07_Ethernet63/1
   no shutdown
   channel-group 631 mode active
!
interface Ethernet64/1
   description MLAG_n3-ethf-lf07_Ethernet64/1
   no shutdown
   channel-group 631 mode active
```

### Port-Channel Interfaces

#### Port-Channel Interfaces Summary

##### L2

| Interface | Description | Mode | VLANs | Native VLAN | Trunk Group | LACP Fallback Timeout | LACP Fallback Mode | MLAG ID | EVPN ESI |
| --------- | ----------- | ---- | ----- | ----------- | ----------- | --------------------- | ------------------ | ------- | -------- |
| Port-Channel631 | MLAG_n3-ethf-lf07_Port-Channel631 | trunk | - | - | MLAG | - | - | - | - |

#### Port-Channel Interfaces Device Configuration

```eos
!
interface Port-Channel631
   description MLAG_n3-ethf-lf07_Port-Channel631
   no shutdown
   switchport mode trunk
   switchport trunk group MLAG
   switchport
```

### Loopback Interfaces

#### Loopback Interfaces Summary

##### IPv4

| Interface | Description | VRF | IP Address |
| --------- | ----------- | --- | ---------- |
| Loopback0 | ROUTER_ID | default | 10.216.254.11/32 |
| Loopback1 | VXLAN_TUNNEL_SOURCE | default | 10.216.255.10/32 |

##### IPv6

| Interface | Description | VRF | IPv6 Addresses |
| --------- | ----------- | --- | -------------- |
| Loopback0 | ROUTER_ID | default | - |
| Loopback1 | VXLAN_TUNNEL_SOURCE | default | - |

#### Loopback Interfaces Device Configuration

```eos
!
interface Loopback0
   description ROUTER_ID
   no shutdown
   ip address 10.216.254.11/32
!
interface Loopback1
   description VXLAN_TUNNEL_SOURCE
   no shutdown
   ip address 10.216.255.10/32
```

### VLAN Interfaces

#### VLAN Interfaces Summary

| Interface | Description | VRF | MTU | Shutdown |
| --------- | ----------- | --- | --- | -------- |
| Vlan4093 | MLAG_L3 | default | 9214 | False |
| Vlan4094 | MLAG | default | 9214 | False |

##### IPv4

| Interface | VRF | IP Address | IP Address Virtual | IP Router Virtual Address | ACL In | ACL Out |
| --------- | --- | ---------- | ------------------ | ------------------------- | ------ | ------- |
| Vlan4093 | default | 10.255.251.13/31 | - | - | - | - |
| Vlan4094 | default | 10.255.252.13/31 | - | - | - | - |

#### VLAN Interfaces Device Configuration

```eos
!
interface Vlan4093
   description MLAG_L3
   no shutdown
   mtu 9214
   ip address 10.255.251.13/31
!
interface Vlan4094
   description MLAG
   no shutdown
   mtu 9214
   no autostate
   ip address 10.255.252.13/31
```

### VXLAN Interface

#### VXLAN Interface Summary

| Setting | Value |
| ------- | ----- |
| Source Interface | Loopback1 |
| UDP port | 4789 |
| EVPN MLAG Shared Router MAC | mlag-system-id |

#### VXLAN Interface Device Configuration

```eos
!
interface Vxlan1
   description n3-ethf-lf08_VTEP
   vxlan source-interface Loopback1
   vxlan virtual-router encapsulation mac-address mlag-system-id
   vxlan udp-port 4789
```

## Routing

### Service Routing Protocols Model

Multi agent routing protocol model enabled

```eos
!
service routing protocols model multi-agent
```

### Virtual Router MAC Address

#### Virtual Router MAC Address Summary

Virtual Router MAC Address: 00:1c:73:00:00:aa

#### Virtual Router MAC Address Device Configuration

```eos
!
ip virtual-router mac-address 00:1c:73:00:00:aa
```

### IP Routing

#### IP Routing Summary

| VRF | Routing Enabled |
| --- | --------------- |
| default | True |
| MGMT | True |

#### IP Routing Device Configuration

```eos
!
ip routing
ip routing vrf MGMT
```

### IPv6 Routing

#### IPv6 Routing Summary

| VRF | Routing Enabled |
| --- | --------------- |
| default | False |
| MGMT | False |

### Static Routes

#### Static Routes Summary

| VRF | Destination Prefix | Next Hop IP | Exit interface | Administrative Distance | Tag | Route Name | Metric |
| --- | ------------------ | ----------- | -------------- | ----------------------- | --- | ---------- | ------ |
| MGMT | 0.0.0.0/0 | 10.219.35.254 | - | 1 | - | - | - |

#### Static Routes Device Configuration

```eos
!
ip route vrf MGMT 0.0.0.0/0 10.219.35.254
```

### Router BGP

ASN Notation: asplain

#### Router BGP Summary

| BGP AS | Router ID |
| ------ | --------- |
| 65107 | 10.216.254.11 |

| BGP Tuning |
| ---------- |
| no bgp default ipv4-unicast |
| maximum-paths 16 ecmp 16 |

#### Router BGP Peer Groups

##### EVPN-OVERLAY-PEERS

| Settings | Value |
| -------- | ----- |
| Address Family | evpn |
| Source | Loopback0 |
| BFD | True |
| Ebgp multihop | 3 |
| Send community | all |
| Maximum routes | 0 (no limit) |

##### IPv4-UNDERLAY-PEERS

| Settings | Value |
| -------- | ----- |
| Address Family | ipv4 |
| Send community | all |
| Maximum routes | 256000 |

##### MLAG-IPv4-UNDERLAY-PEER

| Settings | Value |
| -------- | ----- |
| Address Family | ipv4 |
| Remote AS | 65107 |
| Next-hop self | True |
| Send community | all |
| Maximum routes | 256000 |

#### BGP Neighbors

| Neighbor | Remote AS | VRF | Shutdown | Send-community | Maximum-routes | Maximum-accepted-routes | Maximum-advertised-routes | Allowas-in | BFD | RIB Pre-Policy Retain | Route-Reflector Client | Passive | TTL Max Hops |
| -------- | --------- | --- | -------- | -------------- | -------------- | ----------------------- | ------------------------- | ---------- | --- | --------------------- | ---------------------- | ------- | ------------ |
| 10.216.0.168 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.170 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.172 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.174 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.176 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.178 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.180 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.182 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.184 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.186 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.188 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.190 | 65000 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.254.1 | 65000 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.2 | 65000 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.3 | 65000 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.255.251.12 | Inherited from peer group MLAG-IPv4-UNDERLAY-PEER | default | - | Inherited from peer group MLAG-IPv4-UNDERLAY-PEER | Inherited from peer group MLAG-IPv4-UNDERLAY-PEER | - | - | - | - | - | - | - | - |

#### Router BGP EVPN Address Family

##### EVPN Peer Groups

| Peer Group | Activate | Route-map In | Route-map Out | Peer-tag In | Peer-tag Out | Encapsulation | Next-hop-self Source Interface |
| ---------- | -------- | ------------ | ------------- | ----------- | ------------ | ------------- | ------------------------------ |
| EVPN-OVERLAY-PEERS | True | - | - | - | - | default | - |

#### Router BGP Device Configuration

```eos
!
router bgp 65107
   router-id 10.216.254.11
   no bgp default ipv4-unicast
   maximum-paths 16 ecmp 16
   neighbor EVPN-OVERLAY-PEERS peer group
   neighbor EVPN-OVERLAY-PEERS update-source Loopback0
   neighbor EVPN-OVERLAY-PEERS bfd
   neighbor EVPN-OVERLAY-PEERS ebgp-multihop 3
   neighbor EVPN-OVERLAY-PEERS send-community
   neighbor EVPN-OVERLAY-PEERS maximum-routes 0
   neighbor IPv4-UNDERLAY-PEERS peer group
   neighbor IPv4-UNDERLAY-PEERS send-community
   neighbor IPv4-UNDERLAY-PEERS maximum-routes 256000
   neighbor MLAG-IPv4-UNDERLAY-PEER peer group
   neighbor MLAG-IPv4-UNDERLAY-PEER remote-as 65107
   neighbor MLAG-IPv4-UNDERLAY-PEER next-hop-self
   neighbor MLAG-IPv4-UNDERLAY-PEER description n3-ethf-lf07
   neighbor MLAG-IPv4-UNDERLAY-PEER route-map RM-MLAG-PEER-IN in
   neighbor MLAG-IPv4-UNDERLAY-PEER send-community
   neighbor MLAG-IPv4-UNDERLAY-PEER maximum-routes 256000
   neighbor 10.216.0.168 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.168 remote-as 65000
   neighbor 10.216.0.168 description n3-ethf-sp01_Ethernet29/1
   neighbor 10.216.0.170 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.170 remote-as 65000
   neighbor 10.216.0.170 description n3-ethf-sp01_Ethernet30/1
   neighbor 10.216.0.172 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.172 remote-as 65000
   neighbor 10.216.0.172 description n3-ethf-sp01_Ethernet31/1
   neighbor 10.216.0.174 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.174 remote-as 65000
   neighbor 10.216.0.174 description n3-ethf-sp01_Ethernet32/1
   neighbor 10.216.0.176 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.176 remote-as 65000
   neighbor 10.216.0.176 description n3-ethf-sp02_Ethernet29/1
   neighbor 10.216.0.178 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.178 remote-as 65000
   neighbor 10.216.0.178 description n3-ethf-sp02_Ethernet30/1
   neighbor 10.216.0.180 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.180 remote-as 65000
   neighbor 10.216.0.180 description n3-ethf-sp02_Ethernet31/1
   neighbor 10.216.0.182 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.182 remote-as 65000
   neighbor 10.216.0.182 description n3-ethf-sp02_Ethernet32/1
   neighbor 10.216.0.184 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.184 remote-as 65000
   neighbor 10.216.0.184 description n3-ethf-sp03_Ethernet29/1
   neighbor 10.216.0.186 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.186 remote-as 65000
   neighbor 10.216.0.186 description n3-ethf-sp03_Ethernet30/1
   neighbor 10.216.0.188 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.188 remote-as 65000
   neighbor 10.216.0.188 description n3-ethf-sp03_Ethernet31/1
   neighbor 10.216.0.190 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.190 remote-as 65000
   neighbor 10.216.0.190 description n3-ethf-sp03_Ethernet32/1
   neighbor 10.216.254.1 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.1 remote-as 65000
   neighbor 10.216.254.1 description n3-ethf-sp01_Loopback0
   neighbor 10.216.254.2 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.2 remote-as 65000
   neighbor 10.216.254.2 description n3-ethf-sp02_Loopback0
   neighbor 10.216.254.3 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.3 remote-as 65000
   neighbor 10.216.254.3 description n3-ethf-sp03_Loopback0
   neighbor 10.255.251.12 peer group MLAG-IPv4-UNDERLAY-PEER
   neighbor 10.255.251.12 description n3-ethf-lf07_Vlan4093
   redistribute connected route-map RM-CONN-2-BGP
   !
   address-family evpn
      neighbor EVPN-OVERLAY-PEERS activate
   !
   address-family ipv4
      no neighbor EVPN-OVERLAY-PEERS activate
      neighbor IPv4-UNDERLAY-PEERS activate
      neighbor MLAG-IPv4-UNDERLAY-PEER activate
```

## BFD

### Router BFD

#### Router BFD Multihop Summary

| Interval | Minimum RX | Multiplier |
| -------- | ---------- | ---------- |
| 300 | 300 | 3 |

#### Router BFD Device Configuration

```eos
!
router bfd
   multihop interval 300 min-rx 300 multiplier 3
```

## Multicast

### IP IGMP Snooping

#### IP IGMP Snooping Summary

| IGMP Snooping | Fast Leave | Interface Restart Query | Proxy | Restart Query Interval | Robustness Variable |
| ------------- | ---------- | ----------------------- | ----- | ---------------------- | ------------------- |
| Enabled | - | - | - | - | - |

#### IP IGMP Snooping Device Configuration

```eos
```

## Filters

### Prefix-lists

#### Prefix-lists Summary

##### PL-LOOPBACKS-EVPN-OVERLAY

| Sequence | Action |
| -------- | ------ |
| 10 | permit 10.216.254.0/24 eq 32 |
| 20 | permit 10.216.255.0/24 eq 32 |

#### Prefix-lists Device Configuration

```eos
!
ip prefix-list PL-LOOPBACKS-EVPN-OVERLAY
   seq 10 permit 10.216.254.0/24 eq 32
   seq 20 permit 10.216.255.0/24 eq 32
```

### Route-maps

#### Route-maps Summary

##### RM-CONN-2-BGP

| Sequence | Type | Match | Set | Sub-Route-Map | Continue |
| -------- | ---- | ----- | --- | ------------- | -------- |
| 10 | permit | ip address prefix-list PL-LOOPBACKS-EVPN-OVERLAY | - | - | - |

##### RM-MLAG-PEER-IN

| Sequence | Type | Match | Set | Sub-Route-Map | Continue |
| -------- | ---- | ----- | --- | ------------- | -------- |
| 10 | permit | - | origin incomplete | - | - |

#### Route-maps Device Configuration

```eos
!
route-map RM-CONN-2-BGP permit 10
   match ip address prefix-list PL-LOOPBACKS-EVPN-OVERLAY
!
route-map RM-MLAG-PEER-IN permit 10
   description Make routes learned over MLAG Peer-link less preferred on spines to ensure optimal routing
   set origin incomplete
```

## VRF Instances

### VRF Instances Summary

| VRF Name | IP Routing |
| -------- | ---------- |
| MGMT | enabled |

### VRF Instances Device Configuration

```eos
!
vrf instance MGMT
```

## EOS CLI Device Configuration

```eos
!
load-interval default 1
```
