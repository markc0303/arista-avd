---
all:
  children:
    FABRIC:
      children:
        DC1:
          children:
            DC1_SPINES:
              hosts:
                dc1-spine1:
                  ansible_host: 172.20.96.11
                  anta_tags: [dc1-spine]
                dc1-spine2:
                  ansible_host: 172.20.96.12
                  anta_tags: [dc1-spine]
            DC1_L3_LEAVES:
              hosts:
                dc1-leaf1a:
                  ansible_host: 172.20.96.101
                  anta_tags: [dc1-leaf]
                dc1-leaf1b:
                  ansible_host: 172.20.96.102
                  anta_tags: [dc1-leaf]
                dc1-leaf2a:
                  ansible_host: 172.20.96.103
                  anta_tags: [dc1-leaf]
                dc1-leaf2b:
                  ansible_host: 172.20.96.104
                  anta_tags: [dc1-leaf]
                dc1-borderleaf1:
                  ansible_host: 172.20.96.105
                  anta_tags: [dc1-leaf]
            DC1_L2_LEAVES:
              hosts:
                dc1-leaf1c:
                  ansible_host: 172.20.96.111
                dc1-leaf2c:
                  ansible_host: 172.20.96.112
        DC2:
          children:
            DC2_SPINES:
              hosts:
                dc2-spine1:
                  ansible_host: 172.20.96.21
                  anta_tags: [dc2-spine]
                dc2-spine2:
                  ansible_host: 172.20.96.22
                  anta_tags: [dc2-spine]
            DC2_L3_LEAVES:
              hosts:
                dc2-leaf1a:
                  ansible_host: 172.20.96.201
                  anta_tags: [dc2-leaf]
                dc2-leaf1b:
                  ansible_host: 172.20.96.202
                  anta_tags: [dc2-leaf]
                dc2-leaf2a:
                  ansible_host: 172.20.96.203
                  anta_tags: [dc2-leaf]
                dc2-leaf2b:
                  ansible_host: 172.20.96.204
                  anta_tags: [dc2-leaf]
                dc2-borderleaf1:
                  ansible_host: 172.20.96.205
                  anta_tags: [dc2-leaf]
            DC2_L2_LEAVES:
              hosts:
                dc2-leaf1c:
                  ansible_host: 172.20.96.211
                dc2-leaf2c:
                  ansible_host: 172.20.96.212

    NETWORK_SERVICES:
      children:
        DC1_L3_LEAVES:
        DC1_L2_LEAVES:
        DC2_L3_LEAVES:
        DC2_L2_LEAVES:
    CONNECTED_ENDPOINTS:
      children:
        DC1_L3_LEAVES:
        DC1_L2_LEAVES:
        DC2_L3_LEAVES:
        DC2_L2_LEAVES: