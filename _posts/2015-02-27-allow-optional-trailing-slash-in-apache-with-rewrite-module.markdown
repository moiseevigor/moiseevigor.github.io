---
layout: post
title:  "Allow optional trailing slash in Apache with Rewrite module"
description: "Allow optional trailing slash when using optional parameter in Apache using Rewrite module"
date:   2015-02-27 19:05:45
categories:
- software
tags:
- apache
- linux
- ubuntu
comments: true
---

A page should have one preferred address even if a reader types a trailing slash. This example uses Apache’s [`mod_rewrite`](https://httpd.apache.org/docs/current/mod/mod_rewrite.html), which matches incoming addresses against rules, to redirect the slash version to the version without it. Apply this only to paths where the slash is truly optional; directory URLs may need it. Start by checking that the module is enabled.


```bash
# a2enmod rewrite
Module rewrite already enabled
```

If it was not, then reload configuration 

```bash
# service apache2 reload
 * Reloading web server config apache2                      [OK]
```


`VirtualHost` is the configuration for one site on the server. Its `AllowOverride` setting determines which settings a directory’s `.htaccess` file may override. The example uses an older Apache access-control syntax:

```bash
<VirtualHost *:80>

...

<Directory /var/www/example.com/htdocs>
        Options FollowSymLinks
        AllowOverride All
        Order allow,deny
        Allow from all
</Directory>

....

</VirtualHost>
```


The rules belong in the site directory’s `.htaccess` file (here, `/var/www/example.com/htdocs`). The two conditions keep HTTP and HTTPS separate; both send a 301 permanent redirect to the version without the trailing slash.

```bash
RewriteEngine On

# remove trailing slash
RewriteCond %{HTTPS} off
RewriteRule ^(.+[^/])/$ http://%{HTTP_HOST}/$1 [R=301,L]
RewriteCond %{HTTPS} on
RewriteRule ^(.+[^/])/$ https://%{HTTP_HOST}/$1 [R=301,L]
```


Check a supported address both with and without the slash. Only the slash version should redirect, and both should end up at the same page.
