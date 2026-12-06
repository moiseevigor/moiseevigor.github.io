---
layout: post
title:  "Compile OpenCV 3.4.1 in one line"
description: "Just a fast, short one-line command to compile OpenCV 3.4.1"
date:   2018-02-13 10:05:45
categories:
- software
tags:
- opencv
- linux
comments: true
---

This is the build recipe I used in 2018 when I needed exactly OpenCV 3.4.1, the computer-vision library, plus its optional contributed modules. Building from source lets you choose which features to include; this recipe enables several image, video, and display options but switches off NVIDIA's CUDA support.

The package names below are from that Linux setup, including Python 3.5. Treat this as a historical recipe for an isolated environment, not as instructions to install a current OpenCV release on your main machine. Start by installing the tools and libraries needed to build it.

```bash
apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    git \
    ssl-cert \
    ca-certificates \
    yasm \
    pkg-config \
    libswscale-dev \
    libtbb2 \
    libtbb-dev \
    libjpeg-dev \
    libpng-dev \
    libtiff-dev \
    libjasper-dev \
    libavformat-dev \
    libpq-dev \
    qtbase5-dev \
    python3.5-dev \
    python3-tk
```

The build command downloads both source repositories, selects the same release in each, and uses CMake to configure the build before compiling and installing. Review the system-wide install and cleanup at the end before running it: `rm -rf opencv*` runs from `/` and removes every matching entry there.

```bash
git clone https://github.com/opencv/opencv.git && \
cd opencv; git checkout 3.4.1; cd .. && \
git clone https://github.com/opencv/opencv_contrib.git && \
cd opencv_contrib; git checkout 3.4.1; cd .. && \
cd opencv; mkdir build; cd build && \
cmake -D CMAKE_BUILD_TYPE=RELEASE \
  -D CMAKE_INSTALL_PREFIX=/usr/local \
  -D WITH_CUDA=OFF \
  -D WITH_TBB=ON \
  -D WITH_V4L=ON \
  -D WITH_QT=ON \
  -D WITH_OPENGL=ON \
  -D OPENCV_EXTRA_MODULES_PATH=../../opencv_contrib/modules .. && \
make -j`nproc` && \
make install && \
sh -c 'echo "/usr/local/lib" >> /etc/ld.so.conf.d/opencv.conf' && \
ldconfig && \
cd / && rm -rf opencv*
```

The companion `Dockerfile`, a recipe for a container image, combines TensorFlow 1.5, OpenCV 3.4.1, and Python 3: [https://gist.github.com/moiseevigor/3e9b00066842c20229be47bd5429f6b1](https://gist.github.com/moiseevigor/3e9b00066842c20229be47bd5429f6b1)


