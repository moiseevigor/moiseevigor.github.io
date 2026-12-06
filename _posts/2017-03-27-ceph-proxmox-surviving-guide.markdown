---
layout: post
title:  "Survival guide with Ceph and Proxmox"
description: "Small survival guide for managing a Proxmox cluster with Ceph storage"
date:   2017-03-27 10:05:45
categories:
- software
tags:
- ceph
- proxmox
- linux
comments: true
---

After working through the [Proxmox Ceph Server manual](https://pve.proxmox.com/wiki/Ceph_Server), I wanted quick answers to two operational questions: which Linux device corresponds to a virtual machine's disk, and how fast can the storage service handle a particular write workload? Proxmox runs the virtual machines; Ceph spreads their storage across a group of machines, called a cluster. These are examples from my 2017 setup.

## Ceph structure info

### Disk structure

In this setup, a mapped [Ceph](/tag/ceph) RADOS Block Device (RBD) appears as a Linux disk. A **pool** is a named grouping of stored data. The directory `/dev/rbd/<pool-name>/` links the familiar virtual-machine disk names to those devices:

```bash
root@node1:~# ls -la /dev/rbd/<pool-name>/
total 0
drwxr-xr-x 2 root root 560 mar 26 15:05 .
drwxr-xr-x 3 root root  60 mar 23 13:29 ..
lrwxrwxrwx 1 root root  11 mar 26 12:39 vm-101-disk-1 -> ../../rbd0
lrwxrwxrwx 1 root root  11 mar 26 13:42 vm-102-disk-1 -> ../../rbd1
lrwxrwxrwx 1 root root  11 mar 23 19:34 vm-103-disk-1 -> ../../rbd2
lrwxrwxrwx 1 root root  11 mar 24 08:31 vm-103-disk-2 -> ../../rbd3
```

Here `vm-101-disk-1` points to `/dev/rbd0`. Use the disk listing to identify its partitions before deciding which one contains the filesystem.

```bash
root@node1:~# fdisk -l /dev/rbd0

Disk /dev/rbd0: 20 GiB, 21474836480 bytes, 41943040 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 4194304 bytes / 4194304 bytes
Disklabel type: dos
Disk identifier: 0x53332713

Device      Boot    Start      End  Sectors   Size Id Type
/dev/rbd0p1 *          63 41110334 41110272  19,6G 83 Linux
/dev/rbd0p2      41110335 41929649   819315 400,1M  5 Extended
/dev/rbd0p5      41110398 41913584   803187 392,2M 82 Linux swap
```

This isolated example mounts the first partition at `/media` to inspect its files. Do not mount a guest disk this way while a running virtual machine can write to the same filesystem.

```bash
root@node1:~# mount /dev/rbd0p1 /media
root@node1:~# df -h
Filesystem                          Size  Used Avail Use% Mounted on
/dev/rbd0p1                          20G   17G  1,4G  93% /media
root@node1:~# ls -la /media/
total 2,1G
drwxr-xr-x  24 root root 4,0K mar 23 13:43 .
drwxr-xr-x  22 root root 4,0K mar  9 18:06 ..
drwxr-xr-x   2 root root 4,0K apr 10  2012 bin
drwxr-xr-x   3 root root 4,0K ago  8  2012 boot
lrwxrwxrwx   1 root root   11 apr  9  2010 cdrom -> media/cdrom
drwxr-xr-x   2 root root 4,0K set  3  2012 dev
drwxr-xr-x 109 root root  12K mar 23 13:43 etc
drwxr-xr-x  11 root root 4,0K mag 21  2013 home
drwxr-xr-x   2 root root 4,0K ott 26  2009 initrd
...
```

## Benchmarking

### 4 KiB write benchmark

This test writes 4,096-byte objects directly to Ceph's storage service. The output separates throughput (megabytes written per second), IOPS (write operations per second), and latency (time per operation). It describes one workload, not the speed an application inside a virtual machine will necessarily see. Use a test pool or confirm there is space for the output: `--no-cleanup` keeps the test objects.

```bash
root@node1:~# /usr/bin/rados -p rbd bench -b 4096 300 write -t 32 \
  --no-cleanup -m 10.0.4.1:6789 -n client.admin --keyring \
  /etc/pve/priv/ceph.client.admin.keyring --auth_supported cephx df

Total time run:         300.015640
Total writes made:      614977
Write size:             4096
Object size:            4096
Bandwidth (MB/sec):     8.0071
Stddev Bandwidth:       3.35268
Max bandwidth (MB/sec): 11.9766
Min bandwidth (MB/sec): 0.03125
Average IOPS:           2049
Stddev IOPS:            858
Max IOPS:               3066
Min IOPS:               8
Average Latency(s):     0.0156087
Stddev Latency(s):      0.0442384
Max latency(s):         1.51347
Min latency(s):         0.00396259
```

<!--
 ## Disk speeds monitoring
-->


