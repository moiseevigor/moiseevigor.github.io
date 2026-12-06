---
layout: post
title:  "Get file creation time on Linux with EXT4"
description: "How to extract the file creation time on Linux with the EXT4 filesystem"
date:   2015-01-30 18:05:45
categories:
- software
tags:
- ext4
- linux
- unix
comments: true
---

The goal is to find when a file was created, rather than when its contents or permissions last changed. This 2015 note shows how to read the creation timestamp directly from ext4, a Linux filesystem, when it is present in the filesystem’s metadata. The discussion of command support below is historical.

The answer at [unix.stackexchange.com/get-file-created-creation-time](https://unix.stackexchange.com/a/24442/13721) lists the traditional timestamps. An inode is the disk record that stores a file’s metadata.

> Linux offers three timestamps for files: time of last access of contents (atime), time of last modification of contents (mtime), and time of last modification of the inode (metadata, ctime).

You may recover the file creation date if you deal with a capable filesystem like [EXT4 - journaling file system for Linux](https://en.wikipedia.org/wiki/Ext4):

> **Improved timestamps**

> ... Ext4 provides timestamps measured in nanoseconds. In addition, ext4 also adds support for date-created timestamps.

At the time, the question was how to expose the stored value to ordinary programs:

> ... as [Theodore Ts'o points out](https://www.redhat.com/archives/ext3-users/2006-October/msg00015.html), while it is easy to add an extra creation-date field in the inode (thus technically enabling support for date-created timestamps in ext4), it is more difficult to modify or add the necessary system calls, like stat() (which would probably require a new version) and the various libraries that depend on them (like glibc). These changes would require coordination of many projects. So even if ext4 developers implement initial support for creation-date timestamps, this feature will not be available to user programs for now.

Which ends up with [the Linus final quote](https://lkml.org/lkml/2010/7/22/249)

> Let's wait five years and see if there is actually any consensus on it being needed and used at all, rather than rush into something just because "we can".

With the historical discussion in view, here is the original reading break before the commands.

<iframe scrolling="no" frameborder="0" allowTransparency="true" src="https://www.deezer.com/plugins/player?autoplay=false&amp;playlist=true&amp;width=720&amp;height=240&amp;cover=true&amp;type=playlist&amp;id=1157085741&amp;title=&amp;app_id=undefined" width="720" height="240"></iframe>

<br>

Start with the familiar `stat` command, which reports file metadata.

```bash
NAME
      stat - display file or file system status

SYNOPSIS
       stat [OPTION]... FILE...

DESCRIPTION
       Display file or file system status.
```

The `debugfs` utility can inspect ext4 metadata directly. For this task, its read-only mode is enough:

```bash
NAME
       debugfs - ext2/ext3/ext4 file system debugger

SYNOPSIS
       debugfs [ -Vwci ] [ -b blocksize ] [ -s superblock ] [ -f cmd_file ] [ -R request ] [ -d data_source_device ] [ device ]

DESCRIPTION
       The debugfs program is an interactive file system debugger. It can be used to examine and change the state of an ext2, ext3, or ext4 file system.
       device is the special file corresponding to the device containing the file system (e.g /dev/hdXX).
```

Ask `debugfs` to run its own `stat` operation on the file. The file path is relative to the filesystem root, and the final argument is the partition containing it.

```bash
$ debugfs -R 'stat <filename>' </dev/sdXX - partition name>
```

Look for `crtime`, the creation time. The `ctime` line is the last metadata change, not the creation date.

```bash
Inode: 1071162   Type: regular    Mode:  0644   Flags: 0x80000
Generation: 1324300925    Version: 0x00000000:00000001
User:   105   Group:   114   Size: 1831803
File ACL: 0    Directory ACL: 0
Links: 1   Blockcount: 3592
Fragment:  Address: 0    Number: 0    Size: 0
 ctime: 0x54cba040:2718d1c8 -- Fri Jan 30 16:16:16 2015
 atime: 0x54cba167:94c3cfa0 -- Fri Jan 30 16:21:11 2015
 mtime: 0x54cba040:2718d1c8 -- Fri Jan 30 16:16:16 2015
 crtime: 0x54ca6763:94c3c518 -- Thu Jan 29 18:01:23 2015
Size of extra inode fields: 28
EXTENTS:
(0): 4229445, (1-7): 4261097-4261103, ...
```

So let's write the [`xstat` utility](https://gist.github.com/moiseevigor/8c496f632137605b322e) before the consensus comes :)

<script src="https://gist.github.com/moiseevigor/8c496f632137605b322e.js"></script>

The original helper wraps this lookup for a list of files. Its example output puts the creation time first, followed by the filename:

```bash
$ xstat *
Tue Jan 13 17:41:05 2015	404.html
Thu Feb  5 23:19:19 2015	about.md
Sun Jan 18 01:28:51 2015	archives.html
Tue Jan 13 17:41:05 2015	atom.xml
Thu Feb  5 22:32:52 2015	categories.html
Thu Feb  5 23:24:40 2015	_config.yml
Tue Jan 13 17:41:05 2015	_drafts
Thu Feb  5 21:50:47 2015	Gemfile
Thu Feb  5 21:50:47 2015	Gemfile.lock
Tue Jan 13 17:41:05 2015	_includes
Tue Jan 13 17:41:05 2015	index.html
Tue Jan 13 17:41:05 2015	_layouts
Tue Feb  3 22:42:06 2015	learning-nosql-php.html
Tue Jan 13 17:41:05 2015	LICENSE.md
Thu Feb  5 20:36:30 2015	plugins
Tue Jan 13 17:41:05 2015	_posts
Tue Jan 13 17:41:05 2015	public
Tue Jan 13 17:41:05 2015	README.md
Tue Jan 13 17:41:05 2015	search
Wed Jan 14 20:08:17 2015	_site
Thu Feb  5 22:51:27 2015	tags.html
```

