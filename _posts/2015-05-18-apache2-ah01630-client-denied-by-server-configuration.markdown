---
layout: post
title:  "Apache2: AH01630: client denied by server configuration"
description: "Error on Apache 2.4 start: AH01630: client denied by server configuration"
date:   2015-05-18 18:05:45
categories:
- software
tags:
- apache
- ubuntu
- linux
comments: true
---

After an Apache 2.2-to-2.4 upgrade, a site can start correctly and still deny requests to its document directory. This example checks the access rules for a site that is meant to be public. [Apache’s upgrade guide](https://httpd.apache.org/docs/2.4/upgrading.html#access) explains the changed syntax. A `<VirtualHost>` block identifies the site; a `<Directory>` block applies rules to a filesystem directory.

The example below uses the Apache 2.2 access rules:

```bash
<VirtualHost *:80>

    ...

    <Directory "/var/www/html/example.com/public">
        Options MultiViews FollowSymLinks
        AllowOverride all
        Order allow,deny
        Allow from all
    </Directory>

    ...

</VirtualHost>
```

The lines to compare are the rules allowing everyone to read that directory:

```bash
Order allow,deny
Allow from all
```

For this public directory only, the Apache 2.4 equivalent is:

```bash
Require all granted
```

Here is the site configuration with the new rule. Do not copy the open rule to directories that were meant to be restricted, and check other access rules if the error persists.

```bash
<VirtualHost *:80>
    ServerName  www.example.com
    ServerAlias example.com

    DirectoryIndex index.html index.php index.htm
    DocumentRoot /var/www/html/example.com/public

    <Directory "/var/www/html/example.com/public">
        Options MultiViews FollowSymLinks
        AllowOverride all
        Require all granted
    </Directory>

    # Logfiles
    ErrorLog  /var/log/apache2/example.com/error.log
    CustomLog /var/log/apache2/example.com/access.log combined
</VirtualHost>
```



