---
layout: post
title:  "Subversion commands"
description: "Simple tips to manipulate subversion `.svn` folder and useful commands"
date:   2015-02-24 10:05:45
categories:
- software
tags:
- subversion
- linux
- ubuntu
comments: true
---

Subversion (`svn`) tracks changes to files. This note collects four tasks for its working copy, the local folder containing the project and Subversion’s tracking records. The goal is to tell untracked or missing files apart, search just the project, or make a separate copy that no longer carries tracking information.

Remove `.svn` tracking directories only from a disposable copy that is meant to be detached from version control. The original command deletes these folders permanently under the current directory and is unsafe for directory names containing spaces.

```bash
$ rm -rf `find . -type d -name .svn`
```

List files outside version control: a leading `?` in `svn status` means Subversion does not track the path.

```bash
$ svn status | grep -e '^?'
```

Schedule already missing files for removal in the next commit. In the status listing, `!` means a tracked path is missing locally. Review that list first; the old pipeline assumes paths contain no spaces and uses forced deletion.

```bash
$ svn st | grep '^!' | awk '{print $2}' | xargs svn delete --force
```

Search the project’s files with `grep`, without descending into Subversion’s tracking directories:

```bash
$ grep -r 'content_graphic' assets/js --exclude-dir=.svn
```


