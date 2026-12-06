---
layout: post
title:  "Block denial-of-service attacks on Wordpress and Joomla with Fail2Ban in ISPConfig"
description: "Block denial-of-service attacks on Wordpress and Joomla with Fail2Ban in ISPConfig"
date:   2015-01-22 18:05:45
categories:
- software
tags:
- wordpress
- joomla
- ispconfig
- fail2ban
- denial-of-service
- linux
- ubuntu
- apache
comments: true
---

Repeated login requests can keep a site’s database busy enough that legitimate readers cannot get through. The goal in this 2015 ISPConfig example is to detect bursts in Apache’s access log and block the repeated source temporarily. Fail2ban watches the log and tells the firewall when a configured threshold is reached.

Are you tired of seeing these lines in the Apache log?

```bash
cat /var/log/apache2/other_vhosts_access.log | grep "wp-login.php"

example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:14 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:14 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:14 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:14 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:15 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:15 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:15 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:15 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
example.com:80 95.211.131.148 - - [20/Jan/2015:12:40:15 +0100] "POST /wp-login.php HTTP/1.0" 200 211 "-" "-"
```

The entries show repeated requests to the WordPress login endpoint from one address. They do not prove that the logins failed or that every request from that address is hostile. The rule below counts requests to particular login-related URLs; test it against ordinary traffic before using it.

## STEP 1: Fail2ban installation

Install [`Fail2ban`](https://www.fail2ban.org):

 - On Ubuntu: [How To Install and Use Fail2ban on Ubuntu 14.04](https://www.digitalocean.com/community/tutorials/how-to-install-and-use-fail2ban-on-ubuntu-14-04)
 - On Debian: [How To Protect SSH with fail2ban on Debian 7](https://www.digitalocean.com/community/tutorials/how-to-protect-ssh-with-fail2ban-on-debian-7)
 - On CentOS and Redhat: [How To Protect SSH with fail2ban on CentOS 6](https://www.digitalocean.com/community/tutorials/how-to-protect-ssh-with-fail2ban-on-centos-6)

## STEP 2: Fail2ban jail configuration

A Fail2ban jail pairs a log filter with an action. In this example, ten matching requests within 600 seconds trigger a one-week block. That can affect legitimate visitors who share an address, so review the threshold and duration for your traffic.

```bash
sudo vim /etc/fail2ban/jail.conf
```

add the following to the end of the file

```bash
[framework-ddos]
enabled = true
port = 80,443
protocol = tcp
filter = framework-ddos
logpath = /var/log/apache2/other_vhosts_access.log
maxretry = 10
# findtime: 10 mins
findtime = 600
# bantime: 1 week
bantime  = 604800
```

The default installation of [ISPConfig](https://www.ispconfig.org) writes into the log file located in `/var/log/apache2/other_vhosts_access.log` in the following format

```bash
example.com:80 95.211.131.148 - - [22/Jan/2015:17:10:52 +0100] "GET /wp-login.php HTTP/1.1" 200 22457 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +https://www.google.com/bot.html)"
```

The filter tells Fail2ban which log entries to count. The examples assume this particular Apache log format:

```bash
vim /etc/fail2ban/filter.d/framework-ddos.conf 
```

The following regular expressions are patterns that match the specified URLs and capture the source address:

```bash
[Definition]
failregex = .*:(80|443) <HOST> .*(GET|POST) .*/xmlrpc.php
            .*:(80|443) <HOST> .*(GET|POST) .*/wp-login.php
            .*:(80|443) <HOST> .*(GET|POST) /administrator/index.php HTTP
```

Restart `Fail2ban` 

```bash
sudo /etc/init.d/fail2ban restart
```

## STEP 3: Testing and monitoring

Start monitoring the log file 

```bash
sudo tail -f /var/log/fail2ban.log 
```

When the first matching block is applied, the log should contain an entry like this:

```bash
2015-01-20 12:40:35,205 fail2ban.actions: WARNING [framework-ddos] Ban 95.211.131.148
```

Check the firewall list managed by `iptables`. Here `DROP` confirms that the address matched by the jail is blocked.

```bash
Chain fail2ban-framework-ddos (1 references)
target     prot opt source               destination         
DROP       all  --  95.211.131.148       0.0.0.0/0           
```

The firewall entry verifies the block, not that the site can withstand every denial-of-service attack.

