---
layout: post
title:  "Find and substitute the string in all files with `sed` command on GNU/Linux"
description: "Small and powerful command to find and substitute the string in all files and directories with `sed` command on GNU/Linux"
date:   2016-05-24 10:05:45
categories:
- software
tags:
- linux
- unix
comments: true
---

To replace the same phrase across a directory tree, use `find` to enumerate files and `sed` (the stream editor) to change their contents. Start in the directory you intend to edit. The command modifies files in place, so try it on a copy or make sure you can review and undo the changes. Limit the search to text files when the directory also contains images or other binary files.

`find -print0` separates filenames with a zero byte, and `xargs -0` reads that separator, so spaces in filenames do not split them. In the `sed` expression, `g` replaces every match on a line rather than only the first. The search pattern is a regular expression, so these placeholders assume plain words without special characters.

```bash
find . -type f -print0 | xargs -0 sed -i 's/old_phrase/new_phrase/g'
```

The first version also finds hidden files. That can include the internal files of version-control tools such as [Subversion](/tag/subversion) and [Git](/tag/git). The [filter](https://askubuntu.com/a/318211/7484) below excludes paths containing a hidden component from the results.

```bash
find . -not -path '*/\.*' -type f -print0 | xargs -0 sed -i 's/old_phrase/new_phrase/g'
```

On macOS, use `sed -i ''`. The two quotes give the BSD version of `sed` an empty backup suffix.

```bash
find . -not -path '*/\.*' -type f -print0 | xargs -0 sed -i '' 's/old_phrase/new_phrase/g'
```

GNU and BSD are two implementations of the same editor with different syntax for this flag. See [https://stackoverflow.com/questions/7573368/in-place-edits-with-sed-on-os-x](https://stackoverflow.com/questions/7573368/in-place-edits-with-sed-on-os-x).

And check out a [beautiful visual explanation of shell commands](https://explainshell.com/explain?cmd=find+.+-not+-path+%27*%2F%5C.*%27+-type+f+-print0+%7C+xargs+-0+sed+-i+%27s%2Fold_phrase%2Fnew_phrase%2Fg%27).


