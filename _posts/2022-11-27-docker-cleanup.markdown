---
layout: post
title:  "Cleaning up Docker space"
subtitle: >
  Find what is taking disk space in Docker. Then decide which stopped processes,
  unused images, and stored data you can afford to remove.
description: "Check Docker disk usage and understand what each cleanup command can delete."
date:   2022-11-27 10:05:45
categories:
- software
tags:
- docker
- linux
- unix
comments: true
---

Docker can take up disk space even when little is running. An **image** is a template for an application and its dependencies. A **container** is an instance of an image and can retain changes after it stops. A **volume** stores data separately, so it may still contain useful files even if no container currently uses it. Start with `docker system df` to see which category is using disk space, then remove only what you no longer need.

**Step 1: remove stopped containers.** The pipeline lists all container IDs and attempts to remove each one. The example uses no force flag, so the removal command refuses running containers. It still deletes the stopped container's writable layer; recover anything you need from it first.

```
docker ps -aq| xargs docker rm
```

**Step 2: remove dangling images.** These are untagged images that Docker reports as dangling. The filter keeps the removal limited to that group. 

```
docker rmi $(docker images -q --filter "dangling=true")
```


Docker also has cleanup commands called **prune** commands:

1. See Docker disk usage: `docker system df`.
2. Remove stopped containers: `docker container prune`.
3. Remove unused volumes: `docker volume prune`. Read the confirmation prompt before proceeding. An unused volume is one not referenced by a container, not necessarily one with unimportant data.
4. For a broader cleanup, `docker system prune` removes these categories by default:
    - all stopped containers
    - all networks not used by at least one container
    - all dangling images
    - unused build cache (saved intermediate work from earlier image builds)



