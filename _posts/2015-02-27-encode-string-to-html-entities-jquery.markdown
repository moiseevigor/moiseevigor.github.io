---
layout: post
title:  "Encode string to HTML entities via jQuery"
description: "How to encode a string that may contain HTML into HTML entities with jQuery"
date:   2015-02-27 18:05:45
categories:
- programming
tags:
- jquery
- html
- javascript
comments: true
---

If you want text like `<div>` to appear literally on a page, the browser must not read it as markup. This example uses jQuery to write the string as text, then read the element’s HTML. The result uses character references such as `&lt;` to represent a literal less-than sign rather than an opening tag.

```javascript
jQuery('<div />').text('Some text with <div>html</div>').html()
```

The returned string contains these references:

```javascript
"Some text with &lt;div&gt;html&lt;/div&gt;"
```

To decode the trusted example, read it as markup and then ask for the element’s text. The reverse operation is not a way to sanitize untrusted HTML.

```javascript
jQuery('<div />').html('Some text with &lt;div&gt;html&lt;/div&gt;').text()
```

produces

```javascript
"Some text with <div>html</div>"
```

The two [jQuery](/tag/jquery) methods do different jobs: `.text()` works with displayed text; `.html()` works with markup.
