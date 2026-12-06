---
layout: post
title:  "Speedup your KVM migration in Proxmox"
description: "How to speed up KVM live migration in Proxmox on a dedicated network by disabling the secure migration tunnel"
date:   2014-11-26 17:05:45
categories:
- virtualization
tags:
- kvm
- proxmox
- linux
comments: true
---

Why did a 10 Gb/s link carry so little traffic during our [Proxmox](https://www.proxmox.com/) migration? Live migration moves a running KVM (Kernel-based Virtual Machine) guest from one host to another. In this 2014 test its memory traveled through an encrypted SSH connection. The aim was to see how much throughput the protected connection cost on an already isolated migration network.


```bash
Nov 24 12:26:41 starting migration of VM 123 to node 'proxmox1' (10.0.1.1)
Nov 24 12:26:41 copying disk images
Nov 24 12:26:41 starting VM 123 on remote node 'proxmox1'
Nov 24 12:26:43 starting ssh migration tunnel
Nov 24 12:26:43 starting online/live migration on localhost:60000
Nov 24 12:26:43 migrate_set_speed: 8589934592
Nov 24 12:26:43 migrate_set_downtime: 0.1
Nov 24 12:26:45 migration status: active (transferred 133567908, remaining 930062336), total 1082789888)
Nov 24 12:26:47 migration status: active (transferred 273781779, remaining 788221952), total 1082789888)

...

Nov 24 12:26:58 migration status: active (transferred 1036346176, remaining 20889600), total 1082789888)
Nov 24 12:26:58 migration status: active (transferred 1059940218, remaining 11558912), total 1082789888)
Nov 24 12:26:59 migration speed: 64.00 MB/s - downtime 54 ms
Nov 24 12:26:59 migration status: completed
Nov 24 12:27:02 migration finished successfuly (duration 00:00:21)
TASK OK
```


For comparison, we used this option on a private network dedicated to migration. The setting is version-specific and removes encryption from the memory transfer, which can expose private data in the guest. The example is not appropriate for a shared or untrusted network.

```bash
$ cat /etc/pve/datacenter.cfg
  ....
  migration_unsecure: 1
```

Here is the second run, using the dedicated network:

```bash
Nov 24 12:42:19 starting migration of VM 100 to node 'proxmox2' (10.0.1.2)
Nov 24 12:42:19 copying disk images
Nov 24 12:42:19 starting VM 100 on remote node 'proxmox2'
Nov 24 12:42:35 starting ssh migration tunnel
Nov 24 12:42:36 starting online/live migration on 10.0.1.2:60000
Nov 24 12:42:36 migrate_set_speed: 8589934592
Nov 24 12:42:36 migrate_set_downtime: 0.1
Nov 24 12:42:38 migration status: active (transferred 728684636, remaining 5655494656), total 6451433472)
Nov 24 12:42:40 migration status: active (transferred 1465523175, remaining 4865253376), total 6451433472)

....

Nov 24 12:42:55 migration status: active (transferred 7115710846, remaining 69742592), total 6451433472)
Nov 24 12:42:55 migration speed: 323.37 MB/s - downtime 262 ms
Nov 24 12:42:55 migration status: completed
Nov 24 12:42:58 migration finished successfuly (duration 00:00:39)
TASK OK
```

The logged transfer rate rose from about 64 MB/s to 323 MB/s. These runs moved different guests and amounts of memory; the logs illustrate the trade-off rather than isolating encryption cost in a controlled benchmark. Total duration and interruption increased in the second example despite its higher transfer rate.



