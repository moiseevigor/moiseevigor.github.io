---
layout: post
title:  "Manage wisely your cache setting in Ceph"
description: "Notes on cache settings in Ceph and how to avoid the pitfalls"
date:   2014-11-24 15:05:45
categories:
- virtualization
tags:
- ceph
- linux
- ubuntu
comments: true
---

After moving virtual machine disks to [Ceph](https://docs.ceph.com/en/latest/rbd/index.html), we wanted to know where the extra memory went. The key was that the setting is for one disk, not one host. Ceph’s block device presents remote storage as a disk; the application library (`librbd`) can use some host memory as a cache, a temporary store for disk data.

Suddenly after migration to Ceph we started observing the doubling of memory usage by every virtual machine.


![Memory usage by a virtual machine after its disks moved to Ceph](/public/images/manage-wisely-cache-setting-ceph-1.png)

After some research we found a configuration error in `ceph.conf`. The option `rbd cache size` describes the amount of cache reserved for **every virtual disk**, so the configured cache budget, rather than total virtual-machine memory, is


```bash
total amount of ram = (number of virtual disks)  X  (rbd cache size)
```

We chose a 64 MiB cache per disk in this 2014 installation. The settings labeled “dirty” govern writes that the cache has accepted but not yet sent to storage. This is the configuration we tested, not a sizing rule for other clusters:

```bash
rbd cache = true
rbd cache size = 67108864 # (64MB)
rbd cache max dirty = 50331648 # (48MB)
rbd cache target dirty = 33554432 # (32MB)
rbd cache max dirty age = 2
rbd cache writethrough until flush = true
```


Now push the configuration to the virtual hosts

```bash
$ ceph-deploy --overwrite-conf config push host1 host2
```

To apply settings without virtual machine restart use KVM live migration, which moves a running virtual machine to another host. After the virtual machine is migrated from `host1` to `host2` the new process will start taking into account the modification to the ceph configuration.

If not sure about the settings, leave Ceph's default values for the amount of cache and simply enable it

```bash
rbd cache = true
rbd cache writethrough until flush = true
```


