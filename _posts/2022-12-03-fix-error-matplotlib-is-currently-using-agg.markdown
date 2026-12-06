---
layout: post
title:  "Fixing error 'Matplotlib is currently using agg'"
subtitle: >
  Matplotlib can save a plot without a screen, but opening a window from a
  container requires an interactive plotting backend and access to a display.
description: "Understand the Agg warning and what a Docker container needs to display a Matplotlib window over X11."
date:   2022-12-03 10:05:45
categories:
- software
tags:
- docker
- linux
- unix
comments: true
---

I wanted a Python plotting script inside Docker to open a window on my Linux desktop. The warning says Matplotlib selected **Agg**, an image renderer that can make files but cannot open a window. If you only need an image file, saving the figure avoids the display entirely.

For a window, two things must line up. Matplotlib needs an **interactive backend**, the part that opens a window and handles input. The container also needs permission to reach the host's **X11 display server**, which draws windows on the desktop. This is the short example I used to test that arrangement:

```
import matplotlib.pyplot as plt
import numpy as np

# evenly sampled time at 200ms intervals
t = np.arange(0., 5., 0.2)

# red dashes, blue squares and green triangles
plt.plot(t, t, 'r--', t, t**2, 'bs', t, t**3, 'g^')
plt.show()
```

The example below grants local processes with the root identity access to the display, not just this program. Use that permission only for a trusted local container and remove the grant when done. Do not copy it into a shared or remote deployment. 

```
xhost local:root
```

Run the script in the container. This transcript includes the warning I got while the setup was still incomplete:

```
docker run -it --rm --env="DISPLAY" -v "/tmp/.X11-unix:/tmp/.X11-unix:rw" -v $PWD:/app python-container python /app/example.py

/app/example.py:9: UserWarning: Matplotlib is currently using agg, which is a non-GUI backend, so cannot show the figure.
  plt.show()
```

The build recipe records the X11 client library used in the original setup. That library alone does not provide Matplotlib's interactive toolkit: the container also has to have a supported toolkit and back end available, and Matplotlib must select it. This example used a local X11 display; it is not a guarantee for other hosts or for an unpinned `python` base image.

```
FROM python

RUN apt-get update && \
    apt-get install -y \
        python3 \
        python3-setuptools \
        libx11-6 \
        ca-certificates

RUN pip3 install numpy matplotlib

WORKDIR /app
```

Once the container has a working interactive backend and can connect to the host display, the same script can open a plot window.

**Note 1**. To build an image run 

```
docker build -t python-container .
```

**Note 2**. What does `--env="DISPLAY"` stand for? `--env` propagates the `$DISPLAY` environment variable into the container.

 **Note 3**. What does `-v "/tmp/.X11-unix:/tmp/.X11-unix:rw"` do? It shares the X11 socket directory at the same path inside the container. A socket is the local connection point that lets the application talk to the host display server.


