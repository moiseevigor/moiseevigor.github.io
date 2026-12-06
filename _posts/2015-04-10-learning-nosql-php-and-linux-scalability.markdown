---
layout: page
title: Learning NoSQL, PHP and Linux
header: Categories
permalink: /learning-nosql-php-linux/
group: learning-nosql-php-linux
categories:
- programming
tags:
- linux
- ubuntu
- apache
- mongodb
- mysql
- php
comments: false
---

The goal of these lessons is to build a small web service and understand what happens between a browser request and the stored data. Start with [Linux](/tag/linux) and the [Apache](/tag/apache) web server, keep a history of the code with Git, then compare how different [databases](/tag/database) fit a [PHP](/tag/php) application. These exercises use a 2015-era stack. The named releases, commands and service links document that setup rather than a current deployment guide.

# Part 1:  Linux, Web server and Database 

<iframe src="//slides.com/igormoiseev/linux-database/embed" width="700" height="520" scrolling="no" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>


## Configuring Linux

Now we'll see how to set up the development environment. First download Linux (e.g. Linux Mint [www.linuxmint.com/download.php](https://www.linuxmint.com/download.php)) and install it on a pen drive following this tutorial [www.ubuntu.com/download/desktop/create-a-usb-stick-on-windows](https://www.ubuntu.com/download/desktop/create-a-usb-stick-on-windows). 

You may wish to install it as the second OS on your PC, see the manual [www.everydaylinuxuser.com/2014/07/how-to-install-linux-mint-alongside.html](https://www.everydaylinuxuser.com/2014/07/how-to-install-linux-mint-alongside.html).


When Linux is up and running, 

![Linux Mint](/public/images/learning-nosql-php-linux-01.png)

the original exercise refreshes the package lists and updates the installed system


```bash
$ sudo apt-get update; sudo apt-get dselect-upgrade
```

and reboot. 

## Starting with the shell


What is "the shell" and why bother? The shell is a program that takes your commands from the keyboard and gives them to the operating system to perform. Nowadays, we have graphical user interfaces (GUIs) in addition to command line interfaces (CLIs) such as the shell. To open one simply click "Menu" and type "terminal"

![Terminal in Linux Mint](/public/images/learning-nosql-php-linux-02.png)


The shell is useful on servers that run without a graphical interface, a configuration often called “headless.” The chart below is historical; the practical point is that the shell gives you the same way to manage these machines locally or remotely.

![Historical chart of server operating systems](/public/images/learning-nosql-php-linux-03.svg)

So as we've seen before, a simple command like this one

```bash
$ sudo apt-get update; sudo apt-get dselect-upgrade
```

updates installed software. To install the Apache web server instead, use:

```bash
$ sudo apt-get install apache2
```


## Package managing `apt-get`

APT is the Advanced Packaging Tool. It installs and updates software distributed as packages and can fetch dependencies, the other packages a program needs to run.

### Commands

Installation commands

```bash
$ sudo apt-get install <package name>
```

Maintenance commands

Refresh the local descriptions of available packages. This step does not install updates.

```bash
apt-get update
```

Upgrade all installed packages

```bash
apt-get upgrade
```

Apply the package selections recorded by the older `dselect` tool. Unlike a simple upgrade, this historical command can install or remove packages to satisfy those selections.

```bash
apt-get dselect-upgrade
```

Remove a package

```bash
apt-get remove <package_name>
```

Search for an available package

```bash
apt-cache search <search_term>
```


Search for an installed package

```bash
dpkg -l *<search_term>*
```


## `GIT`

[Git](/tag/git) records the history of the project. Each developer can work from a local copy of that history, and a branch lets them develop one line of changes without overwriting another.
Git was initially designed and developed by Linus Torvalds for [Linux](/tag/linux) kernel development in 2005, and has since become the most widely adopted version control system for software development.

```bash
$ sudo apt-get install git-core
```

## Github

[GitHub](/tag/github) hosts Git repositories so people can share their code and its revision history.

### GitHub for Mac And Windows

GitHub offers very handy utilities for Mac and Windows that enable managing repositories via a graphical interface. 

 - GitHub for Mac: https://mac.github.com/
 - GitHub for Windows: https://windows.github.com/

 ![GitHub for Mac](/public/images/learning-nosql-php-linux-04.png)


## Editors and IDE

A text editor is enough to write the examples. An integrated development environment (IDE) adds project navigation and tools such as a debugger in one application.

### Sublime Text

[Sublime Text](https://www.sublimetext.com/) is a sophisticated text editor for code, markup and prose. You'll love the slick user interface, extraordinary features and amazing performance.

![Sublime Text](/public/images/learning-nosql-php-linux-05.png)

### NetBeans IDE

[NetBeans](https://netbeans.org/features/php/) provides full IDE functionality and is a typical choice for [PHP](/tag/php) web development.

![NetBeans IDE](/public/images/learning-nosql-php-linux-06.png)


## Exercises 

### Exercise 1
Please install Apache web server and create "Hello world" page.

### Exercise 2
Install GIT. Register an account on GitHub and install the Git GUI.

### Exercise 4
Please install MySQL server, MySQL PHPMyAdmin and MySQL Workbench. Create a test database.

### Exercise 5
Clone repository https://github.com/ccoenraets/wine-cellar-php and configure Apache and MySQL to run the application.

#### Hints

 - Create new Droplet Ubuntu 14.04 x64 on [DigitalOcean](https://digitalocean.com)
 - install apache2 and mysql: [digitalocean.com/community/tutorials/how-to-install-linux-apache-mysql-php-lamp-stack-on-ubuntu-14-04](https://www.digitalocean.com/community/tutorials/how-to-install-linux-apache-mysql-php-lamp-stack-on-ubuntu-14-04)
 - enable `rewrite` module with

```bash
$ sudo a2enmod rewrite
```

 - permit path rewrite 

```bash
$ sudo nano /etc/apache2/sites-enabled/000-default.conf

<VirtualHost *:80>

...

    <Directory /var/www/html>
            Options FollowSymLinks
            AllowOverride All
            Order allow,deny
            Allow from all
    </Directory>

...

</VirtualHost>
```

 - clone repository into cellar folder 

```bash
/var/www/html$ sudo git clone https://github.com/ccoenraets/wine-cellar-php.git cellar
```

### Exercise 6 (advanced, requires knowledge of basics of NodeJS and NPM)
Install Ghost Blogging platform https://github.com/TryGhost/Ghost and create one post

#### Hints

 - Installation for all platforms https://support.ghost.org/installation/
 - Or alternatively, configure with DigitalOcean (create new Droplet Ubuntu 12.04.5 x64) [digitalocean.com/community/tutorials/how-to-host-ghost-with-nginx-on-digitalocean](https://www.digitalocean.com/community/tutorials/how-to-host-ghost-with-nginx-on-digitalocean) 


# Part 2:  RESTful Web Services

A web service returns a response to a request from another program or a browser. In a REST-style service, URLs identify resources and standard HTTP methods specify what to do with them. The first exercise below keeps things simple: send a request to one address and check that PHP returns a greeting.

<iframe src="//slides.com/igormoiseev/web-service/embed" width="760" height="520" scrolling="no" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>

## Web Server 

First install the [`Apache`](/tag/apache) web server (we assume Ubuntu 14.04 is installed on the server)

```bash
$ sudo apt-get install apache2
```

Then let's assume the name of the website is `example.com`, so we configure Apache to serve content for this website from the folder 
`/var/www/html/example.com`

```bash
$ sudo nano /etc/apache2/sites-available/example.com.conf
```

A `VirtualHost` block tells Apache which configuration to use for a site name. Its `DocumentRoot` points to the directory whose public files can be served. The example uses an older Apache access-rule syntax:

```bash
<VirtualHost *:80>
    ServerName  www.example.com
    ServerAlias example.com

    DirectoryIndex index.html index.php index.htm
    DocumentRoot /var/www/html/example.com/public

    <Directory "/var/www/html/example.com/public">
        Options MultiViews FollowSymLinks
        AllowOverride all
        Order allow,deny
        Allow from all
    </Directory>

    # Logfiles
    ErrorLog  /var/log/apache2/example.com/error.log
    CustomLog /var/log/apache2/example.com/access.log combined
</VirtualHost>
```

Create the corresponding folders

```bash
$ sudo mkdir -p /var/www/html/example.com/public /var/log/apache2/example.com/
```

and enable the website 

```bash
$ sudo a2ensite 
Your choices are: 000-default default-ssl example.com
Which site(s) do you want to enable (wildcards ok)?
example.com
Enabling site example.com.
To activate the new configuration, you need to run:
  service apache2 reload
```

then reload conf 

```bash
$ sudo service apache2 reload
```


## PHP Composer

To build the service, use [Composer](https://getcomposer.org/) to install the libraries declared by the PHP project. The next command in the original exercise deletes the sample directory so it can be replaced by a fresh copy. Use it only on a disposable directory; it permanently removes its contents.

```bash
$ cd /var/www/html && rm -rf example.com
```

now clone the source code

```bash
/var/www/html$ sudo git clone https://github.com/moiseevigor/learning-nosql-php example.com
```

Switch to the folder of the project

```bash
$ cd example.com 
```

And switch to "Hello world" branch

```bash
$ git checkout -b hello-world origin/hello-world
```

The old exercise installed Composer with the command below. It immediately executes downloaded code with administrator privileges. Treat it as a transcript; review the installer and follow Composer’s installation instructions rather than pasting it on a live server.

```bash
$ sudo curl -sS https://getcomposer.org/installer | sudo php
```

and configure dependencies

```bash
$ sudo ./composer.phar install
```

The latter will create the folder `vendor` in the current folder, which will contain all PHP libraries that our project will depend on.

## PHP Server

To run the application simply switch to `public`

```bash
$ cd public
```

and start PHP’s built-in development server. `localhost` means the same machine; this example is for local testing, not public hosting.

```bash
$ php -S localhost:8080
```

Note, the built-in web server is available only for versions of `PHP` >= 5.4.

Now open the browser on `http://localhost:8080/hello/world` or try it via `telnet`


```bash
$ telnet localhost 8080
Trying 127.0.0.1...
Connected to localhost.
Escape character is '^]'.
GET /hello/world HTTP/1.1
host: localhost

HTTP/1.1 200 OK
Host: localhost
Connection: close
X-Powered-By: PHP/5.5.9-1ubuntu4.6
Content-Type: text/html

Hello, world
```

## Project Learning NoSQL and PHP
Project Learning NoSQL and PHP, https://github.com/moiseevigor/learning-nosql-php, contains a number of branches. 
After the previous step we find ourselves on the `hello-world` branch. 

```bash
/var/www/html/example.com (models)$ git branch
  master
* hello-world
  controllers
  models
```

You need to explore the project in the following order

 - `hello-world`: basic routing, or choosing which code should handle a given URL.
 - `controllers`: move the request-handling code into controllers.
 - `models`: represent stored data in PHP and use Doctrine, an object–relational mapper (ORM), to connect PHP objects to database tables.

 To switch between branches you need to execute

```bash
$ git checkout -b hello-world origin/hello-world
$ git checkout -b controllers origin/controllers
$ git checkout -b models origin/models
```

The original exercise updates the libraries after changing branches so that the local dependencies match the example:

```bash
$ ./composer.phar update
```


# Part 3: Databases NoSQL vs SQL

The slides compare relational databases, which organize data in tables generally queried with SQL, with NoSQL systems, a broad family that includes document stores. Ask what the application needs to read and update before choosing how to store its data.

<iframe src="//slides.com/igormoiseev/nosql-vs-sql/embed" width="760" height="520" scrolling="no" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>
