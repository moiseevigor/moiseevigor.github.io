---
layout: post
title:  "Monitor GPU utilization with nvidia-smi"
subtitle: >
  Watch a graphics processing unit during training to see when it is working,
  when it is waiting, and how its memory and power use change.
description: "Read a one-time NVIDIA device summary or monitor activity, memory, power, and temperature continuously."
date:   2022-11-27 10:05:45
categories:
- software
tags:
- datascience
- docker
- linux
comments: true
---

Is the graphics processing unit (GPU) busy throughout a training run, or does it repeatedly go idle? Watching activity over time can tell you where to investigate next. A single low reading cannot show whether the device is waiting for data, between steps, or simply running a small job.

The NVIDIA driver for this 2022 setup included `nvidia-smi`. With no flags it gives a one-time device summary and shows which processes are using GPU memory:

```
$ nvidia-smi
Fri Dec  2 23:13:41 2022       
+-----------------------------------------------------------------------------+
| NVIDIA-SMI 515.65.01    Driver Version: 515.65.01    CUDA Version: 11.7     |
|-------------------------------+----------------------+----------------------+
| GPU  Name        Persistence-M| Bus-Id        Disp.A | Volatile Uncorr. ECC |
| Fan  Temp  Perf  Pwr:Usage/Cap|         Memory-Usage | GPU-Util  Compute M. |
|                               |                      |               MIG M. |
|===============================+======================+======================|
|   0  NVIDIA GeForce ...  Off  | 00000000:01:00.0  On |                  N/A |
| 20%   50C    P5    25W / 250W |    744MiB / 11264MiB |      0%      Default |
|                               |                      |                  N/A |
+-------------------------------+----------------------+----------------------+
                                                                               
+-----------------------------------------------------------------------------+
| Processes:                                                                  |
|  GPU   GI   CI        PID   Type   Process name                  GPU Memory |
|        ID   ID                                                   Usage      |
|=============================================================================|
|    0   N/A  N/A      4804      G   /usr/lib/xorg/Xorg                292MiB |
|    0   N/A  N/A      4918      G   /usr/bin/gnome-shell              108MiB |
|    0   N/A  N/A     10549      G   ...390539104842029425,131072      340MiB |
+-----------------------------------------------------------------------------+
```

For a continuous view, use device monitoring mode (`dmon`). The letters after `-s` choose groups of measurements: 

```
$ nvidia-smi dmon -s pucvmet
# gpu   pwr gtemp mtemp    sm   mem   enc   dec  mclk  pclk pviol tviol    fb  bar1 sbecc dbecc   pci rxpci txpci
# Idx     W     C     C     %     %     %     %   MHz   MHz     %  bool    MB    MB  errs  errs  errs  MB/s  MB/s
    0    24    46     -     2     4     0     0   810  1151     0     0   791     6     -     -     0    14     0
    0    19    46     -     0     3     0     0   810  1151     0     0   791     6     -     -     0     0     2
    0    20    45     -     0     3     0     0   810  1151     0     0   791     6     -     -     0     0     2
    0    21    46     -     1     3     0     0   810  1151     0     0   791     6     -     -     0     0     2
    0    19    45     -     9    10     0     0   810  1151     0     0   821     6     -     -     0     0     0
```

Read several rows together. In the example, `sm` is the activity of the GPU's compute units, while `fb` is the amount of device memory in use. Several samples show activity near zero even though memory is allocated: holding data on the device is different from doing computation on it. A dash means a value was not reported. The useful groups are:

* p - Power Usage (in Watts) and Gpu/Memory Temperature (in C) if supported
* **u - Utilization (compute units, memory, video encoder and video decoder activity, in percent)**
* c - Proc and Mem Clocks (in MHz)
* v - Power Violations (in %) and Thermal Violations (as a boolean flag) 
* m - device memory use and the portion mapped for host access (BAR1) (in MB)
* e - error-correcting memory reports and retries on the link to the host
* **t - data received (Rx) and transmitted (Tx) over the PCI Express link between the GPU and host in MB/s (Maxwell and above)**


