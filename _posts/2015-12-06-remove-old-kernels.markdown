---
layout: post
title:  "Remove old kernels in Ubuntu"
description: "Handy command to remove old kernels in Ubuntu"
date:   2015-12-06 10:05:45
categories:
- software
tags:
- linux
- unix
comments: true
---

Old Linux kernel packages can fill the partition that holds boot files. This historical Ubuntu command tried to reclaim space while excluding packages for the kernel currently running. It also removes packages without asking for confirmation. Review what the pipeline selects before the final purge step, and keep a known working fallback kernel.

```
dpkg -l 'linux-*' | sed '/^ii/!d;/'"$(uname -r | sed "s/\(.*\)-\([^0-9]\+\)/\1/")"'/d;s/^[^ ]* [^ ]* \([^ ]*\).*/\1/;/[0-9]/!d' | xargs sudo apt-get -y purge
```

`uname -r` prints the running kernel’s release. The pipeline uses it to filter the package listing, assuming the package names and release naming scheme used in the example. Retaining the running release is not the same as preserving a fallback or every needed kernel-related package.

