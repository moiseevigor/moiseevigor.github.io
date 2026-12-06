---
layout: post
title:  "Show git branch in the bash command prompt"
description: "Handy way to show the current branch in the command prompt of your bash shell"
date:   2015-12-08 10:05:45
categories:
- software
tags:
- git
- linux
comments: true
---

When switching between Git branches, it helps to see the current branch before running a command. Bash builds the prompt from the `PS1` variable. In the example, `$(__git_ps1)` runs Git’s prompt helper to obtain a short branch label. Add it to the prompt definition in `~/.bashrc`, Bash’s startup file for interactive shells.

```
if [ "$color_prompt" = yes ]; then
    PS1='${debian_chroot:+($debian_chroot)}\[\033[01;32m\]\u@\h\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]$(__git_ps1)\$ '
else
    PS1='${debian_chroot:+($debian_chroot)}\u@\h:\w$(__git_ps1)\$ '
fi
```

Check the helper inside a Git working folder. The original Ubuntu 14.04 setup returned the branch name in parentheses:

```
~/Work/moiseevigor.github.io $ echo $(__git_ps1);
(master)
```

An empty result outside a Git working folder is normal. If Bash reports the helper is missing, it must load the script that defines it. The example uses the helper path from that Ubuntu installation; check that it exists before using it.


```
source /etc/bash_completion.d/git

if [ "$color_prompt" = yes ]; then
    PS1='${debian_chroot:+($debian_chroot)}\[\033[01;32m\]\u@\h\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]$(__git_ps1)\$ '
else
    PS1='${debian_chroot:+($debian_chroot)}\u@\h:\w$(__git_ps1)\$ '
fi
```

With the helper loaded, the prompt shows the working folder followed by the branch:

```
:~/moiseevigor.github.io (master)$ 
```

Happy branching!