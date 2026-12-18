# n3-ethf-sp02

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
- [Spanning Tree](#spanning-tree)
  - [Spanning Tree Summary](#spanning-tree-summary)
  - [Spanning Tree Device Configuration](#spanning-tree-device-configuration)
- [Internal VLAN Allocation Policy](#internal-vlan-allocation-policy)
  - [Internal VLAN Allocation Policy Summary](#internal-vlan-allocation-policy-summary)
  - [Internal VLAN Allocation Policy Device Configuration](#internal-vlan-allocation-policy-device-configuration)
- [Interfaces](#interfaces)
  - [Ethernet Interfaces](#ethernet-interfaces)
  - [Loopback Interfaces](#loopback-interfaces)
- [Routing](#routing)
  - [Service Routing Protocols Model](#service-routing-protocols-model)
  - [IP Routing](#ip-routing)
  - [IPv6 Routing](#ipv6-routing)
  - [Static Routes](#static-routes)
  - [Router BGP](#router-bgp)
- [BFD](#bfd)
  - [Router BFD](#router-bfd)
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
| Management1 | OOB_MANAGEMENT | oob | MGMT | 10.219.32.2/22 | 10.219.35.254 |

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
   ip address 10.219.32.2/22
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

## Spanning Tree

### Spanning Tree Summary

STP mode: **none**

### Spanning Tree Device Configuration

```eos
!
spanning-tree mode none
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

## Interfaces

### Ethernet Interfaces

#### Ethernet Interfaces Summary

##### L2

| Interface | Description | Mode | VLANs | Native VLAN | Trunk Group | Channel-Group |
| --------- | ----------- | ---- | ----- | ----------- | ----------- | ------------- |

*Inherited from Port-Channel Interface

##### IPv4

| Interface | Description | Channel Group | IP Address | VRF | MTU | Shutdown | ACL In | ACL Out |
| --------- | ----------- | ------------- | ---------- | --- | --- | -------- | ------ | ------- |
| Ethernet1/1 | P2P_n3-ethf-lf01_Ethernet55/1 | - | 10.216.0.8/31 | default | 9214 | False | - | - |
| Ethernet2/1 | P2P_n3-ethf-lf01_Ethernet56/1 | - | 10.216.0.10/31 | default | 9214 | False | - | - |
| Ethernet3/1 | P2P_n3-ethf-lf01_Ethernet57/1 | - | 10.216.0.12/31 | default | 9214 | False | - | - |
| Ethernet4/1 | P2P_n3-ethf-lf01_Ethernet58/1 | - | 10.216.0.14/31 | default | 9214 | False | - | - |
| Ethernet5/1 | P2P_n3-ethf-lf02_Ethernet55/1 | - | 10.216.0.32/31 | default | 9214 | False | - | - |
| Ethernet6/1 | P2P_n3-ethf-lf02_Ethernet56/1 | - | 10.216.0.34/31 | default | 9214 | False | - | - |
| Ethernet7/1 | P2P_n3-ethf-lf02_Ethernet57/1 | - | 10.216.0.36/31 | default | 9214 | False | - | - |
| Ethernet8/1 | P2P_n3-ethf-lf02_Ethernet58/1 | - | 10.216.0.38/31 | default | 9214 | False | - | - |
| Ethernet9/1 | P2P_n3-ethf-lf03_Ethernet55/1 | - | 10.216.0.56/31 | default | 9214 | False | - | - |
| Ethernet10/1 | P2P_n3-ethf-lf03_Ethernet56/1 | - | 10.216.0.58/31 | default | 9214 | False | - | - |
| Ethernet11/1 | P2P_n3-ethf-lf03_Ethernet57/1 | - | 10.216.0.60/31 | default | 9214 | False | - | - |
| Ethernet12/1 | P2P_n3-ethf-lf03_Ethernet58/1 | - | 10.216.0.62/31 | default | 9214 | False | - | - |
| Ethernet13/1 | P2P_n3-ethf-lf04_Ethernet55/1 | - | 10.216.0.80/31 | default | 9214 | False | - | - |
| Ethernet14/1 | P2P_n3-ethf-lf04_Ethernet56/1 | - | 10.216.0.82/31 | default | 9214 | False | - | - |
| Ethernet15/1 | P2P_n3-ethf-lf04_Ethernet57/1 | - | 10.216.0.84/31 | default | 9214 | False | - | - |
| Ethernet16/1 | P2P_n3-ethf-lf04_Ethernet58/1 | - | 10.216.0.86/31 | default | 9214 | False | - | - |
| Ethernet17/1 | P2P_n3-ethf-lf05_Ethernet55/1 | - | 10.216.0.104/31 | default | 9214 | False | - | - |
| Ethernet18/1 | P2P_n3-ethf-lf05_Ethernet56/1 | - | 10.216.0.106/31 | default | 9214 | False | - | - |
| Ethernet19/1 | P2P_n3-ethf-lf05_Ethernet57/1 | - | 10.216.0.108/31 | default | 9214 | False | - | - |
| Ethernet20/1 | P2P_n3-ethf-lf05_Ethernet58/1 | - | 10.216.0.110/31 | default | 9214 | False | - | - |
| Ethernet21/1 | P2P_n3-ethf-lf06_Ethernet55/1 | - | 10.216.0.128/31 | default | 9214 | False | - | - |
| Ethernet22/1 | P2P_n3-ethf-lf06_Ethernet56/1 | - | 10.216.0.130/31 | default | 9214 | False | - | - |
| Ethernet23/1 | P2P_n3-ethf-lf06_Ethernet57/1 | - | 10.216.0.132/31 | default | 9214 | False | - | - |
| Ethernet24/1 | P2P_n3-ethf-lf06_Ethernet58/1 | - | 10.216.0.134/31 | default | 9214 | False | - | - |
| Ethernet25/1 | P2P_n3-ethf-lf07_Ethernet55/1 | - | 10.216.0.152/31 | default | 9214 | False | - | - |
| Ethernet26/1 | P2P_n3-ethf-lf07_Ethernet56/1 | - | 10.216.0.154/31 | default | 9214 | False | - | - |
| Ethernet27/1 | P2P_n3-ethf-lf07_Ethernet57/1 | - | 10.216.0.156/31 | default | 9214 | False | - | - |
| Ethernet28/1 | P2P_n3-ethf-lf07_Ethernet58/1 | - | 10.216.0.158/31 | default | 9214 | False | - | - |
| Ethernet29/1 | P2P_n3-ethf-lf08_Ethernet55/1 | - | 10.216.0.176/31 | default | 9214 | False | - | - |
| Ethernet30/1 | P2P_n3-ethf-lf08_Ethernet56/1 | - | 10.216.0.178/31 | default | 9214 | False | - | - |
| Ethernet31/1 | P2P_n3-ethf-lf08_Ethernet57/1 | - | 10.216.0.180/31 | default | 9214 | False | - | - |
| Ethernet32/1 | P2P_n3-ethf-lf08_Ethernet58/1 | - | 10.216.0.182/31 | default | 9214 | False | - | - |
| Ethernet33/1 | P2P_n3-ethf-lf09_Ethernet55/1 | - | 10.216.0.200/31 | default | 9214 | False | - | - |
| Ethernet34/1 | P2P_n3-ethf-lf09_Ethernet56/1 | - | 10.216.0.202/31 | default | 9214 | False | - | - |
| Ethernet35/1 | P2P_n3-ethf-lf09_Ethernet57/1 | - | 10.216.0.204/31 | default | 9214 | False | - | - |
| Ethernet36/1 | P2P_n3-ethf-lf09_Ethernet58/1 | - | 10.216.0.206/31 | default | 9214 | False | - | - |
| Ethernet37/1 | P2P_n3-ethf-lf10_Ethernet55/1 | - | 10.216.0.224/31 | default | 9214 | False | - | - |
| Ethernet38/1 | P2P_n3-ethf-lf10_Ethernet56/1 | - | 10.216.0.226/31 | default | 9214 | False | - | - |
| Ethernet39/1 | P2P_n3-ethf-lf10_Ethernet57/1 | - | 10.216.0.228/31 | default | 9214 | False | - | - |
| Ethernet40/1 | P2P_n3-ethf-lf10_Ethernet58/1 | - | 10.216.0.230/31 | default | 9214 | False | - | - |
| Ethernet41/1 | P2P_n3-ethf-lf11_Ethernet55/1 | - | 10.216.0.248/31 | default | 9214 | False | - | - |
| Ethernet42/1 | P2P_n3-ethf-lf11_Ethernet56/1 | - | 10.216.0.250/31 | default | 9214 | False | - | - |
| Ethernet43/1 | P2P_n3-ethf-lf11_Ethernet57/1 | - | 10.216.0.252/31 | default | 9214 | False | - | - |
| Ethernet44/1 | P2P_n3-ethf-lf11_Ethernet58/1 | - | 10.216.0.254/31 | default | 9214 | False | - | - |
| Ethernet45/1 | P2P_n3-ethf-lf12_Ethernet55/1 | - | 10.216.1.16/31 | default | 9214 | False | - | - |
| Ethernet46/1 | P2P_n3-ethf-lf12_Ethernet56/1 | - | 10.216.1.18/31 | default | 9214 | False | - | - |
| Ethernet47/1 | P2P_n3-ethf-lf12_Ethernet57/1 | - | 10.216.1.20/31 | default | 9214 | False | - | - |
| Ethernet48/1 | P2P_n3-ethf-lf12_Ethernet58/1 | - | 10.216.1.22/31 | default | 9214 | False | - | - |
| Ethernet49/1 | P2P_n3-ethf-lf13_Ethernet55/1 | - | 10.216.1.40/31 | default | 9214 | False | - | - |
| Ethernet50/1 | P2P_n3-ethf-lf13_Ethernet56/1 | - | 10.216.1.42/31 | default | 9214 | False | - | - |
| Ethernet51/1 | P2P_n3-ethf-lf13_Ethernet57/1 | - | 10.216.1.44/31 | default | 9214 | False | - | - |
| Ethernet52/1 | P2P_n3-ethf-lf13_Ethernet58/1 | - | 10.216.1.46/31 | default | 9214 | False | - | - |
| Ethernet53/1 | P2P_n3-ethf-lf14_Ethernet55/1 | - | 10.216.1.64/31 | default | 9214 | False | - | - |
| Ethernet54/1 | P2P_n3-ethf-lf14_Ethernet56/1 | - | 10.216.1.66/31 | default | 9214 | False | - | - |
| Ethernet55/1 | P2P_n3-ethf-lf14_Ethernet57/1 | - | 10.216.1.68/31 | default | 9214 | False | - | - |
| Ethernet56/1 | P2P_n3-ethf-lf14_Ethernet58/1 | - | 10.216.1.70/31 | default | 9214 | False | - | - |
| Ethernet57/1 | P2P_n3-ethf-lf16_Ethernet54/1 | - | 10.216.2.60/31 | default | 9214 | False | - | - |
| Ethernet57/3 | P2P_n3-ethf-lf18_Ethernet54/1 | - | 10.216.2.68/31 | default | 9214 | False | - | - |
| Ethernet57/5 | P2P_n3-ethf-lf20_Ethernet54/1 | - | 10.216.2.76/31 | default | 9214 | False | - | - |
| Ethernet57/7 | P2P_n3-ethf-lf22_Ethernet54/1 | - | 10.216.2.84/31 | default | 9214 | False | - | - |
| Ethernet58/1 | P2P_n3-ethf-lf24_Ethernet54/1 | - | 10.216.2.92/31 | default | 9214 | False | - | - |
| Ethernet58/3 | P2P_n3-ethf-lf26_Ethernet54/1 | - | 10.216.2.100/31 | default | 9214 | False | - | - |
| Ethernet58/5 | P2P_n3-ethf-br01_Ethernet52/1 | - | 10.216.2.186/31 | default | 9214 | False | - | - |
| Ethernet59/1 | P2P_n3-ethf-lf28_Ethernet54/1 | - | 10.216.2.108/31 | default | 9214 | False | - | - |
| Ethernet59/3 | P2P_n3-ethf-lf30_Ethernet54/1 | - | 10.216.2.116/31 | default | 9214 | False | - | - |
| Ethernet59/5 | P2P_n3-ethf-lf32_Ethernet54/1 | - | 10.216.2.124/31 | default | 9214 | False | - | - |
| Ethernet59/7 | P2P_n3-ethf-lf34_Ethernet54/1 | - | 10.216.2.132/31 | default | 9214 | False | - | - |
| Ethernet60/1 | P2P_n3-ethf-lf36_Ethernet54/1 | - | 10.216.2.140/31 | default | 9214 | False | - | - |
| Ethernet60/3 | P2P_n3-ethf-br02_Ethernet52/1 | - | 10.216.2.190/31 | default | 9214 | False | - | - |
| Ethernet61/1 | P2P_n3-ethf-lf40_Ethernet54/1 | - | 10.216.2.156/31 | default | 9214 | False | - | - |
| Ethernet61/3 | P2P_n3-ethf-lf41_Ethernet54/1 | - | 10.216.2.162/31 | default | 9214 | False | - | - |
| Ethernet61/5 | P2P_n3-ethf-lf42_Ethernet54/1 | - | 10.216.2.166/31 | default | 9214 | False | - | - |
| Ethernet61/7 | P2P_n3-ethf-lf43_Ethernet54/1 | - | 10.216.2.170/31 | default | 9214 | False | - | - |
| Ethernet62/1 | P2P_n3-ethf-lf44_Ethernet54/1 | - | 10.216.2.174/31 | default | 9214 | False | - | - |
| Ethernet63/1 | P2P_n3-ethf-lf38_Ethernet54/1 | - | 10.216.2.148/31 | default | 9214 | False | - | - |
| Ethernet64/1 | P2P_n3-eths-lf02_Ethernet30/1 | - | 10.216.2.180/31 | default | 9214 | False | - | - |

#### Ethernet Interfaces Device Configuration

```eos
!
interface Ethernet1/1
   description P2P_n3-ethf-lf01_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.8/31
!
interface Ethernet2/1
   description P2P_n3-ethf-lf01_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.10/31
!
interface Ethernet3/1
   description P2P_n3-ethf-lf01_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.12/31
!
interface Ethernet4/1
   description P2P_n3-ethf-lf01_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.14/31
!
interface Ethernet5/1
   description P2P_n3-ethf-lf02_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.32/31
!
interface Ethernet6/1
   description P2P_n3-ethf-lf02_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.34/31
!
interface Ethernet7/1
   description P2P_n3-ethf-lf02_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.36/31
!
interface Ethernet8/1
   description P2P_n3-ethf-lf02_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.38/31
!
interface Ethernet9/1
   description P2P_n3-ethf-lf03_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.56/31
!
interface Ethernet10/1
   description P2P_n3-ethf-lf03_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.58/31
!
interface Ethernet11/1
   description P2P_n3-ethf-lf03_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.60/31
!
interface Ethernet12/1
   description P2P_n3-ethf-lf03_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.62/31
!
interface Ethernet13/1
   description P2P_n3-ethf-lf04_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.80/31
!
interface Ethernet14/1
   description P2P_n3-ethf-lf04_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.82/31
!
interface Ethernet15/1
   description P2P_n3-ethf-lf04_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.84/31
!
interface Ethernet16/1
   description P2P_n3-ethf-lf04_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.86/31
!
interface Ethernet17/1
   description P2P_n3-ethf-lf05_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.104/31
!
interface Ethernet18/1
   description P2P_n3-ethf-lf05_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.106/31
!
interface Ethernet19/1
   description P2P_n3-ethf-lf05_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.108/31
!
interface Ethernet20/1
   description P2P_n3-ethf-lf05_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.110/31
!
interface Ethernet21/1
   description P2P_n3-ethf-lf06_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.128/31
!
interface Ethernet22/1
   description P2P_n3-ethf-lf06_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.130/31
!
interface Ethernet23/1
   description P2P_n3-ethf-lf06_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.132/31
!
interface Ethernet24/1
   description P2P_n3-ethf-lf06_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.134/31
!
interface Ethernet25/1
   description P2P_n3-ethf-lf07_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.152/31
!
interface Ethernet26/1
   description P2P_n3-ethf-lf07_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.154/31
!
interface Ethernet27/1
   description P2P_n3-ethf-lf07_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.156/31
!
interface Ethernet28/1
   description P2P_n3-ethf-lf07_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.158/31
!
interface Ethernet29/1
   description P2P_n3-ethf-lf08_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.176/31
!
interface Ethernet30/1
   description P2P_n3-ethf-lf08_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.178/31
!
interface Ethernet31/1
   description P2P_n3-ethf-lf08_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.180/31
!
interface Ethernet32/1
   description P2P_n3-ethf-lf08_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.182/31
!
interface Ethernet33/1
   description P2P_n3-ethf-lf09_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.200/31
!
interface Ethernet34/1
   description P2P_n3-ethf-lf09_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.202/31
!
interface Ethernet35/1
   description P2P_n3-ethf-lf09_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.204/31
!
interface Ethernet36/1
   description P2P_n3-ethf-lf09_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.206/31
!
interface Ethernet37/1
   description P2P_n3-ethf-lf10_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.224/31
!
interface Ethernet38/1
   description P2P_n3-ethf-lf10_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.226/31
!
interface Ethernet39/1
   description P2P_n3-ethf-lf10_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.228/31
!
interface Ethernet40/1
   description P2P_n3-ethf-lf10_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.230/31
!
interface Ethernet41/1
   description P2P_n3-ethf-lf11_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.248/31
!
interface Ethernet42/1
   description P2P_n3-ethf-lf11_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.250/31
!
interface Ethernet43/1
   description P2P_n3-ethf-lf11_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.252/31
!
interface Ethernet44/1
   description P2P_n3-ethf-lf11_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.254/31
!
interface Ethernet45/1
   description P2P_n3-ethf-lf12_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.16/31
!
interface Ethernet46/1
   description P2P_n3-ethf-lf12_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.18/31
!
interface Ethernet47/1
   description P2P_n3-ethf-lf12_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.20/31
!
interface Ethernet48/1
   description P2P_n3-ethf-lf12_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.22/31
!
interface Ethernet49/1
   description P2P_n3-ethf-lf13_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.40/31
!
interface Ethernet50/1
   description P2P_n3-ethf-lf13_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.42/31
!
interface Ethernet51/1
   description P2P_n3-ethf-lf13_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.44/31
!
interface Ethernet52/1
   description P2P_n3-ethf-lf13_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.46/31
!
interface Ethernet53/1
   description P2P_n3-ethf-lf14_Ethernet55/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.64/31
!
interface Ethernet54/1
   description P2P_n3-ethf-lf14_Ethernet56/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.66/31
!
interface Ethernet55/1
   description P2P_n3-ethf-lf14_Ethernet57/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.68/31
!
interface Ethernet56/1
   description P2P_n3-ethf-lf14_Ethernet58/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.70/31
!
interface Ethernet57/1
   description P2P_n3-ethf-lf16_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.60/31
!
interface Ethernet57/3
   description P2P_n3-ethf-lf18_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.68/31
!
interface Ethernet57/5
   description P2P_n3-ethf-lf20_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.76/31
!
interface Ethernet57/7
   description P2P_n3-ethf-lf22_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.84/31
!
interface Ethernet58/1
   description P2P_n3-ethf-lf24_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.92/31
!
interface Ethernet58/3
   description P2P_n3-ethf-lf26_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.100/31
!
interface Ethernet58/5
   description P2P_n3-ethf-br01_Ethernet52/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.186/31
!
interface Ethernet59/1
   description P2P_n3-ethf-lf28_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.108/31
!
interface Ethernet59/3
   description P2P_n3-ethf-lf30_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.116/31
!
interface Ethernet59/5
   description P2P_n3-ethf-lf32_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.124/31
!
interface Ethernet59/7
   description P2P_n3-ethf-lf34_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.132/31
!
interface Ethernet60/1
   description P2P_n3-ethf-lf36_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.140/31
!
interface Ethernet60/3
   description P2P_n3-ethf-br02_Ethernet52/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.190/31
!
interface Ethernet61/1
   description P2P_n3-ethf-lf40_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.156/31
!
interface Ethernet61/3
   description P2P_n3-ethf-lf41_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.162/31
!
interface Ethernet61/5
   description P2P_n3-ethf-lf42_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.166/31
!
interface Ethernet61/7
   description P2P_n3-ethf-lf43_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.170/31
!
interface Ethernet62/1
   description P2P_n3-ethf-lf44_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.174/31
!
interface Ethernet63/1
   description P2P_n3-ethf-lf38_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.148/31
!
interface Ethernet64/1
   description P2P_n3-eths-lf02_Ethernet30/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.180/31
```

### Loopback Interfaces

#### Loopback Interfaces Summary

##### IPv4

| Interface | Description | VRF | IP Address |
| --------- | ----------- | --- | ---------- |
| Loopback0 | ROUTER_ID | default | 10.216.254.2/32 |

##### IPv6

| Interface | Description | VRF | IPv6 Addresses |
| --------- | ----------- | --- | -------------- |
| Loopback0 | ROUTER_ID | default | - |

#### Loopback Interfaces Device Configuration

```eos
!
interface Loopback0
   description ROUTER_ID
   no shutdown
   ip address 10.216.254.2/32
```

## Routing

### Service Routing Protocols Model

Multi agent routing protocol model enabled

```eos
!
service routing protocols model multi-agent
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
| 65000 | 10.216.254.2 |

| BGP Tuning |
| ---------- |
| no bgp default ipv4-unicast |
| maximum-paths 16 ecmp 16 |

#### Router BGP Peer Groups

##### EVPN-OVERLAY-PEERS

| Settings | Value |
| -------- | ----- |
| Address Family | evpn |
| Next-hop unchanged | True |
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

#### BGP Neighbors

| Neighbor | Remote AS | VRF | Shutdown | Send-community | Maximum-routes | Maximum-accepted-routes | Maximum-advertised-routes | Allowas-in | BFD | RIB Pre-Policy Retain | Route-Reflector Client | Passive | TTL Max Hops |
| -------- | --------- | --- | -------- | -------------- | -------------- | ----------------------- | ------------------------- | ---------- | --- | --------------------- | ---------------------- | ------- | ------------ |
| 10.216.0.9 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.11 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.13 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.15 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.33 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.35 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.37 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.39 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.57 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.59 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.61 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.63 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.81 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.83 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.85 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.87 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.105 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.107 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.109 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.111 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.129 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.131 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.133 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.135 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.153 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.155 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.157 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.159 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.177 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.179 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.181 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.183 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.201 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.203 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.205 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.207 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.225 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.227 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.229 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.231 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.249 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.251 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.253 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.255 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.17 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.19 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.21 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.23 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.41 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.43 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.45 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.47 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.65 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.67 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.69 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.71 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.61 | 65115 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.69 | 65117 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.77 | 65119 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.85 | 65121 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.93 | 65123 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.101 | 65125 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.109 | 65127 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.117 | 65129 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.125 | 65131 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.133 | 65133 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.141 | 65135 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.149 | 65137 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.157 | 65139 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.163 | 65141 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.167 | 65141 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.171 | 65143 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.175 | 65143 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.181 | 65151 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.187 | 65161 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.191 | 65161 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.254.4 | 65101 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.5 | 65101 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.6 | 65103 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.7 | 65103 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.8 | 65105 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.9 | 65105 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.10 | 65107 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.11 | 65107 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.12 | 65109 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.13 | 65109 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.14 | 65111 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.15 | 65111 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.16 | 65113 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.17 | 65113 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.19 | 65115 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.21 | 65117 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.23 | 65119 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.25 | 65121 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.27 | 65123 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.29 | 65125 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.31 | 65127 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.33 | 65129 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.35 | 65131 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.37 | 65133 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.39 | 65135 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.41 | 65137 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.43 | 65139 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.44 | 65141 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.45 | 65141 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.46 | 65143 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.47 | 65143 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.49 | 65151 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.50 | 65161 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.51 | 65161 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |

#### Router BGP EVPN Address Family

##### EVPN Peer Groups

| Peer Group | Activate | Route-map In | Route-map Out | Peer-tag In | Peer-tag Out | Encapsulation | Next-hop-self Source Interface |
| ---------- | -------- | ------------ | ------------- | ----------- | ------------ | ------------- | ------------------------------ |
| EVPN-OVERLAY-PEERS | True | - | - | - | - | default | - |

#### Router BGP Device Configuration

```eos
!
router bgp 65000
   router-id 10.216.254.2
   no bgp default ipv4-unicast
   maximum-paths 16 ecmp 16
   neighbor EVPN-OVERLAY-PEERS peer group
   neighbor EVPN-OVERLAY-PEERS next-hop-unchanged
   neighbor EVPN-OVERLAY-PEERS update-source Loopback0
   neighbor EVPN-OVERLAY-PEERS bfd
   neighbor EVPN-OVERLAY-PEERS ebgp-multihop 3
   neighbor EVPN-OVERLAY-PEERS send-community
   neighbor EVPN-OVERLAY-PEERS maximum-routes 0
   neighbor IPv4-UNDERLAY-PEERS peer group
   neighbor IPv4-UNDERLAY-PEERS send-community
   neighbor IPv4-UNDERLAY-PEERS maximum-routes 256000
   neighbor 10.216.0.9 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.9 remote-as 65101
   neighbor 10.216.0.9 description n3-ethf-lf01_Ethernet55/1
   neighbor 10.216.0.11 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.11 remote-as 65101
   neighbor 10.216.0.11 description n3-ethf-lf01_Ethernet56/1
   neighbor 10.216.0.13 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.13 remote-as 65101
   neighbor 10.216.0.13 description n3-ethf-lf01_Ethernet57/1
   neighbor 10.216.0.15 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.15 remote-as 65101
   neighbor 10.216.0.15 description n3-ethf-lf01_Ethernet58/1
   neighbor 10.216.0.33 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.33 remote-as 65101
   neighbor 10.216.0.33 description n3-ethf-lf02_Ethernet55/1
   neighbor 10.216.0.35 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.35 remote-as 65101
   neighbor 10.216.0.35 description n3-ethf-lf02_Ethernet56/1
   neighbor 10.216.0.37 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.37 remote-as 65101
   neighbor 10.216.0.37 description n3-ethf-lf02_Ethernet57/1
   neighbor 10.216.0.39 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.39 remote-as 65101
   neighbor 10.216.0.39 description n3-ethf-lf02_Ethernet58/1
   neighbor 10.216.0.57 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.57 remote-as 65103
   neighbor 10.216.0.57 description n3-ethf-lf03_Ethernet55/1
   neighbor 10.216.0.59 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.59 remote-as 65103
   neighbor 10.216.0.59 description n3-ethf-lf03_Ethernet56/1
   neighbor 10.216.0.61 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.61 remote-as 65103
   neighbor 10.216.0.61 description n3-ethf-lf03_Ethernet57/1
   neighbor 10.216.0.63 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.63 remote-as 65103
   neighbor 10.216.0.63 description n3-ethf-lf03_Ethernet58/1
   neighbor 10.216.0.81 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.81 remote-as 65103
   neighbor 10.216.0.81 description n3-ethf-lf04_Ethernet55/1
   neighbor 10.216.0.83 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.83 remote-as 65103
   neighbor 10.216.0.83 description n3-ethf-lf04_Ethernet56/1
   neighbor 10.216.0.85 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.85 remote-as 65103
   neighbor 10.216.0.85 description n3-ethf-lf04_Ethernet57/1
   neighbor 10.216.0.87 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.87 remote-as 65103
   neighbor 10.216.0.87 description n3-ethf-lf04_Ethernet58/1
   neighbor 10.216.0.105 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.105 remote-as 65105
   neighbor 10.216.0.105 description n3-ethf-lf05_Ethernet55/1
   neighbor 10.216.0.107 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.107 remote-as 65105
   neighbor 10.216.0.107 description n3-ethf-lf05_Ethernet56/1
   neighbor 10.216.0.109 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.109 remote-as 65105
   neighbor 10.216.0.109 description n3-ethf-lf05_Ethernet57/1
   neighbor 10.216.0.111 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.111 remote-as 65105
   neighbor 10.216.0.111 description n3-ethf-lf05_Ethernet58/1
   neighbor 10.216.0.129 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.129 remote-as 65105
   neighbor 10.216.0.129 description n3-ethf-lf06_Ethernet55/1
   neighbor 10.216.0.131 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.131 remote-as 65105
   neighbor 10.216.0.131 description n3-ethf-lf06_Ethernet56/1
   neighbor 10.216.0.133 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.133 remote-as 65105
   neighbor 10.216.0.133 description n3-ethf-lf06_Ethernet57/1
   neighbor 10.216.0.135 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.135 remote-as 65105
   neighbor 10.216.0.135 description n3-ethf-lf06_Ethernet58/1
   neighbor 10.216.0.153 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.153 remote-as 65107
   neighbor 10.216.0.153 description n3-ethf-lf07_Ethernet55/1
   neighbor 10.216.0.155 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.155 remote-as 65107
   neighbor 10.216.0.155 description n3-ethf-lf07_Ethernet56/1
   neighbor 10.216.0.157 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.157 remote-as 65107
   neighbor 10.216.0.157 description n3-ethf-lf07_Ethernet57/1
   neighbor 10.216.0.159 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.159 remote-as 65107
   neighbor 10.216.0.159 description n3-ethf-lf07_Ethernet58/1
   neighbor 10.216.0.177 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.177 remote-as 65107
   neighbor 10.216.0.177 description n3-ethf-lf08_Ethernet55/1
   neighbor 10.216.0.179 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.179 remote-as 65107
   neighbor 10.216.0.179 description n3-ethf-lf08_Ethernet56/1
   neighbor 10.216.0.181 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.181 remote-as 65107
   neighbor 10.216.0.181 description n3-ethf-lf08_Ethernet57/1
   neighbor 10.216.0.183 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.183 remote-as 65107
   neighbor 10.216.0.183 description n3-ethf-lf08_Ethernet58/1
   neighbor 10.216.0.201 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.201 remote-as 65109
   neighbor 10.216.0.201 description n3-ethf-lf09_Ethernet55/1
   neighbor 10.216.0.203 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.203 remote-as 65109
   neighbor 10.216.0.203 description n3-ethf-lf09_Ethernet56/1
   neighbor 10.216.0.205 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.205 remote-as 65109
   neighbor 10.216.0.205 description n3-ethf-lf09_Ethernet57/1
   neighbor 10.216.0.207 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.207 remote-as 65109
   neighbor 10.216.0.207 description n3-ethf-lf09_Ethernet58/1
   neighbor 10.216.0.225 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.225 remote-as 65109
   neighbor 10.216.0.225 description n3-ethf-lf10_Ethernet55/1
   neighbor 10.216.0.227 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.227 remote-as 65109
   neighbor 10.216.0.227 description n3-ethf-lf10_Ethernet56/1
   neighbor 10.216.0.229 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.229 remote-as 65109
   neighbor 10.216.0.229 description n3-ethf-lf10_Ethernet57/1
   neighbor 10.216.0.231 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.231 remote-as 65109
   neighbor 10.216.0.231 description n3-ethf-lf10_Ethernet58/1
   neighbor 10.216.0.249 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.249 remote-as 65111
   neighbor 10.216.0.249 description n3-ethf-lf11_Ethernet55/1
   neighbor 10.216.0.251 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.251 remote-as 65111
   neighbor 10.216.0.251 description n3-ethf-lf11_Ethernet56/1
   neighbor 10.216.0.253 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.253 remote-as 65111
   neighbor 10.216.0.253 description n3-ethf-lf11_Ethernet57/1
   neighbor 10.216.0.255 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.255 remote-as 65111
   neighbor 10.216.0.255 description n3-ethf-lf11_Ethernet58/1
   neighbor 10.216.1.17 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.17 remote-as 65111
   neighbor 10.216.1.17 description n3-ethf-lf12_Ethernet55/1
   neighbor 10.216.1.19 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.19 remote-as 65111
   neighbor 10.216.1.19 description n3-ethf-lf12_Ethernet56/1
   neighbor 10.216.1.21 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.21 remote-as 65111
   neighbor 10.216.1.21 description n3-ethf-lf12_Ethernet57/1
   neighbor 10.216.1.23 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.23 remote-as 65111
   neighbor 10.216.1.23 description n3-ethf-lf12_Ethernet58/1
   neighbor 10.216.1.41 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.41 remote-as 65113
   neighbor 10.216.1.41 description n3-ethf-lf13_Ethernet55/1
   neighbor 10.216.1.43 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.43 remote-as 65113
   neighbor 10.216.1.43 description n3-ethf-lf13_Ethernet56/1
   neighbor 10.216.1.45 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.45 remote-as 65113
   neighbor 10.216.1.45 description n3-ethf-lf13_Ethernet57/1
   neighbor 10.216.1.47 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.47 remote-as 65113
   neighbor 10.216.1.47 description n3-ethf-lf13_Ethernet58/1
   neighbor 10.216.1.65 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.65 remote-as 65113
   neighbor 10.216.1.65 description n3-ethf-lf14_Ethernet55/1
   neighbor 10.216.1.67 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.67 remote-as 65113
   neighbor 10.216.1.67 description n3-ethf-lf14_Ethernet56/1
   neighbor 10.216.1.69 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.69 remote-as 65113
   neighbor 10.216.1.69 description n3-ethf-lf14_Ethernet57/1
   neighbor 10.216.1.71 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.71 remote-as 65113
   neighbor 10.216.1.71 description n3-ethf-lf14_Ethernet58/1
   neighbor 10.216.2.61 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.61 remote-as 65115
   neighbor 10.216.2.61 description n3-ethf-lf16_Ethernet54/1
   neighbor 10.216.2.69 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.69 remote-as 65117
   neighbor 10.216.2.69 description n3-ethf-lf18_Ethernet54/1
   neighbor 10.216.2.77 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.77 remote-as 65119
   neighbor 10.216.2.77 description n3-ethf-lf20_Ethernet54/1
   neighbor 10.216.2.85 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.85 remote-as 65121
   neighbor 10.216.2.85 description n3-ethf-lf22_Ethernet54/1
   neighbor 10.216.2.93 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.93 remote-as 65123
   neighbor 10.216.2.93 description n3-ethf-lf24_Ethernet54/1
   neighbor 10.216.2.101 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.101 remote-as 65125
   neighbor 10.216.2.101 description n3-ethf-lf26_Ethernet54/1
   neighbor 10.216.2.109 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.109 remote-as 65127
   neighbor 10.216.2.109 description n3-ethf-lf28_Ethernet54/1
   neighbor 10.216.2.117 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.117 remote-as 65129
   neighbor 10.216.2.117 description n3-ethf-lf30_Ethernet54/1
   neighbor 10.216.2.125 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.125 remote-as 65131
   neighbor 10.216.2.125 description n3-ethf-lf32_Ethernet54/1
   neighbor 10.216.2.133 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.133 remote-as 65133
   neighbor 10.216.2.133 description n3-ethf-lf34_Ethernet54/1
   neighbor 10.216.2.141 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.141 remote-as 65135
   neighbor 10.216.2.141 description n3-ethf-lf36_Ethernet54/1
   neighbor 10.216.2.149 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.149 remote-as 65137
   neighbor 10.216.2.149 description n3-ethf-lf38_Ethernet54/1
   neighbor 10.216.2.157 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.157 remote-as 65139
   neighbor 10.216.2.157 description n3-ethf-lf40_Ethernet54/1
   neighbor 10.216.2.163 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.163 remote-as 65141
   neighbor 10.216.2.163 description n3-ethf-lf41_Ethernet54/1
   neighbor 10.216.2.167 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.167 remote-as 65141
   neighbor 10.216.2.167 description n3-ethf-lf42_Ethernet54/1
   neighbor 10.216.2.171 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.171 remote-as 65143
   neighbor 10.216.2.171 description n3-ethf-lf43_Ethernet54/1
   neighbor 10.216.2.175 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.175 remote-as 65143
   neighbor 10.216.2.175 description n3-ethf-lf44_Ethernet54/1
   neighbor 10.216.2.181 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.181 remote-as 65151
   neighbor 10.216.2.181 description n3-eths-lf02_Ethernet30/1
   neighbor 10.216.2.187 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.187 remote-as 65161
   neighbor 10.216.2.187 description n3-ethf-br01_Ethernet52/1
   neighbor 10.216.2.191 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.191 remote-as 65161
   neighbor 10.216.2.191 description n3-ethf-br02_Ethernet52/1
   neighbor 10.216.254.4 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.4 remote-as 65101
   neighbor 10.216.254.4 description n3-ethf-lf01_Loopback0
   neighbor 10.216.254.5 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.5 remote-as 65101
   neighbor 10.216.254.5 description n3-ethf-lf02_Loopback0
   neighbor 10.216.254.6 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.6 remote-as 65103
   neighbor 10.216.254.6 description n3-ethf-lf03_Loopback0
   neighbor 10.216.254.7 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.7 remote-as 65103
   neighbor 10.216.254.7 description n3-ethf-lf04_Loopback0
   neighbor 10.216.254.8 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.8 remote-as 65105
   neighbor 10.216.254.8 description n3-ethf-lf05_Loopback0
   neighbor 10.216.254.9 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.9 remote-as 65105
   neighbor 10.216.254.9 description n3-ethf-lf06_Loopback0
   neighbor 10.216.254.10 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.10 remote-as 65107
   neighbor 10.216.254.10 description n3-ethf-lf07_Loopback0
   neighbor 10.216.254.11 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.11 remote-as 65107
   neighbor 10.216.254.11 description n3-ethf-lf08_Loopback0
   neighbor 10.216.254.12 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.12 remote-as 65109
   neighbor 10.216.254.12 description n3-ethf-lf09_Loopback0
   neighbor 10.216.254.13 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.13 remote-as 65109
   neighbor 10.216.254.13 description n3-ethf-lf10_Loopback0
   neighbor 10.216.254.14 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.14 remote-as 65111
   neighbor 10.216.254.14 description n3-ethf-lf11_Loopback0
   neighbor 10.216.254.15 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.15 remote-as 65111
   neighbor 10.216.254.15 description n3-ethf-lf12_Loopback0
   neighbor 10.216.254.16 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.16 remote-as 65113
   neighbor 10.216.254.16 description n3-ethf-lf13_Loopback0
   neighbor 10.216.254.17 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.17 remote-as 65113
   neighbor 10.216.254.17 description n3-ethf-lf14_Loopback0
   neighbor 10.216.254.19 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.19 remote-as 65115
   neighbor 10.216.254.19 description n3-ethf-lf16_Loopback0
   neighbor 10.216.254.21 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.21 remote-as 65117
   neighbor 10.216.254.21 description n3-ethf-lf18_Loopback0
   neighbor 10.216.254.23 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.23 remote-as 65119
   neighbor 10.216.254.23 description n3-ethf-lf20_Loopback0
   neighbor 10.216.254.25 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.25 remote-as 65121
   neighbor 10.216.254.25 description n3-ethf-lf22_Loopback0
   neighbor 10.216.254.27 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.27 remote-as 65123
   neighbor 10.216.254.27 description n3-ethf-lf24_Loopback0
   neighbor 10.216.254.29 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.29 remote-as 65125
   neighbor 10.216.254.29 description n3-ethf-lf26_Loopback0
   neighbor 10.216.254.31 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.31 remote-as 65127
   neighbor 10.216.254.31 description n3-ethf-lf28_Loopback0
   neighbor 10.216.254.33 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.33 remote-as 65129
   neighbor 10.216.254.33 description n3-ethf-lf30_Loopback0
   neighbor 10.216.254.35 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.35 remote-as 65131
   neighbor 10.216.254.35 description n3-ethf-lf32_Loopback0
   neighbor 10.216.254.37 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.37 remote-as 65133
   neighbor 10.216.254.37 description n3-ethf-lf34_Loopback0
   neighbor 10.216.254.39 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.39 remote-as 65135
   neighbor 10.216.254.39 description n3-ethf-lf36_Loopback0
   neighbor 10.216.254.41 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.41 remote-as 65137
   neighbor 10.216.254.41 description n3-ethf-lf38_Loopback0
   neighbor 10.216.254.43 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.43 remote-as 65139
   neighbor 10.216.254.43 description n3-ethf-lf40_Loopback0
   neighbor 10.216.254.44 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.44 remote-as 65141
   neighbor 10.216.254.44 description n3-ethf-lf41_Loopback0
   neighbor 10.216.254.45 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.45 remote-as 65141
   neighbor 10.216.254.45 description n3-ethf-lf42_Loopback0
   neighbor 10.216.254.46 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.46 remote-as 65143
   neighbor 10.216.254.46 description n3-ethf-lf43_Loopback0
   neighbor 10.216.254.47 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.47 remote-as 65143
   neighbor 10.216.254.47 description n3-ethf-lf44_Loopback0
   neighbor 10.216.254.49 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.49 remote-as 65151
   neighbor 10.216.254.49 description n3-eths-lf02_Loopback0
   neighbor 10.216.254.50 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.50 remote-as 65161
   neighbor 10.216.254.50 description n3-ethf-br01_Loopback0
   neighbor 10.216.254.51 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.51 remote-as 65161
   neighbor 10.216.254.51 description n3-ethf-br02_Loopback0
   redistribute connected route-map RM-CONN-2-BGP
   !
   address-family evpn
      neighbor EVPN-OVERLAY-PEERS activate
   !
   address-family ipv4
      no neighbor EVPN-OVERLAY-PEERS activate
      neighbor IPv4-UNDERLAY-PEERS activate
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

## Filters

### Prefix-lists

#### Prefix-lists Summary

##### PL-LOOPBACKS-EVPN-OVERLAY

| Sequence | Action |
| -------- | ------ |
| 10 | permit 10.216.254.0/24 eq 32 |

#### Prefix-lists Device Configuration

```eos
!
ip prefix-list PL-LOOPBACKS-EVPN-OVERLAY
   seq 10 permit 10.216.254.0/24 eq 32
```

### Route-maps

#### Route-maps Summary

##### RM-CONN-2-BGP

| Sequence | Type | Match | Set | Sub-Route-Map | Continue |
| -------- | ---- | ----- | --- | ------------- | -------- |
| 10 | permit | ip address prefix-list PL-LOOPBACKS-EVPN-OVERLAY | - | - | - |

#### Route-maps Device Configuration

```eos
!
route-map RM-CONN-2-BGP permit 10
   match ip address prefix-list PL-LOOPBACKS-EVPN-OVERLAY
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
