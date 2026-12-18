# n3-ethf-sp03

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
| Management1 | OOB_MANAGEMENT | oob | MGMT | 10.219.32.3/22 | 10.219.35.254 |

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
   ip address 10.219.32.3/22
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
| Ethernet1/1 | P2P_n3-ethf-lf01_Ethernet59/1 | - | 10.216.0.16/31 | default | 9214 | False | - | - |
| Ethernet2/1 | P2P_n3-ethf-lf01_Ethernet60/1 | - | 10.216.0.18/31 | default | 9214 | False | - | - |
| Ethernet3/1 | P2P_n3-ethf-lf01_Ethernet61/1 | - | 10.216.0.20/31 | default | 9214 | False | - | - |
| Ethernet4/1 | P2P_n3-ethf-lf01_Ethernet62/1 | - | 10.216.0.22/31 | default | 9214 | False | - | - |
| Ethernet5/1 | P2P_n3-ethf-lf02_Ethernet59/1 | - | 10.216.0.40/31 | default | 9214 | False | - | - |
| Ethernet6/1 | P2P_n3-ethf-lf02_Ethernet60/1 | - | 10.216.0.42/31 | default | 9214 | False | - | - |
| Ethernet7/1 | P2P_n3-ethf-lf02_Ethernet61/1 | - | 10.216.0.44/31 | default | 9214 | False | - | - |
| Ethernet8/1 | P2P_n3-ethf-lf02_Ethernet62/1 | - | 10.216.0.46/31 | default | 9214 | False | - | - |
| Ethernet9/1 | P2P_n3-ethf-lf03_Ethernet59/1 | - | 10.216.0.64/31 | default | 9214 | False | - | - |
| Ethernet10/1 | P2P_n3-ethf-lf03_Ethernet60/1 | - | 10.216.0.66/31 | default | 9214 | False | - | - |
| Ethernet11/1 | P2P_n3-ethf-lf03_Ethernet61/1 | - | 10.216.0.68/31 | default | 9214 | False | - | - |
| Ethernet12/1 | P2P_n3-ethf-lf03_Ethernet62/1 | - | 10.216.0.70/31 | default | 9214 | False | - | - |
| Ethernet13/1 | P2P_n3-ethf-lf04_Ethernet59/1 | - | 10.216.0.88/31 | default | 9214 | False | - | - |
| Ethernet14/1 | P2P_n3-ethf-lf04_Ethernet60/1 | - | 10.216.0.90/31 | default | 9214 | False | - | - |
| Ethernet15/1 | P2P_n3-ethf-lf04_Ethernet61/1 | - | 10.216.0.92/31 | default | 9214 | False | - | - |
| Ethernet16/1 | P2P_n3-ethf-lf04_Ethernet62/1 | - | 10.216.0.94/31 | default | 9214 | False | - | - |
| Ethernet17/1 | P2P_n3-ethf-lf05_Ethernet59/1 | - | 10.216.0.112/31 | default | 9214 | False | - | - |
| Ethernet18/1 | P2P_n3-ethf-lf05_Ethernet60/1 | - | 10.216.0.114/31 | default | 9214 | False | - | - |
| Ethernet19/1 | P2P_n3-ethf-lf05_Ethernet61/1 | - | 10.216.0.116/31 | default | 9214 | False | - | - |
| Ethernet20/1 | P2P_n3-ethf-lf05_Ethernet62/1 | - | 10.216.0.118/31 | default | 9214 | False | - | - |
| Ethernet21/1 | P2P_n3-ethf-lf06_Ethernet59/1 | - | 10.216.0.136/31 | default | 9214 | False | - | - |
| Ethernet22/1 | P2P_n3-ethf-lf06_Ethernet60/1 | - | 10.216.0.138/31 | default | 9214 | False | - | - |
| Ethernet23/1 | P2P_n3-ethf-lf06_Ethernet61/1 | - | 10.216.0.140/31 | default | 9214 | False | - | - |
| Ethernet24/1 | P2P_n3-ethf-lf06_Ethernet62/1 | - | 10.216.0.142/31 | default | 9214 | False | - | - |
| Ethernet25/1 | P2P_n3-ethf-lf07_Ethernet59/1 | - | 10.216.0.160/31 | default | 9214 | False | - | - |
| Ethernet26/1 | P2P_n3-ethf-lf07_Ethernet60/1 | - | 10.216.0.162/31 | default | 9214 | False | - | - |
| Ethernet27/1 | P2P_n3-ethf-lf07_Ethernet61/1 | - | 10.216.0.164/31 | default | 9214 | False | - | - |
| Ethernet28/1 | P2P_n3-ethf-lf07_Ethernet62/1 | - | 10.216.0.166/31 | default | 9214 | False | - | - |
| Ethernet29/1 | P2P_n3-ethf-lf08_Ethernet59/1 | - | 10.216.0.184/31 | default | 9214 | False | - | - |
| Ethernet30/1 | P2P_n3-ethf-lf08_Ethernet60/1 | - | 10.216.0.186/31 | default | 9214 | False | - | - |
| Ethernet31/1 | P2P_n3-ethf-lf08_Ethernet61/1 | - | 10.216.0.188/31 | default | 9214 | False | - | - |
| Ethernet32/1 | P2P_n3-ethf-lf08_Ethernet62/1 | - | 10.216.0.190/31 | default | 9214 | False | - | - |
| Ethernet33/1 | P2P_n3-ethf-lf09_Ethernet59/1 | - | 10.216.0.208/31 | default | 9214 | False | - | - |
| Ethernet34/1 | P2P_n3-ethf-lf09_Ethernet60/1 | - | 10.216.0.210/31 | default | 9214 | False | - | - |
| Ethernet35/1 | P2P_n3-ethf-lf09_Ethernet61/1 | - | 10.216.0.212/31 | default | 9214 | False | - | - |
| Ethernet36/1 | P2P_n3-ethf-lf09_Ethernet62/1 | - | 10.216.0.214/31 | default | 9214 | False | - | - |
| Ethernet37/1 | P2P_n3-ethf-lf10_Ethernet59/1 | - | 10.216.0.232/31 | default | 9214 | False | - | - |
| Ethernet38/1 | P2P_n3-ethf-lf10_Ethernet60/1 | - | 10.216.0.234/31 | default | 9214 | False | - | - |
| Ethernet39/1 | P2P_n3-ethf-lf10_Ethernet61/1 | - | 10.216.0.236/31 | default | 9214 | False | - | - |
| Ethernet40/1 | P2P_n3-ethf-lf10_Ethernet62/1 | - | 10.216.0.238/31 | default | 9214 | False | - | - |
| Ethernet41/1 | P2P_n3-ethf-lf11_Ethernet59/1 | - | 10.216.1.0/31 | default | 9214 | False | - | - |
| Ethernet42/1 | P2P_n3-ethf-lf11_Ethernet60/1 | - | 10.216.1.2/31 | default | 9214 | False | - | - |
| Ethernet43/1 | P2P_n3-ethf-lf11_Ethernet61/1 | - | 10.216.1.4/31 | default | 9214 | False | - | - |
| Ethernet44/1 | P2P_n3-ethf-lf11_Ethernet62/1 | - | 10.216.1.6/31 | default | 9214 | False | - | - |
| Ethernet45/1 | P2P_n3-ethf-lf12_Ethernet59/1 | - | 10.216.1.24/31 | default | 9214 | False | - | - |
| Ethernet46/1 | P2P_n3-ethf-lf12_Ethernet60/1 | - | 10.216.1.26/31 | default | 9214 | False | - | - |
| Ethernet47/1 | P2P_n3-ethf-lf12_Ethernet61/1 | - | 10.216.1.28/31 | default | 9214 | False | - | - |
| Ethernet48/1 | P2P_n3-ethf-lf12_Ethernet62/1 | - | 10.216.1.30/31 | default | 9214 | False | - | - |
| Ethernet49/1 | P2P_n3-ethf-lf13_Ethernet59/1 | - | 10.216.1.48/31 | default | 9214 | False | - | - |
| Ethernet50/1 | P2P_n3-ethf-lf13_Ethernet60/1 | - | 10.216.1.50/31 | default | 9214 | False | - | - |
| Ethernet51/1 | P2P_n3-ethf-lf13_Ethernet61/1 | - | 10.216.1.52/31 | default | 9214 | False | - | - |
| Ethernet52/1 | P2P_n3-ethf-lf13_Ethernet62/1 | - | 10.216.1.54/31 | default | 9214 | False | - | - |
| Ethernet53/1 | P2P_n3-ethf-lf14_Ethernet59/1 | - | 10.216.1.72/31 | default | 9214 | False | - | - |
| Ethernet54/1 | P2P_n3-ethf-lf14_Ethernet60/1 | - | 10.216.1.74/31 | default | 9214 | False | - | - |
| Ethernet55/1 | P2P_n3-ethf-lf14_Ethernet61/1 | - | 10.216.1.76/31 | default | 9214 | False | - | - |
| Ethernet56/1 | P2P_n3-ethf-lf14_Ethernet62/1 | - | 10.216.1.78/31 | default | 9214 | False | - | - |

#### Ethernet Interfaces Device Configuration

```eos
!
interface Ethernet1/1
   description P2P_n3-ethf-lf01_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.16/31
!
interface Ethernet2/1
   description P2P_n3-ethf-lf01_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.18/31
!
interface Ethernet3/1
   description P2P_n3-ethf-lf01_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.20/31
!
interface Ethernet4/1
   description P2P_n3-ethf-lf01_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.22/31
!
interface Ethernet5/1
   description P2P_n3-ethf-lf02_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.40/31
!
interface Ethernet6/1
   description P2P_n3-ethf-lf02_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.42/31
!
interface Ethernet7/1
   description P2P_n3-ethf-lf02_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.44/31
!
interface Ethernet8/1
   description P2P_n3-ethf-lf02_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.46/31
!
interface Ethernet9/1
   description P2P_n3-ethf-lf03_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.64/31
!
interface Ethernet10/1
   description P2P_n3-ethf-lf03_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.66/31
!
interface Ethernet11/1
   description P2P_n3-ethf-lf03_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.68/31
!
interface Ethernet12/1
   description P2P_n3-ethf-lf03_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.70/31
!
interface Ethernet13/1
   description P2P_n3-ethf-lf04_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.88/31
!
interface Ethernet14/1
   description P2P_n3-ethf-lf04_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.90/31
!
interface Ethernet15/1
   description P2P_n3-ethf-lf04_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.92/31
!
interface Ethernet16/1
   description P2P_n3-ethf-lf04_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.94/31
!
interface Ethernet17/1
   description P2P_n3-ethf-lf05_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.112/31
!
interface Ethernet18/1
   description P2P_n3-ethf-lf05_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.114/31
!
interface Ethernet19/1
   description P2P_n3-ethf-lf05_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.116/31
!
interface Ethernet20/1
   description P2P_n3-ethf-lf05_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.118/31
!
interface Ethernet21/1
   description P2P_n3-ethf-lf06_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.136/31
!
interface Ethernet22/1
   description P2P_n3-ethf-lf06_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.138/31
!
interface Ethernet23/1
   description P2P_n3-ethf-lf06_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.140/31
!
interface Ethernet24/1
   description P2P_n3-ethf-lf06_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.142/31
!
interface Ethernet25/1
   description P2P_n3-ethf-lf07_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.160/31
!
interface Ethernet26/1
   description P2P_n3-ethf-lf07_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.162/31
!
interface Ethernet27/1
   description P2P_n3-ethf-lf07_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.164/31
!
interface Ethernet28/1
   description P2P_n3-ethf-lf07_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.166/31
!
interface Ethernet29/1
   description P2P_n3-ethf-lf08_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.184/31
!
interface Ethernet30/1
   description P2P_n3-ethf-lf08_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.186/31
!
interface Ethernet31/1
   description P2P_n3-ethf-lf08_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.188/31
!
interface Ethernet32/1
   description P2P_n3-ethf-lf08_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.190/31
!
interface Ethernet33/1
   description P2P_n3-ethf-lf09_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.208/31
!
interface Ethernet34/1
   description P2P_n3-ethf-lf09_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.210/31
!
interface Ethernet35/1
   description P2P_n3-ethf-lf09_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.212/31
!
interface Ethernet36/1
   description P2P_n3-ethf-lf09_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.214/31
!
interface Ethernet37/1
   description P2P_n3-ethf-lf10_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.232/31
!
interface Ethernet38/1
   description P2P_n3-ethf-lf10_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.234/31
!
interface Ethernet39/1
   description P2P_n3-ethf-lf10_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.236/31
!
interface Ethernet40/1
   description P2P_n3-ethf-lf10_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.0.238/31
!
interface Ethernet41/1
   description P2P_n3-ethf-lf11_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.0/31
!
interface Ethernet42/1
   description P2P_n3-ethf-lf11_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.2/31
!
interface Ethernet43/1
   description P2P_n3-ethf-lf11_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.4/31
!
interface Ethernet44/1
   description P2P_n3-ethf-lf11_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.6/31
!
interface Ethernet45/1
   description P2P_n3-ethf-lf12_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.24/31
!
interface Ethernet46/1
   description P2P_n3-ethf-lf12_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.26/31
!
interface Ethernet47/1
   description P2P_n3-ethf-lf12_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.28/31
!
interface Ethernet48/1
   description P2P_n3-ethf-lf12_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.30/31
!
interface Ethernet49/1
   description P2P_n3-ethf-lf13_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.48/31
!
interface Ethernet50/1
   description P2P_n3-ethf-lf13_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.50/31
!
interface Ethernet51/1
   description P2P_n3-ethf-lf13_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.52/31
!
interface Ethernet52/1
   description P2P_n3-ethf-lf13_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.54/31
!
interface Ethernet53/1
   description P2P_n3-ethf-lf14_Ethernet59/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.72/31
!
interface Ethernet54/1
   description P2P_n3-ethf-lf14_Ethernet60/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.74/31
!
interface Ethernet55/1
   description P2P_n3-ethf-lf14_Ethernet61/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.76/31
!
interface Ethernet56/1
   description P2P_n3-ethf-lf14_Ethernet62/1
   no shutdown
   mtu 9214
   speed 400g
   no switchport
   ip address 10.216.1.78/31
```

### Loopback Interfaces

#### Loopback Interfaces Summary

##### IPv4

| Interface | Description | VRF | IP Address |
| --------- | ----------- | --- | ---------- |
| Loopback0 | ROUTER_ID | default | 10.216.254.3/32 |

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
   ip address 10.216.254.3/32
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
| 65000 | 10.216.254.3 |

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
| 10.216.0.17 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.19 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.21 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.23 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.41 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.43 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.45 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.47 | 65101 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.65 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.67 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.69 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.71 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.89 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.91 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.93 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.95 | 65103 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.113 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.115 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.117 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.119 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.137 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.139 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.141 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.143 | 65105 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.161 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.163 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.165 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.167 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.185 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.187 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.189 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.191 | 65107 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.209 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.211 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.213 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.215 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.233 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.235 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.237 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.0.239 | 65109 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.1 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.3 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.5 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.7 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.25 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.27 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.29 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.31 | 65111 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.49 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.51 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.53 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.55 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.73 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.75 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.77 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
| 10.216.1.79 | 65113 | default | - | Inherited from peer group IPv4-UNDERLAY-PEERS | Inherited from peer group IPv4-UNDERLAY-PEERS | - | - | - | - | - | - | - | - |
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

#### Router BGP EVPN Address Family

##### EVPN Peer Groups

| Peer Group | Activate | Route-map In | Route-map Out | Peer-tag In | Peer-tag Out | Encapsulation | Next-hop-self Source Interface |
| ---------- | -------- | ------------ | ------------- | ----------- | ------------ | ------------- | ------------------------------ |
| EVPN-OVERLAY-PEERS | True | - | - | - | - | default | - |

#### Router BGP Device Configuration

```eos
!
router bgp 65000
   router-id 10.216.254.3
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
   neighbor 10.216.0.17 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.17 remote-as 65101
   neighbor 10.216.0.17 description n3-ethf-lf01_Ethernet59/1
   neighbor 10.216.0.19 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.19 remote-as 65101
   neighbor 10.216.0.19 description n3-ethf-lf01_Ethernet60/1
   neighbor 10.216.0.21 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.21 remote-as 65101
   neighbor 10.216.0.21 description n3-ethf-lf01_Ethernet61/1
   neighbor 10.216.0.23 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.23 remote-as 65101
   neighbor 10.216.0.23 description n3-ethf-lf01_Ethernet62/1
   neighbor 10.216.0.41 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.41 remote-as 65101
   neighbor 10.216.0.41 description n3-ethf-lf02_Ethernet59/1
   neighbor 10.216.0.43 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.43 remote-as 65101
   neighbor 10.216.0.43 description n3-ethf-lf02_Ethernet60/1
   neighbor 10.216.0.45 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.45 remote-as 65101
   neighbor 10.216.0.45 description n3-ethf-lf02_Ethernet61/1
   neighbor 10.216.0.47 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.47 remote-as 65101
   neighbor 10.216.0.47 description n3-ethf-lf02_Ethernet62/1
   neighbor 10.216.0.65 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.65 remote-as 65103
   neighbor 10.216.0.65 description n3-ethf-lf03_Ethernet59/1
   neighbor 10.216.0.67 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.67 remote-as 65103
   neighbor 10.216.0.67 description n3-ethf-lf03_Ethernet60/1
   neighbor 10.216.0.69 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.69 remote-as 65103
   neighbor 10.216.0.69 description n3-ethf-lf03_Ethernet61/1
   neighbor 10.216.0.71 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.71 remote-as 65103
   neighbor 10.216.0.71 description n3-ethf-lf03_Ethernet62/1
   neighbor 10.216.0.89 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.89 remote-as 65103
   neighbor 10.216.0.89 description n3-ethf-lf04_Ethernet59/1
   neighbor 10.216.0.91 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.91 remote-as 65103
   neighbor 10.216.0.91 description n3-ethf-lf04_Ethernet60/1
   neighbor 10.216.0.93 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.93 remote-as 65103
   neighbor 10.216.0.93 description n3-ethf-lf04_Ethernet61/1
   neighbor 10.216.0.95 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.95 remote-as 65103
   neighbor 10.216.0.95 description n3-ethf-lf04_Ethernet62/1
   neighbor 10.216.0.113 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.113 remote-as 65105
   neighbor 10.216.0.113 description n3-ethf-lf05_Ethernet59/1
   neighbor 10.216.0.115 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.115 remote-as 65105
   neighbor 10.216.0.115 description n3-ethf-lf05_Ethernet60/1
   neighbor 10.216.0.117 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.117 remote-as 65105
   neighbor 10.216.0.117 description n3-ethf-lf05_Ethernet61/1
   neighbor 10.216.0.119 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.119 remote-as 65105
   neighbor 10.216.0.119 description n3-ethf-lf05_Ethernet62/1
   neighbor 10.216.0.137 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.137 remote-as 65105
   neighbor 10.216.0.137 description n3-ethf-lf06_Ethernet59/1
   neighbor 10.216.0.139 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.139 remote-as 65105
   neighbor 10.216.0.139 description n3-ethf-lf06_Ethernet60/1
   neighbor 10.216.0.141 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.141 remote-as 65105
   neighbor 10.216.0.141 description n3-ethf-lf06_Ethernet61/1
   neighbor 10.216.0.143 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.143 remote-as 65105
   neighbor 10.216.0.143 description n3-ethf-lf06_Ethernet62/1
   neighbor 10.216.0.161 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.161 remote-as 65107
   neighbor 10.216.0.161 description n3-ethf-lf07_Ethernet59/1
   neighbor 10.216.0.163 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.163 remote-as 65107
   neighbor 10.216.0.163 description n3-ethf-lf07_Ethernet60/1
   neighbor 10.216.0.165 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.165 remote-as 65107
   neighbor 10.216.0.165 description n3-ethf-lf07_Ethernet61/1
   neighbor 10.216.0.167 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.167 remote-as 65107
   neighbor 10.216.0.167 description n3-ethf-lf07_Ethernet62/1
   neighbor 10.216.0.185 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.185 remote-as 65107
   neighbor 10.216.0.185 description n3-ethf-lf08_Ethernet59/1
   neighbor 10.216.0.187 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.187 remote-as 65107
   neighbor 10.216.0.187 description n3-ethf-lf08_Ethernet60/1
   neighbor 10.216.0.189 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.189 remote-as 65107
   neighbor 10.216.0.189 description n3-ethf-lf08_Ethernet61/1
   neighbor 10.216.0.191 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.191 remote-as 65107
   neighbor 10.216.0.191 description n3-ethf-lf08_Ethernet62/1
   neighbor 10.216.0.209 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.209 remote-as 65109
   neighbor 10.216.0.209 description n3-ethf-lf09_Ethernet59/1
   neighbor 10.216.0.211 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.211 remote-as 65109
   neighbor 10.216.0.211 description n3-ethf-lf09_Ethernet60/1
   neighbor 10.216.0.213 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.213 remote-as 65109
   neighbor 10.216.0.213 description n3-ethf-lf09_Ethernet61/1
   neighbor 10.216.0.215 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.215 remote-as 65109
   neighbor 10.216.0.215 description n3-ethf-lf09_Ethernet62/1
   neighbor 10.216.0.233 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.233 remote-as 65109
   neighbor 10.216.0.233 description n3-ethf-lf10_Ethernet59/1
   neighbor 10.216.0.235 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.235 remote-as 65109
   neighbor 10.216.0.235 description n3-ethf-lf10_Ethernet60/1
   neighbor 10.216.0.237 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.237 remote-as 65109
   neighbor 10.216.0.237 description n3-ethf-lf10_Ethernet61/1
   neighbor 10.216.0.239 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.0.239 remote-as 65109
   neighbor 10.216.0.239 description n3-ethf-lf10_Ethernet62/1
   neighbor 10.216.1.1 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.1 remote-as 65111
   neighbor 10.216.1.1 description n3-ethf-lf11_Ethernet59/1
   neighbor 10.216.1.3 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.3 remote-as 65111
   neighbor 10.216.1.3 description n3-ethf-lf11_Ethernet60/1
   neighbor 10.216.1.5 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.5 remote-as 65111
   neighbor 10.216.1.5 description n3-ethf-lf11_Ethernet61/1
   neighbor 10.216.1.7 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.7 remote-as 65111
   neighbor 10.216.1.7 description n3-ethf-lf11_Ethernet62/1
   neighbor 10.216.1.25 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.25 remote-as 65111
   neighbor 10.216.1.25 description n3-ethf-lf12_Ethernet59/1
   neighbor 10.216.1.27 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.27 remote-as 65111
   neighbor 10.216.1.27 description n3-ethf-lf12_Ethernet60/1
   neighbor 10.216.1.29 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.29 remote-as 65111
   neighbor 10.216.1.29 description n3-ethf-lf12_Ethernet61/1
   neighbor 10.216.1.31 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.31 remote-as 65111
   neighbor 10.216.1.31 description n3-ethf-lf12_Ethernet62/1
   neighbor 10.216.1.49 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.49 remote-as 65113
   neighbor 10.216.1.49 description n3-ethf-lf13_Ethernet59/1
   neighbor 10.216.1.51 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.51 remote-as 65113
   neighbor 10.216.1.51 description n3-ethf-lf13_Ethernet60/1
   neighbor 10.216.1.53 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.53 remote-as 65113
   neighbor 10.216.1.53 description n3-ethf-lf13_Ethernet61/1
   neighbor 10.216.1.55 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.55 remote-as 65113
   neighbor 10.216.1.55 description n3-ethf-lf13_Ethernet62/1
   neighbor 10.216.1.73 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.73 remote-as 65113
   neighbor 10.216.1.73 description n3-ethf-lf14_Ethernet59/1
   neighbor 10.216.1.75 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.75 remote-as 65113
   neighbor 10.216.1.75 description n3-ethf-lf14_Ethernet60/1
   neighbor 10.216.1.77 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.77 remote-as 65113
   neighbor 10.216.1.77 description n3-ethf-lf14_Ethernet61/1
   neighbor 10.216.1.79 peer group IPv4-UNDERLAY-PEERS
   neighbor 10.216.1.79 remote-as 65113
   neighbor 10.216.1.79 description n3-ethf-lf14_Ethernet62/1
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
