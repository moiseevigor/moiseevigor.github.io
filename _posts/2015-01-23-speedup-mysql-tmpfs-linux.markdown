---
layout: post
title:  "Speedup MySQL with tmpfs"
description: "Speeding up of the temporary table creation by putting the temp dir in RAM"
date:   2015-01-23 10:05:45
categories:
- software
tags:
- linux
- ubuntu
- mysql
- mysqltuner
- iwatch
comments: true
---

Does MySQL spend enough time writing temporary data to make a memory-backed directory worth testing? Some queries create temporary tables to store intermediate results. In this 2015 example, I first used [`mysqltuner`](https://mysqltuner.com/) to check how often MySQL made disk-based temporary tables, then where those files went. The proposed change uses `tmpfs`, a filesystem backed by virtual memory rather than persistent disk storage.

```bash
:~$ sudo mysqltuner
[!!] Temporary tables created on disk: 28% (324K on disk / 1M total)
```

This counter reports that 28% of the temporary tables used the disk-based path. It does not show how much reached the physical drive: the operating system can keep short-lived files in memory.   

Let's find where MySQL saves temporary tables 

```bash
sudo cat /etc/mysql/my.cnf | grep tmpdir
tmpdir		= /tmp
```

If you had no success with the previous one, find out with the query  

```bash
mysql> SHOW GLOBAL VARIABLES LIKE 'tmpdir';
+---------------+-------+
| Variable_name | Value |
+---------------+-------+
| tmpdir        | /tmp  |
+---------------+-------+
1 row in set (0.00 sec)
```

Let's make sure that MySQL is intensively writing to this folder using the great [`iwatch`](https://iwatch.sourceforge.net/index.html) command

```bash
:~$ sudo iwatch /tmp/
[23/gen/2015 10:43:08] IN_CREATE /tmp//#sql_a87_0.MYI
[23/gen/2015 10:43:08] IN_CREATE /tmp//#sql_a87_0.MYD
[23/gen/2015 10:43:08] IN_CLOSE_WRITE /tmp//#sql_a87_0.MYD
[23/gen/2015 10:43:08] IN_CLOSE_WRITE /tmp//#sql_a87_0.MYI
[23/gen/2015 10:43:08] IN_CLOSE_WRITE /tmp//#sql_a87_0.MYI
[23/gen/2015 10:43:08] IN_CLOSE_WRITE /tmp//#sql_a87_0.MYD
```

This trace confirms temporary-file activity in the directory. It does not yet measure time saved. 

The original test changed the mount table, `/etc/fstab`, to put all of `/tmp` on a memory-backed filesystem with a 256 MiB limit. That affects every application using `/tmp`; a full temporary filesystem can break queries or other services. Treat this as a test configuration, not a default.

```bash
:~$ sudo cat /etc/fstab
tmpfs   /tmp         tmpfs   nodev,nosuid,size=256M          0  0
```

Now let's apply it without reboot

```bash
:~$ sudo mount -a
```

Use `iwatch` to confirm that the expected files still appear. To decide whether the change helps, compare run times for the same queries and check memory use and errors. Faster-scrolling file notifications alone are not a benchmark. 


