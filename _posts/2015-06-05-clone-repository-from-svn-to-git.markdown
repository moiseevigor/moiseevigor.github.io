---
layout: post
title:  "Clone repository from Subversion to Git"
description: "Small tutorial on how to clone and migrate a whole repository with history from Subversion to Git"
date:   2015-06-05 10:05:45
categories:
- software
tags:
- subversion
- git
- gitlab
- linux
- openssh
comments: true
---

The goal of this migration is to carry over the Subversion (SVN) commit history, not just the current files. The `git svn` bridge reads that history into a Git repository; `origin` is the name used here for the destination server. Create an empty project on GitLab (`https://<gitlab-address>/projects/new`) or GitHub, then import locally and push to it. Replace the server and project placeholders in the transcript with your own.

```bash
git svn clone https://<svn-address>/<projectname>
cd <projectname>
git remote add origin git@gitlab.newentity.it:newentity-sas/<projectname>.git
git push -u origin master
```

The remaining commands are notes for cleaning up an old local working copy. They are separate from the history import above; if the history has already been imported and pushed, do not reinitialize it. Back up the old folder before changing it:


```bash
cp -raux <projectname> <projectname>.`date +'%Y%m%d'`
```

The `.svn` folders hold Subversion’s local tracking data. Delete them only from the copy you intend to detach, not from your only working copy. This historical command assumes directory names contain no spaces.

```bash
cd <projectname>
rm -rf `find . -type d -name .svn`
```

This command initializes Git in the detached copy; by itself it cannot recover Subversion history:

```bash
git init
```

Set the author name and email for future commits. The global options affect every repository on this account.

```bash
git config --global user.name "Full Name"
git config --global user.email "Email@example.com"
```

Inspect the remote address, if one is configured:

```bash
git config remote.origin.url
```

Change the remote `origin`

```bash
git config remote.origin.url git@<gitlab-url>:<username>/<projectname>.git
```

Create a `.gitignore` file

```bash
echo "<projectname>.sublime*" > .gitignore
```

Add files

```bash
git add .
```

Commit the project

```bash
git commit -m "init <projectname>"
[master 820fe97] init <projectname>
```

The original transcript then pulls changes from the destination. Do this only when the repository and remote already share compatible history.

```bash
git pull
```

Publish the commits to the configured remote server:

```bash
git push -u origin master
```
