---
layout: post
title:  "The rmagick gem trouble on Linux"
description: "How to solve installation problems with the rmagick gem on Ruby"
date:   2015-02-17 18:05:45
categories:
- programming
tags:
- ruby
- imagemagick
- ubuntu
- linux
comments: true
---

The [RMagick gem](https://rubygems.org/gems/rmagick), a packaged Ruby library, lets Ruby use ImageMagick’s image-processing code. This note explains one build failure from an older Ubuntu setup: Ruby found the gem, but the part that links to ImageMagick could not find `Magick-config`.

```bash
$ sudo gem install rmagick
Building native extensions.  This could take a while...
ERROR:  Error installing rmagick:
    ERROR: Failed to build gem native extension.
Can't install RMagick 2.13.4. Can't find Magick-config
```

The missing helper pointed to ImageMagick’s development package, which contains files needed to build against the library. On the Ubuntu system used here, the following package supplied those files. The exact package and helper name can vary by version.

```bash
$ sudo apt-get install libmagick++-dev
```

Then the same gem installation succeeded: 

```bash
$ sudo gem install rmagick
Building native extensions.  This could take a while...
Please report any bugs. See https://github.com/gemhome/rmagick/compare/RMagick_2-13-2...master and https://github.com/rmagick/rmagick/issues/18
Successfully installed rmagick-2.13.4
Parsing documentation for rmagick-2.13.4
Installing ri documentation for rmagick-2.13.4
Done installing documentation for rmagick after 7 seconds
1 gem installed
```

These listings show the installed ImageMagick system package and the RMagick package visible to Ruby:

```bash
$ dpkg -l | grep imagemagick
ii  imagemagick          8:6.7.7.10+dfsg-4ubuntu1   amd64        image manipulation programs
ii  imagemagick-common   8:6.7.7.10+dfsg-4ubuntu1   all          image manipulation programs -- infrastructure

$ gem list | grep rmagick
rmagick (2.13.4)

```
