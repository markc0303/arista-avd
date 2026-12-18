# n3-ethf-sp01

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
| Management1 | OOB_MANAGEMENT | oob | MGMT | 10.219.32.1/22 | 10.219.35.254 |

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
   ip address 10.219.32.1/22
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
| Ethernet1/1 | P2P_n3-ethf-lf01_Ethernet51/1 | - | 10.216.0.0/31 | default | 9214 | False | - | - |
| Ethernet2/1 | P2P_n3-ethf-lf01_Ethernet52/1 | - | 10.216.0.2/31 | default | 9214 | False | - | - |
| Ethernet3/1 | P2P_n3-ethf-lf01_Ethernet53/1 | - | 10.216.0.4/31 | default | 9214 | False | - | - |
| Ethernet4/1 | P2P_n3-ethf-lf01_Ethernet54/1 | - | 10.216.0.6/31 | default | 9214 | False | - | - |
| Ethernet5/1 | P2P_n3-ethf-lf02_Ethernet51/1 | - | 10.216.0.24/31 | default | 9214 | False | - | - |
| Ethernet6/1 | P2P_n3-ethf-lf02_Ethernet52/1 | - | 10.216.0.26/31 | default | 9214 | False | - | - |
| Ethernet7/1 | P2P_n3-ethf-lf02_Ethernet53/1 | - | 10.216.0.28/31 | default | 9214 | False | - | - |
| Ethernet8/1 | P2P_n3-ethf-lf02_Ethernet54/1 | - | 10.216.0.30/31 | default | 9214 | False | - | - |
| Ethernet9/1 | P2P_n3-ethf-lf03_Ethernet51/1 | - | 10.216.0.48/31 | default | 9214 | False | - | - |
| Ethernet10/1 | P2P_n3-ethf-lf03_Ethernet52/1 | - | 10.216.0.50/31 | default | 9214 | False | - | - |
| Ethernet11/1 | P2P_n3-ethf-lf03_Ethernet53/1 | - | 10.216.0.52/31 | default | 9214 | False | - | - |
| Ethernet12/1 | P2P_n3-ethf-lf03_Ethernet54/1 | - | 10.216.0.54/31 | default | 9214 | False | - | - |
| Ethernet13/1 | P2P_n3-ethf-lf04_Ethernet51/1 | - | 10.216.0.72/31 | default | 9214 | False | - | - |
| Ethernet14/1 | P2P_n3-ethf-lf04_Ethernet52/1 | - | 10.216.0.74/31 | default | 9214 | False | - | - |
| Ethernet15/1 | P2P_n3-ethf-lf04_Ethernet53/1 | - | 10.216.0.76/31 | default | 9214 | False | - | - |
| Ethernet16/1 | P2P_n3-ethf-lf04_Ethernet54/1 | - | 10.216.0.78/31 | default | 9214 | False | - | - |
| Ethernet17/1 | P2P_n3-ethf-lf05_Ethernet51/1 | - | 10.216.0.96/31 | default | 9214 | False | - | - |
| Ethernet18/1 | P2P_n3-ethf-lf05_Ethernet52/1 | - | 10.216.0.98/31 | default | 9214 | False | - | - |
| Ethernet19/1 | P2P_n3-ethf-lf05_Ethernet53/1 | - | 10.216.0.100/31 | default | 9214 | False | - | - |
| Ethernet20/1 | P2P_n3-ethf-lf05_Ethernet54/1 | - | 10.216.0.102/31 | default | 9214 | False | - | - |
| Ethernet21/1 | P2P_n3-ethf-lf06_Ethernet51/1 | - | 10.216.0.120/31 | default | 9214 | False | - | - |
| Ethernet22/1 | P2P_n3-ethf-lf06_Ethernet52/1 | - | 10.216.0.122/31 | default | 9214 | False | - | - |
| Ethernet23/1 | P2P_n3-ethf-lf06_Ethernet53/1 | - | 10.216.0.124/31 | default | 9214 | False | - | - |
| Ethernet24/1 | P2P_n3-ethf-lf06_Ethernet54/1 | - | 10.216.0.126/31 | default | 9214 | False | - | - |
| Ethernet25/1 | P2P_n3-ethf-lf07_Ethernet51/1 | - | 10.216.0.144/31 | default | 9214 | False | - | - |
| Ethernet26/1 | P2P_n3-ethf-lf07_Ethernet52/1 | - | 10.216.0.146/31 | default | 9214 | False | - | - |
| Ethernet27/1 | P2P_n3-ethf-lf07_Ethernet53/1 | - | 10.216.0.148/31 | default | 9214 | False | - | - |
| Ethernet28/1 | P2P_n3-ethf-lf07_Ethernet54/1 | - | 10.216.0.150/31 | default | 9214 | False | - | - |
| Ethernet29/1 | P2P_n3-ethf-lf08_Ethernet51/1 | - | 10.216.0.168/31 | default | 9214 | False | - | - |
| Ethernet30/1 | P2P_n3-ethf-lf08_Ethernet52/1 | - | 10.216.0.170/31 | default | 9214 | False | - | - |
| Ethernet31/1 | P2P_n3-ethf-lf08_Ethernet53/1 | - | 10.216.0.172/31 | default | 9214 | False | - | - |
| Ethernet32/1 | P2P_n3-ethf-lf08_Ethernet54/1 | - | 10.216.0.174/31 | default | 9214 | False | - | - |
| Ethernet33/1 | P2P_n3-ethf-lf09_Ethernet51/1 | - | 10.216.0.192/31 | default | 9214 | False | - | - |
| Ethernet34/1 | P2P_n3-ethf-lf09_Ethernet52/1 | - | 10.216.0.194/31 | default | 9214 | False | - | - |
| Ethernet35/1 | P2P_n3-ethf-lf09_Ethernet53/1 | - | 10.216.0.196/31 | default | 9214 | False | - | - |
| Ethernet36/1 | P2P_n3-ethf-lf09_Ethernet54/1 | - | 10.216.0.198/31 | default | 9214 | False | - | - |
| Ethernet37/1 | P2P_n3-ethf-lf10_Ethernet51/1 | - | 10.216.0.216/31 | default | 9214 | False | - | - |
| Ethernet38/1 | P2P_n3-ethf-lf10_Ethernet52/1 | - | 10.216.0.218/31 | default | 9214 | False | - | - |
| Ethernet39/1 | P2P_n3-ethf-lf10_Ethernet53/1 | - | 10.216.0.220/31 | default | 9214 | False | - | - |
| Ethernet40/1 | P2P_n3-ethf-lf10_Ethernet54/1 | - | 10.216.0.222/31 | default | 9214 | False | - | - |
| Ethernet41/1 | P2P_n3-ethf-lf11_Ethernet51/1 | - | 10.216.0.240/31 | default | 9214 | False | - | - |
| Ethernet42/1 | P2P_n3-ethf-lf11_Ethernet52/1 | - | 10.216.0.242/31 | default | 9214 | False | - | - |
| Ethernet43/1 | P2P_n3-ethf-lf11_Ethernet53/1 | - | 10.216.0.244/31 | default | 9214 | False | - | - |
| Ethernet44/1 | P2P_n3-ethf-lf11_Ethernet54/1 | - | 10.216.0.246/31 | default | 9214 | False | - | - |
| Ethernet45/1 | P2P_n3-ethf-lf12_Ethernet51/1 | - | 10.216.1.8/31 | default | 9214 | False | - | - |
| Ethernet46/1 | P2P_n3-ethf-lf12_Ethernet52/1 | - | 10.216.1.10/31 | default | 9214 | False | - | - |
| Ethernet47/1 | P2P_n3-ethf-lf12_Ethernet53/1 | - | 10.216.1.12/31 | default | 9214 | False | - | - |
| Ethernet48/1 | P2P_n3-ethf-lf12_Ethernet54/1 | - | 10.216.1.14/31 | default | 9214 | False | - | - |
| Ethernet49/1 | P2P_n3-ethf-lf13_Ethernet51/1 | - | 10.216.1.32/31 | default | 9214 | False | - | - |
| Ethernet50/1 | P2P_n3-ethf-lf13_Ethernet52/1 | - | 10.216.1.34/31 | default | 9214 | False | - | - |
| Ethernet51/1 | P2P_n3-ethf-lf13_Ethernet53/1 | - | 10.216.1.36/31 | default | 9214 | False | - | - |
| Ethernet52/1 | P2P_n3-ethf-lf13_Ethernet54/1 | - | 10.216.1.38/31 | default | 9214 | False | - | - |
| Ethernet53/1 | P2P_n3-ethf-lf14_Ethernet51/1 | - | 10.216.1.56/31 | default | 9214 | False | - | - |
| Ethernet54/1 | P2P_n3-ethf-lf14_Ethernet52/1 | - | 10.216.1.58/31 | default | 9214 | False | - | - |
| Ethernet55/1 | P2P_n3-ethf-lf14_Ethernet53/1 | - | 10.216.1.60/31 | default | 9214 | False | - | - |
| Ethernet56/1 | P2P_n3-ethf-lf14_Ethernet54/1 | - | 10.216.1.62/31 | default | 9214 | False | - | - |
| Ethernet57/1 | P2P_n3-ethf-lf15_Ethernet54/1 | - | 10.216.2.56/31 | default | 9214 | False | - | - |
| Ethernet57/3 | P2P_n3-ethf-lf17_Ethernet54/1 | - | 10.216.2.64/31 | default | 9214 | False | - | - |
| Ethernet57/5 | P2P_n3-ethf-lf19_Ethernet54/1 | - | 10.216.2.72/31 | default | 9214 | False | - | - |
| Ethernet57/7 | P2P_n3-ethf-lf21_Ethernet54/1 | - | 10.216.2.80/31 | default | 9214 | False | - | - |
| Ethernet58/1 | P2P_n3-ethf-lf23_Ethernet54/1 | - | 10.216.2.88/31 | default | 9214 | False | - | - |
| Ethernet58/3 | P2P_n3-ethf-lf25_Ethernet54/1 | - | 10.216.2.96/31 | default | 9214 | False | - | - |
| Ethernet58/5 | P2P_n3-ethf-br01_Ethernet51/1 | - | 10.216.2.184/31 | default | 9214 | False | - | - |
| Ethernet59/1 | P2P_n3-ethf-lf27_Ethernet54/1 | - | 10.216.2.104/31 | default | 9214 | False | - | - |
| Ethernet59/3 | P2P_n3-ethf-lf29_Ethernet54/1 | - | 10.216.2.112/31 | default | 9214 | False | - | - |
| Ethernet59/5 | P2P_n3-ethf-lf31_Ethernet54/1 | - | 10.216.2.120/31 | default | 9214 | False | - | - |
| Ethernet59/7 | P2P_n3-ethf-lf33_Ethernet54/1 | - | 10.216.2.128/31 | default | 9214 | False | - | - |
| Ethernet60/1 | P2P_n3-ethf-lf35_Ethernet54/1 | - | 10.216.2.136/31 | default | 9214 | False | - | - |
| Ethernet60/3 | P2P_n3-ethf-br02_Ethernet51/1 | - | 10.216.2.188/31 | default | 9214 | False | - | - |
| Ethernet61/1 | P2P_n3-ethf-lf39_Ethernet54/1 | - | 10.216.2.152/31 | default | 9214 | False | - | - |
| Ethernet61/3 | P2P_n3-ethf-lf41_Ethernet53/1 | - | 10.216.2.160/31 | default | 9214 | False | - | - |
| Ethernet61/5 | P2P_n3-ethf-lf42_Ethernet53/1 | - | 10.216.2.164/31 | default | 9214 | False | - | - |
| Ethernet61/7 | P2P_n3-ethf-lf43_Ethernet53/1 | - | 10.216.2.168/31 | default | 9214 | False | - | - |
| Ethernet62/1 | P2P_n3-ethf-lf44_Ethernet53/1 | - | 10.216.2.172/31 | default | 9214 | False | - | - |
| Ethernet63/1 | P2P_n3-ethf-lf37_Ethernet54/1 | - | 10.216.2.144/31 | default | 9214 | False | - | - |
| Ethernet64/1 | P2P_n3-eths-lf01_Ethernet30/1 | - | 10.216.2.176/31 | default | 9214 | False | - | - |

#### Ethernet Interfaces Device Configuration

```eos
!
interface Ethernet1/1
   description P2P_n3-ethf-lf01_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.0/31
!
interface Ethernet2/1
   description P2P_n3-ethf-lf01_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.2/31
!
interface Ethernet3/1
   description P2P_n3-ethf-lf01_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.4/31
!
interface Ethernet4/1
   description P2P_n3-ethf-lf01_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.6/31
!
interface Ethernet5/1
   description P2P_n3-ethf-lf02_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.24/31
!
interface Ethernet6/1
   description P2P_n3-ethf-lf02_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.26/31
!
interface Ethernet7/1
   description P2P_n3-ethf-lf02_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.28/31
!
interface Ethernet8/1
   description P2P_n3-ethf-lf02_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.30/31
!
interface Ethernet9/1
   description P2P_n3-ethf-lf03_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.48/31
!
interface Ethernet10/1
   description P2P_n3-ethf-lf03_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.50/31
!
interface Ethernet11/1
   description P2P_n3-ethf-lf03_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.52/31
!
interface Ethernet12/1
   description P2P_n3-ethf-lf03_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.54/31
!
interface Ethernet13/1
   description P2P_n3-ethf-lf04_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.72/31
!
interface Ethernet14/1
   description P2P_n3-ethf-lf04_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.74/31
!
interface Ethernet15/1
   description P2P_n3-ethf-lf04_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.76/31
!
interface Ethernet16/1
   description P2P_n3-ethf-lf04_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.78/31
!
interface Ethernet17/1
   description P2P_n3-ethf-lf05_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.96/31
!
interface Ethernet18/1
   description P2P_n3-ethf-lf05_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.98/31
!
interface Ethernet19/1
   description P2P_n3-ethf-lf05_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.100/31
!
interface Ethernet20/1
   description P2P_n3-ethf-lf05_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.102/31
!
interface Ethernet21/1
   description P2P_n3-ethf-lf06_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.120/31
!
interface Ethernet22/1
   description P2P_n3-ethf-lf06_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.122/31
!
interface Ethernet23/1
   description P2P_n3-ethf-lf06_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.124/31
!
interface Ethernet24/1
   description P2P_n3-ethf-lf06_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.126/31
!
interface Ethernet25/1
   description P2P_n3-ethf-lf07_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.144/31
!
interface Ethernet26/1
   description P2P_n3-ethf-lf07_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.146/31
!
interface Ethernet27/1
   description P2P_n3-ethf-lf07_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.148/31
!
interface Ethernet28/1
   description P2P_n3-ethf-lf07_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.150/31
!
interface Ethernet29/1
   description P2P_n3-ethf-lf08_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.168/31
!
interface Ethernet30/1
   description P2P_n3-ethf-lf08_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.170/31
!
interface Ethernet31/1
   description P2P_n3-ethf-lf08_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.172/31
!
interface Ethernet32/1
   description P2P_n3-ethf-lf08_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.174/31
!
interface Ethernet33/1
   description P2P_n3-ethf-lf09_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.192/31
!
interface Ethernet34/1
   description P2P_n3-ethf-lf09_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.194/31
!
interface Ethernet35/1
   description P2P_n3-ethf-lf09_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.196/31
!
interface Ethernet36/1
   description P2P_n3-ethf-lf09_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.198/31
!
interface Ethernet37/1
   description P2P_n3-ethf-lf10_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.216/31
!
interface Ethernet38/1
   description P2P_n3-ethf-lf10_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.218/31
!
interface Ethernet39/1
   description P2P_n3-ethf-lf10_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.220/31
!
interface Ethernet40/1
   description P2P_n3-ethf-lf10_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.222/31
!
interface Ethernet41/1
   description P2P_n3-ethf-lf11_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.240/31
!
interface Ethernet42/1
   description P2P_n3-ethf-lf11_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.242/31
!
interface Ethernet43/1
   description P2P_n3-ethf-lf11_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.244/31
!
interface Ethernet44/1
   description P2P_n3-ethf-lf11_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.246/31
!
interface Ethernet45/1
   description P2P_n3-ethf-lf12_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.8/31
!
interface Ethernet46/1
   description P2P_n3-ethf-lf12_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.10/31
!
interface Ethernet47/1
   description P2P_n3-ethf-lf12_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.12/31
!
interface Ethernet48/1
   description P2P_n3-ethf-lf12_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.14/31
!
interface Ethernet49/1
   description P2P_n3-ethf-lf13_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.32/31
!
interface Ethernet50/1
   description P2P_n3-ethf-lf13_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.34/31
!
interface Ethernet51/1
   description P2P_n3-ethf-lf13_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.36/31
!
interface Ethernet52/1
   description P2P_n3-ethf-lf13_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.38/31
!
interface Ethernet53/1
   description P2P_n3-ethf-lf14_Ethernet51/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.56/31
!
interface Ethernet54/1
   description P2P_n3-ethf-lf14_Ethernet52/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.58/31
!
interface Ethernet55/1
   description P2P_n3-ethf-lf14_Ethernet53/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.60/31
!
interface Ethernet56/1
   description P2P_n3-ethf-lf14_Ethernet54/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.62/31
!
interface Ethernet57/1
   description P2P_n3-ethf-lf15_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.56/31
!
interface Ethernet57/3
   description P2P_n3-ethf-lf17_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.64/31
!
interface Ethernet57/5
   description P2P_n3-ethf-lf19_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.72/31
!
interface Ethernet57/7
   description P2P_n3-ethf-lf21_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.80/31
!
interface Ethernet58/1
   description P2P_n3-ethf-lf23_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.88/31
!
interface Ethernet58/3
   description P2P_n3-ethf-lf25_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.96/31
!
interface Ethernet58/5
   description P2P_n3-ethf-br01_Ethernet51/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.184/31
!
interface Ethernet59/1
   description P2P_n3-ethf-lf27_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.104/31
!
interface Ethernet59/3
   description P2P_n3-ethf-lf29_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.112/31
!
interface Ethernet59/5
   description P2P_n3-ethf-lf31_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.120/31
!
interface Ethernet59/7
   description P2P_n3-ethf-lf33_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.128/31
!
interface Ethernet60/1
   description P2P_n3-ethf-lf35_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.136/31
!
interface Ethernet60/3
   description P2P_n3-ethf-br02_Ethernet51/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.188/31
!
interface Ethernet61/1
   description P2P_n3-ethf-lf39_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.152/31
!
interface Ethernet61/3
   description P2P_n3-ethf-lf41_Ethernet53/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.160/31
!
interface Ethernet61/5
   description P2P_n3-ethf-lf42_Ethernet53/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.164/31
!
interface Ethernet61/7
   description P2P_n3-ethf-lf43_Ethernet53/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.168/31
!
interface Ethernet62/1
   description P2P_n3-ethf-lf44_Ethernet53/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.172/31
!
interface Ethernet63/1
   description P2P_n3-ethf-lf37_Ethernet54/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.144/31
!
interface Ethernet64/1
   description P2P_n3-eths-lf01_Ethernet30/1
   no shutdown
   mtu 9214
   speed 100g-2
   no switchport
   ip address 10.216.2.176/31
```

### Loopback Interfaces

#### Loopback Interfaces Summary

##### IPv4

| Interface | Description | VRF | IP Address |
| --------- | ----------- | --- | ---------- |
| Loopback0 | ROUTER_ID | default | 10.216.254.1/32 |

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
   ip address 10.216.254.1/32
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
| 65000 | 10.216.254.1 |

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
| 10.216.0.1 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.3 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.5 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.7 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.25 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.27 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.29 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.31 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.49 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.51 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.53 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.55 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.73 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.75 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.77 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.79 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.97 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.99 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.101 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.103 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.121 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.123 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.125 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.127 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.145 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.147 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.149 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.151 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.169 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.171 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.173 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.175 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.193 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.195 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.197 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.199 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.217 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.219 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.221 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.223 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.241 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.243 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.245 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.247 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.9 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.11 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.13 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.15 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.33 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.35 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.37 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.39 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.57 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.59 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.61 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.63 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.57 | 65115 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.65 | 65117 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.73 | 65119 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.81 | 65121 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.89 | 65123 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.97 | 65125 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.105 | 65127 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.113 | 65129 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.121 | 65131 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.129 | 65133 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.137 | 65135 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.145 | 65137 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.153 | 65139 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.161 | 65141 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.165 | 65141 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.169 | 65143 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.173 | 65143 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.177 | 65151 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.185 | 65161 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.2.189 | 65161 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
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
| 10.216.254.18 | 65115 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.20 | 65117 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.22 | 65119 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.24 | 65121 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.26 | 65123 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.28 | 65125 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.30 | 65127 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.32 | 65129 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.34 | 65131 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.36 | 65133 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.38 | 65135 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.40 | 65137 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.42 | 65139 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.44 | 65141 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.45 | 65141 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.46 | 65143 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.47 | 65143 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
| 10.216.254.48 | 65151 | default | - | Inherited from peer group EVPN-OVERLAY-PEERS | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | Inherited from peer group EVPN-OVERLAY-PEERS | - | - | - | - |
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
   router-id 10.216.254.1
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
   neighbor 10.216.0.1 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.1 remote-as 65101
   neighbor 10.216.0.1 description n3-ethf-lf01_Ethernet51/1
   neighbor 10.216.0.3 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.3 remote-as 65101
   neighbor 10.216.0.3 description n3-ethf-lf01_Ethernet52/1
   neighbor 10.216.0.5 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.5 remote-as 65101
   neighbor 10.216.0.5 description n3-ethf-lf01_Ethernet53/1
   neighbor 10.216.0.7 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.7 remote-as 65101
   neighbor 10.216.0.7 description n3-ethf-lf01_Ethernet54/1
   neighbor 10.216.0.25 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.25 remote-as 65101
   neighbor 10.216.0.25 description n3-ethf-lf02_Ethernet51/1
   neighbor 10.216.0.27 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.27 remote-as 65101
   neighbor 10.216.0.27 description n3-ethf-lf02_Ethernet52/1
   neighbor 10.216.0.29 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.29 remote-as 65101
   neighbor 10.216.0.29 description n3-ethf-lf02_Ethernet53/1
   neighbor 10.216.0.31 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.31 remote-as 65101
   neighbor 10.216.0.31 description n3-ethf-lf02_Ethernet54/1
   neighbor 10.216.0.49 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.49 remote-as 65103
   neighbor 10.216.0.49 description n3-ethf-lf03_Ethernet51/1
   neighbor 10.216.0.51 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.51 remote-as 65103
   neighbor 10.216.0.51 description n3-ethf-lf03_Ethernet52/1
   neighbor 10.216.0.53 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.53 remote-as 65103
   neighbor 10.216.0.53 description n3-ethf-lf03_Ethernet53/1
   neighbor 10.216.0.55 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.55 remote-as 65103
   neighbor 10.216.0.55 description n3-ethf-lf03_Ethernet54/1
   neighbor 10.216.0.73 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.73 remote-as 65103
   neighbor 10.216.0.73 description n3-ethf-lf04_Ethernet51/1
   neighbor 10.216.0.75 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.75 remote-as 65103
   neighbor 10.216.0.75 description n3-ethf-lf04_Ethernet52/1
   neighbor 10.216.0.77 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.77 remote-as 65103
   neighbor 10.216.0.77 description n3-ethf-lf04_Ethernet53/1
   neighbor 10.216.0.79 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.79 remote-as 65103
   neighbor 10.216.0.79 description n3-ethf-lf04_Ethernet54/1
   neighbor 10.216.0.97 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.97 remote-as 65105
   neighbor 10.216.0.97 description n3-ethf-lf05_Ethernet51/1
   neighbor 10.216.0.99 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.99 remote-as 65105
   neighbor 10.216.0.99 description n3-ethf-lf05_Ethernet52/1
   neighbor 10.216.0.101 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.101 remote-as 65105
   neighbor 10.216.0.101 description n3-ethf-lf05_Ethernet53/1
   neighbor 10.216.0.103 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.103 remote-as 65105
   neighbor 10.216.0.103 description n3-ethf-lf05_Ethernet54/1
   neighbor 10.216.0.121 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.121 remote-as 65105
   neighbor 10.216.0.121 description n3-ethf-lf06_Ethernet51/1
   neighbor 10.216.0.123 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.123 remote-as 65105
   neighbor 10.216.0.123 description n3-ethf-lf06_Ethernet52/1
   neighbor 10.216.0.125 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.125 remote-as 65105
   neighbor 10.216.0.125 description n3-ethf-lf06_Ethernet53/1
   neighbor 10.216.0.127 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.127 remote-as 65105
   neighbor 10.216.0.127 description n3-ethf-lf06_Ethernet54/1
   neighbor 10.216.0.145 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.145 remote-as 65107
   neighbor 10.216.0.145 description n3-ethf-lf07_Ethernet51/1
   neighbor 10.216.0.147 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.147 remote-as 65107
   neighbor 10.216.0.147 description n3-ethf-lf07_Ethernet52/1
   neighbor 10.216.0.149 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.149 remote-as 65107
   neighbor 10.216.0.149 description n3-ethf-lf07_Ethernet53/1
   neighbor 10.216.0.151 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.151 remote-as 65107
   neighbor 10.216.0.151 description n3-ethf-lf07_Ethernet54/1
   neighbor 10.216.0.169 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.169 remote-as 65107
   neighbor 10.216.0.169 description n3-ethf-lf08_Ethernet51/1
   neighbor 10.216.0.171 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.171 remote-as 65107
   neighbor 10.216.0.171 description n3-ethf-lf08_Ethernet52/1
   neighbor 10.216.0.173 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.173 remote-as 65107
   neighbor 10.216.0.173 description n3-ethf-lf08_Ethernet53/1
   neighbor 10.216.0.175 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.175 remote-as 65107
   neighbor 10.216.0.175 description n3-ethf-lf08_Ethernet54/1
   neighbor 10.216.0.193 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.193 remote-as 65109
   neighbor 10.216.0.193 description n3-ethf-lf09_Ethernet51/1
   neighbor 10.216.0.195 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.195 remote-as 65109
   neighbor 10.216.0.195 description n3-ethf-lf09_Ethernet52/1
   neighbor 10.216.0.197 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.197 remote-as 65109
   neighbor 10.216.0.197 description n3-ethf-lf09_Ethernet53/1
   neighbor 10.216.0.199 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.199 remote-as 65109
   neighbor 10.216.0.199 description n3-ethf-lf09_Ethernet54/1
   neighbor 10.216.0.217 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.217 remote-as 65109
   neighbor 10.216.0.217 description n3-ethf-lf10_Ethernet51/1
   neighbor 10.216.0.219 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.219 remote-as 65109
   neighbor 10.216.0.219 description n3-ethf-lf10_Ethernet52/1
   neighbor 10.216.0.221 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.221 remote-as 65109
   neighbor 10.216.0.221 description n3-ethf-lf10_Ethernet53/1
   neighbor 10.216.0.223 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.223 remote-as 65109
   neighbor 10.216.0.223 description n3-ethf-lf10_Ethernet54/1
   neighbor 10.216.0.241 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.241 remote-as 65111
   neighbor 10.216.0.241 description n3-ethf-lf11_Ethernet51/1
   neighbor 10.216.0.243 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.243 remote-as 65111
   neighbor 10.216.0.243 description n3-ethf-lf11_Ethernet52/1
   neighbor 10.216.0.245 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.245 remote-as 65111
   neighbor 10.216.0.245 description n3-ethf-lf11_Ethernet53/1
   neighbor 10.216.0.247 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.247 remote-as 65111
   neighbor 10.216.0.247 description n3-ethf-lf11_Ethernet54/1
   neighbor 10.216.1.9 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.9 remote-as 65111
   neighbor 10.216.1.9 description n3-ethf-lf12_Ethernet51/1
   neighbor 10.216.1.11 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.11 remote-as 65111
   neighbor 10.216.1.11 description n3-ethf-lf12_Ethernet52/1
   neighbor 10.216.1.13 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.13 remote-as 65111
   neighbor 10.216.1.13 description n3-ethf-lf12_Ethernet53/1
   neighbor 10.216.1.15 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.15 remote-as 65111
   neighbor 10.216.1.15 description n3-ethf-lf12_Ethernet54/1
   neighbor 10.216.1.33 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.33 remote-as 65113
   neighbor 10.216.1.33 description n3-ethf-lf13_Ethernet51/1
   neighbor 10.216.1.35 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.35 remote-as 65113
   neighbor 10.216.1.35 description n3-ethf-lf13_Ethernet52/1
   neighbor 10.216.1.37 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.37 remote-as 65113
   neighbor 10.216.1.37 description n3-ethf-lf13_Ethernet53/1
   neighbor 10.216.1.39 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.39 remote-as 65113
   neighbor 10.216.1.39 description n3-ethf-lf13_Ethernet54/1
   neighbor 10.216.1.57 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.57 remote-as 65113
   neighbor 10.216.1.57 description n3-ethf-lf14_Ethernet51/1
   neighbor 10.216.1.59 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.59 remote-as 65113
   neighbor 10.216.1.59 description n3-ethf-lf14_Ethernet52/1
   neighbor 10.216.1.61 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.61 remote-as 65113
   neighbor 10.216.1.61 description n3-ethf-lf14_Ethernet53/1
   neighbor 10.216.1.63 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.63 remote-as 65113
   neighbor 10.216.1.63 description n3-ethf-lf14_Ethernet54/1
   neighbor 10.216.2.57 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.57 remote-as 65115
   neighbor 10.216.2.57 description n3-ethf-lf15_Ethernet54/1
   neighbor 10.216.2.65 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.65 remote-as 65117
   neighbor 10.216.2.65 description n3-ethf-lf17_Ethernet54/1
   neighbor 10.216.2.73 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.73 remote-as 65119
   neighbor 10.216.2.73 description n3-ethf-lf19_Ethernet54/1
   neighbor 10.216.2.81 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.81 remote-as 65121
   neighbor 10.216.2.81 description n3-ethf-lf21_Ethernet54/1
   neighbor 10.216.2.89 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.89 remote-as 65123
   neighbor 10.216.2.89 description n3-ethf-lf23_Ethernet54/1
   neighbor 10.216.2.97 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.97 remote-as 65125
   neighbor 10.216.2.97 description n3-ethf-lf25_Ethernet54/1
   neighbor 10.216.2.105 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.105 remote-as 65127
   neighbor 10.216.2.105 description n3-ethf-lf27_Ethernet54/1
   neighbor 10.216.2.113 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.113 remote-as 65129
   neighbor 10.216.2.113 description n3-ethf-lf29_Ethernet54/1
   neighbor 10.216.2.121 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.121 remote-as 65131
   neighbor 10.216.2.121 description n3-ethf-lf31_Ethernet54/1
   neighbor 10.216.2.129 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.129 remote-as 65133
   neighbor 10.216.2.129 description n3-ethf-lf33_Ethernet54/1
   neighbor 10.216.2.137 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.137 remote-as 65135
   neighbor 10.216.2.137 description n3-ethf-lf35_Ethernet54/1
   neighbor 10.216.2.145 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.145 remote-as 65137
   neighbor 10.216.2.145 description n3-ethf-lf37_Ethernet54/1
   neighbor 10.216.2.153 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.153 remote-as 65139
   neighbor 10.216.2.153 description n3-ethf-lf39_Ethernet54/1
   neighbor 10.216.2.161 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.161 remote-as 65141
   neighbor 10.216.2.161 description n3-ethf-lf41_Ethernet53/1
   neighbor 10.216.2.165 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.165 remote-as 65141
   neighbor 10.216.2.165 description n3-ethf-lf42_Ethernet53/1
   neighbor 10.216.2.169 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.169 remote-as 65143
   neighbor 10.216.2.169 description n3-ethf-lf43_Ethernet53/1
   neighbor 10.216.2.173 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.173 remote-as 65143
   neighbor 10.216.2.173 description n3-ethf-lf44_Ethernet53/1
   neighbor 10.216.2.177 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.177 remote-as 65151
   neighbor 10.216.2.177 description n3-eths-lf01_Ethernet30/1
   neighbor 10.216.2.185 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.185 remote-as 65161
   neighbor 10.216.2.185 description n3-ethf-br01_Ethernet51/1
   neighbor 10.216.2.189 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.2.189 remote-as 65161
   neighbor 10.216.2.189 description n3-ethf-br02_Ethernet51/1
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
   neighbor 10.216.254.18 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.18 remote-as 65115
   neighbor 10.216.254.18 description n3-ethf-lf15_Loopback0
   neighbor 10.216.254.20 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.20 remote-as 65117
   neighbor 10.216.254.20 description n3-ethf-lf17_Loopback0
   neighbor 10.216.254.22 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.22 remote-as 65119
   neighbor 10.216.254.22 description n3-ethf-lf19_Loopback0
   neighbor 10.216.254.24 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.24 remote-as 65121
   neighbor 10.216.254.24 description n3-ethf-lf21_Loopback0
   neighbor 10.216.254.26 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.26 remote-as 65123
   neighbor 10.216.254.26 description n3-ethf-lf23_Loopback0
   neighbor 10.216.254.28 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.28 remote-as 65125
   neighbor 10.216.254.28 description n3-ethf-lf25_Loopback0
   neighbor 10.216.254.30 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.30 remote-as 65127
   neighbor 10.216.254.30 description n3-ethf-lf27_Loopback0
   neighbor 10.216.254.32 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.32 remote-as 65129
   neighbor 10.216.254.32 description n3-ethf-lf29_Loopback0
   neighbor 10.216.254.34 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.34 remote-as 65131
   neighbor 10.216.254.34 description n3-ethf-lf31_Loopback0
   neighbor 10.216.254.36 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.36 remote-as 65133
   neighbor 10.216.254.36 description n3-ethf-lf33_Loopback0
   neighbor 10.216.254.38 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.38 remote-as 65135
   neighbor 10.216.254.38 description n3-ethf-lf35_Loopback0
   neighbor 10.216.254.40 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.40 remote-as 65137
   neighbor 10.216.254.40 description n3-ethf-lf37_Loopback0
   neighbor 10.216.254.42 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.42 remote-as 65139
   neighbor 10.216.254.42 description n3-ethf-lf39_Loopback0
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
   neighbor 10.216.254.48 peer group EVPN-OVERLAY-PEERS
   neighbor 10.216.254.48 remote-as 65151
   neighbor 10.216.254.48 description n3-eths-lf01_Loopback0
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
