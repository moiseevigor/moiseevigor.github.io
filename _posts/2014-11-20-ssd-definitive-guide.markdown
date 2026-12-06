---
layout: post
title:  "SSD - the definitive guide for Linux!"
description: "The definitive guide for solid state drive configuration in Linux; Tips and tricks; Troubleshooting and configuration suggestions"
date:   2014-11-20 18:05:45
categories:
- hardware
tags:
- ssd
- linux
- unix
comments: true
---

Before tuning a solid-state drive (SSD), check what the drive, controller and operating system actually support. This 2014 checklist follows a SATA drive, where SATA is the connection between the drive and the computer. Its purpose is to distinguish a connection limit from a drive or configuration problem. The examples describe that setup; the exact scheduler and mount settings are not defaults for every Linux system.

## STEP 1:

Compare the number of input/output operations per second (IOPS) against price for the kind of reading and writing you expect. IOPS counts requests rather than bytes transferred; compare ratings measured under similar conditions. This list gives examples: [en.wikipedia.org/wiki/IOPS](https://en.wikipedia.org/wiki/IOPS#Examples).

Check the drive firmware, the software built into the drive, before putting the system into service. A firmware problem can look like a Linux configuration problem.

## STEP 2:

Check that `AHCI` - [Advanced Host Controller Interface](https://en.wikipedia.org/wiki/Advanced_Host_Controller_Interface) is enabled and working:

```bash
$ sudo dmesg | grep -i ahci
    ahci 0000:00:11.0: version 3.0
    ahci 0000:00:11.0: irq 43 for MSI/MSI-X
    ahci 0000:00:11.0: AHCI 0001.0200 32 slots 6 ports 3 Gbps 0x3f impl SATA mode
    ahci 0000:00:11.0: flags: 64bit ncq sntf ilck pm led clo pmp pio slum part 
    scsi0 : ahci
    scsi1 : ahci
    scsi2 : ahci
```

Check whether your controller supports `AHCI`:

```bash
$ sudo lshw | grep -i ahci
    product: 82801JI (ICH10 Family) SATA AHCI Controller
    capabilities: storage msi pm ahci_1.0 bus_master cap_list emulated
    configuration: driver=ahci latency=0
```

AHCI is the interface Linux uses to talk to a compatible SATA controller. On the machine tested here it could be disabled in the BIOS, the computer’s startup settings. Check the existing boot configuration before changing controller modes; the machine might not boot with a different mode.

In this setup I observed unstable disk behavior without AHCI, including problems with TRIM, the command that tells the drive which blocks no longer hold useful data.

Check the connection speed. For example, a 3 Gb/s SATA II link has a theoretical limit of about 300 MB/s after line encoding, which uses 10 transmitted bits for every 8 bits of data.

```bash
$ sudo dmesg | grep SATA
    ahci 0000:00:11.0: AHCI 0001.0200 32 slots 6 ports 3 Gbps 0x3f impl SATA mode
    ata1: SATA max UDMA/133 abar m1024@0xfddffc00 port 0xfddffd00 irq 43
```

Check what is supported by the disk

```bash
$ sudo hdparm -I /dev/sda | grep SATA
    Transport:          Serial, ATA8-AST, SATA 1.0a, SATA II Extensions, SATA Rev 2.5, SATA Rev 2.6, SATA Rev 3.0
```

A drive listing SATA Rev 3.0 supports the 6 Gb/s link rate, but actual throughput depends on both ends of the connection and the workload.

<br>

## STEP 2.5: Pause

<iframe scrolling="no" frameborder="0" allowTransparency="true" src="https://www.deezer.com/plugins/player?autoplay=false&amp;playlist=true&amp;width=700&amp;height=240&amp;cover=true&amp;type=playlist&amp;id=30595446&amp;title=&amp;app_id=undefined" width="700" height="240"></iframe>


<br>

## STEP 3:

Check that disk `TRIM` ([wikipedia.org/wiki/Trim](https://en.wikipedia.org/wiki/Trim_%28computing%29)) works fine

```bash
$ sudo hdparm -I /dev/sda | grep -i trim
       *    Data Set Management TRIM supported (limit 8 blocks)
```

An SSD cannot immediately overwrite flash that still holds old data. TRIM helps the drive reclaim unused blocks ahead of future writes. The listing above reports drive support; the next command checks whether the mounted filesystem can issue the request.

Let's test it simply by executing `fstrim`

```bash
$ sudo fstrim -v /
/: 98147174400 bytes were trimmed
```

The original follow-up used a third-party test script. These commands are kept as a historical example: review downloaded code before running it with administrator privileges, and check the target device first.

```bash
$ sudo wget -O /tmp/test_trim.sh "https://sites.google.com/site/lightrush/random-1/checkiftrimonext4isenabledandworking/test_trim.sh?attredirects=0&d=1"
$ sudo chmod +x /tmp/test_trim.sh
$ sudo /tmp/test_trim.sh <tempfile> 50 /dev/sdX
```

The original test expected zeros on this drive. That result is device-specific, not a universal test of TRIM support. Thanks to [Nicolay Doytchev](https://sites.google.com/site/lightrush/random-1/checkiftrimonext4isenabledandworking/) for this script.

## STEP 4:

Be sure to format the disk with an SSD-friendly file system: `EXT4`, `F2FS`, `BTRFS`, `XFS`
or any other from this list [File systems optimized for flash memory](https://en.wikipedia.org/wiki/List_of_file_systems#File_systems_optimized_for_flash_memory.2C_solid_state_media).

If you are evaluating a filesystem change, first confirm what the current filesystem supports and make a backup. This older conversion example is
[Migrating a live system from ext3 to ext4 filesystem](https://www.debian-administration.org/article/643/Migrating_a_live_system_from_ext3_to_ext4_filesystem) or consider the complete
re-installation of the operating system.

## STEP 5:

Here is the mount configuration from the original test. In this example, `discard` sends discard requests for unused blocks, `noatime` avoids recording each read as a last-access update, and `commit=600` lengthens the filesystem journal’s commit interval. The last setting changes how much recent work can be lost on a crash; this line is not a general recommendation.

```bash
$ cat /etc/fstab
/dev/pve/data /var/lib/vz ext4 discard,noatime,commit=600,defaults 0 1
```

Check whether the disk is identified as non-`rotational`

```bash
$ for f in /sys/block/sd?/queue/rotational; do printf "$f is "; cat $f; done
/sys/block/sda/queue/rotational is 0
```

A value of `0` means Linux treats the device as nonrotational. If a known SSD reports `1`, check what the storage controller or virtualization layer reports before assuming the drive is faulty.

The I/O scheduler decides the order in which the kernel submits disk requests. On this older kernel, square brackets mark the active scheduler, `deadline`.

```bash
$ for f in /sys/block/sd?/queue/scheduler; do printf "$f is "; cat $f; done
/sys/block/sda/queue/scheduler is noop [deadline] cfq
```

This command changes the scheduler on the example device if that scheduler is available. The list of choices depends on the kernel and device.

```bash
$ echo deadline | sudo tee /sys/block/sda/queue/scheduler
```


## References
 - [wiki.debian.org/SSDOptimization](https://wiki.debian.org/SSDOptimization)
 - [zoomingin.net/come-abilitare-funzione-trim-ssd-linux/](https://www.zoomingin.net/come-abilitare-funzione-trim-ssd-linux/)
 - [sites.google.com/site/lightrush/random-1/checkiftrimonext4isenabledandworking](https://sites.google.com/site/lightrush/random-1/checkiftrimonext4isenabledandworking)
 - [superuser.com/questions/417857/how-to-find-sata-controller-version-on-ubuntu-laptop-do-i-have-sata-1-2-or-3](https://superuser.com/questions/417857/how-to-find-sata-controller-version-on-ubuntu-laptop-do-i-have-sata-1-2-or-3)
 - [cyberciti.biz/faq/linux-change-io-scheduler-for-harddisk](https://www.cyberciti.biz/faq/linux-change-io-scheduler-for-harddisk/)