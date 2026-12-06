---
layout: post
title:  "Encoding hell, grep and iconv salvage!"
description: "How to extract records from a dump when the database encoding is different from the one set on the connection"
date:   2014-12-16 18:05:45
categories:
- programming
tags:
- mysql
- database
- encoding
- unicode
- ubuntu
- linux
comments: true
---

A database export can contain text whose bytes do not match the character encoding, the rules that turn bytes into letters, listed in the database settings. A mismatched client and MySQL connection can hide that problem until migration. The aim is to identify how the export actually represents text before converting it, so characters survive the move. Keep the original export untouched and work on a copy. 

A dump is a file containing an export of the database. Start by using `grep` to highlight bytes outside ASCII, the basic 7-bit character set. High bytes are a clue, not proof that the file is damaged or that it uses a particular encoding. 

```bash
grep --color='auto' -P "[\x80-\xFF]" FILENAME
```

If a sample confirms the export is Latin-1, `iconv` can read those bytes as Latin-1 and write UTF-8. Do not apply a single conversion to a file with mixed encodings without checking individual records.

```bash
iconv --verbose -f LATIN1 -t UTF8//TRANSLIT FILENAME_latin1 > FILENAME_utf8
```

If you get the following message

```bash
iconv: illegal input sequence at position <NUMBER>
```

the source bytes did not match the assumed encoding. The position is a byte offset; the original Vim example uses `:goto` to inspect that area. Check the intended character before editing.

```bash
:goto <NUMBER>
```

Taking into account that you're working with a `UTF8` locale session in terminal

```bash
user@host:~$ locale 
LANG=en_US.UTF-8
LANGUAGE=en_US:
LC_CTYPE="en_US.UTF-8"
```

Before importing into UTF-8 fields, inspect representative records with accented characters and check that the number of rows is correct.

