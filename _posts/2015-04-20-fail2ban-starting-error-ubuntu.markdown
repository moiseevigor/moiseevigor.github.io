---
layout: post
title:  "Fail2Ban starting 200/error on Ubuntu 10.04 or older"
description: "How to avoid the Fail2Ban starting 200/error on Ubuntu 10.04 or older which is caused by the iptables chain name length"
date:   2015-04-20 18:05:45
categories:
- software
tags:
- fail2ban
- ubuntu
- linux
comments: true
---

Fail2ban watches logs and applies firewall rules when a configured pattern repeats. On this older Ubuntu installation, it could start watching a log while failing to create the block rule. This note shows how to recognize that particular failure so a running service is not mistaken for working protection.

If you get this sudden error in the `fail2ban.log`

```bash
2015-04-20 11:13:17,722 fail2ban.jail   : INFO   Jail 'apache-honeypot' started
2015-04-20 11:13:17,739 fail2ban.actions.action: ERROR  iptables -N fail2ban-apache-honeypot
iptables -A fail2ban-apache-honeypot -j RETURN
iptables -I INPUT -p tcp -m multiport --dports apache-honeypot -j fail2ban-apache-honeypot returned 200
```

the error can come from the name of the firewall chain, a named group of rules in `iptables`. My setup failed at this name length: [Fail2Ban](/tag/fail2ban) added the nine-character `fail2ban-` prefix to the action name. Shortening that name fixed the failure in the example. 

In the historical configuration the jail, a group that links a filter to an action, keeps its old name. Only the name passed to the firewall action changes:

```bash
$ cat /etc/fail2ban/jail.conf

[apache-honeypot]
enabled  = true
filter   = apache-honeypot
action   = iptables-allports[name=HONEY, protocol=all]
logpath  = /var/log/asterisk/full
maxretry = 3
bantime  = 600
```

This was observed with [Fail2Ban](/tag/fail2ban) 0.8 or earlier. When diagnosing a similar error, verify that the firewall chain was actually created; a “Jail started” message alone is not enough.
