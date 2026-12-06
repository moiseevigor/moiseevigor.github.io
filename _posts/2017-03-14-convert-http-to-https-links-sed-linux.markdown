---
layout: post
title:  "Convert your sitelinks to https with `sed`"
description: "Convert your sitelinks from http to https with `sed` command on GNU/Linux"
date:   2017-03-14 10:05:45
categories:
- software
tags:
- linux
- unix
comments: true
---

After enabling HTTPS on a site, the browser may still warn that part of the page is insecure. One reason is **mixed content**: the page itself uses an encrypted connection, but an image or script is loaded over plain HTTP. The script may come from a content delivery network (CDN), a service that hosts copies of assets closer to their readers.

This is a concrete use of the [bulk replacement command from the earlier post](https://moiseevigor.github.io/software/2016/05/24/find-and-substitute-string-sed-linux/). `find` supplies the filenames; `sed`, a text editor that processes them without opening an interactive window, rewrites matching text in place.

```bash
find . -type f -print0 | xargs -0 sed -i 's/old_phrase/new_phrase/g'
```

The first command also finds files inside hidden directories, including metadata used by [Subversion](/tag/subversion) or [Git](/tag/git). The [filter below](https://askubuntu.com/a/318211/7484) excludes those paths. Run it only on a copy or a version-controlled set of text files: a blanket substitution also changes plain-text examples and URLs whose servers might not support HTTPS. Check the affected URLs and review the diff before publishing.

```bash
find . -not -path '*/\.*' -type f -print0 | xargs -0 sed -i 's/http:\/\//https:\/\//g'
```

The substitution changes a URL such as

```html
<img src="http://example.com/dot.png">
```

will be converted to

```html
<img src="https://example.com/dot.png">
```

Happy coding!


