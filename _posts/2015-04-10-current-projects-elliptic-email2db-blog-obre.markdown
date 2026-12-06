---
layout: post
title:  "My current projects"
description: "My list of weekend projects: Elliptic functions for Matlab and Octave, Email2DB for PHP, Tech Blog"
date:   2015-04-10 18:05:45
categories:
- programming
tags:
- linux
- ubuntu
- javascript
- php
- database
- matlab
comments: false
---

These are three projects I was working on in April 2015. The common goal was to have tools I could inspect and adapt: numerical routines I could run inside MATLAB, a way to query incoming email, and a public notebook for the experiments.

<style>
a > img {
	display: inline;
}
</style>

## [Elliptic functions for Matlab and Octave]({{ site.url }}/elliptic)

<a aria-label="Star moiseevigor/elliptic on GitHub" data-count-aria-label="# stargazers on GitHub" data-count-api="/repos/moiseevigor/elliptic#stargazers_count" data-count-href="/moiseevigor/elliptic/stargazers" data-style="mega" data-icon="octicon-star" href="https://github.com/moiseevigor/elliptic" class="github-button">Star</a>&nbsp;
<a aria-label="Fork moiseevigor/elliptic on GitHub" data-count-aria-label="# forks on GitHub" data-count-api="/repos/moiseevigor/elliptic#forks_count" data-count-href="/moiseevigor/elliptic/network" data-style="mega" data-icon="octicon-git-branch" href="https://github.com/moiseevigor/elliptic/fork" class="github-button">Fork</a>

These [MATLAB](https://www.mathworks.com/) scripts evaluate three kinds of [elliptic integral](https://en.wikipedia.org/wiki/Elliptic_integral), a family of integrals that includes the one for the arc length of an ellipse. They also provide [Jacobi elliptic functions](https://en.wikipedia.org/wiki/Jacobi%27s_elliptic_functions), related to inverting an elliptic integral, and four [Jacobi theta functions](https://en.wikipedia.org/wiki/Theta_function), a family of series used in elliptic-function formulas. The goal is to run the computations in MATLAB without calling an external package such as Maple, and to keep the numerical code under the user’s control. The scripts take multidimensional arrays; almost all also handle complex numbers.


[![Gitter](https://badges.gitter.im/Join%20Chat.svg)](https://gitter.im/moiseevigor/elliptic?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge)

<hr />

## [Email2DB for PHP]({{ site.url }}/email2db-php)

<a aria-label="Star moiseevigor/email2db-php on GitHub" data-count-aria-label="# stargazers on GitHub" data-count-api="/repos/moiseevigor/email2db-php#stargazers_count" data-count-href="/moiseevigor/email2db-php/stargazers" data-style="mega" data-icon="octicon-star" href="https://github.com/moiseevigor/email2db-php" class="github-button">Star</a>&nbsp;
<a aria-label="Fork moiseevigor/email2db-php on GitHub" data-count-aria-label="# forks on GitHub" data-count-api="/repos/moiseevigor/email2db-php#forks_count" data-count-href="/moiseevigor/email2db-php/network" data-style="mega" data-icon="octicon-git-branch" href="https://github.com/moiseevigor/email2db-php/fork" class="github-button">Fork</a>

Email2DB takes structured information from email and stores it in database tables, where you can query it without rereading messages. The 2015 version supported [MySQL](/tag/mysql), [PostgreSQL](/tag/postgresql) and Microsoft SQL Server. [MongoDB](/tag/mongodb) support was planned at the time.


[![Build Status](https://travis-ci.org/moiseevigor/email2db-php.svg?branch=master)](https://travis-ci.org/moiseevigor/email2db-php)&nbsp;
[![Gitter](https://badges.gitter.im/Join%20Chat.svg)](https://gitter.im/moiseevigor/email2db-php?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge)

<hr />

## [Tech Blog]({{ site.url }}/)

<a aria-label="Star moiseevigor/moiseevigor.github.io on GitHub" data-count-aria-label="# stargazers on GitHub" data-count-api="/repos/moiseevigor/moiseevigor.github.io#stargazers_count" data-count-href="/moiseevigor/moiseevigor.github.io/stargazers" data-style="mega" data-icon="octicon-star" href="https://github.com/moiseevigor/moiseevigor.github.io" class="github-button">Star</a>&nbsp;&nbsp;
<a aria-label="Fork moiseevigor/moiseevigor.github.io on GitHub" data-count-aria-label="# forks on GitHub" data-count-api="/repos/moiseevigor/moiseevigor.github.io#forks_count" data-count-href="/moiseevigor/moiseevigor.github.io/network" data-style="mega" data-icon="octicon-git-branch" href="https://github.com/moiseevigor/moiseevigor.github.io/fork" class="github-button">Fork</a>


I started this public notebook to record experiments with [MySQL](/tag/mysql), [PostgreSQL](/tag/postgresql), [Ceph](/tag/ceph) (storage spread across several machines), and KVM (running virtual machines on Linux). I also use it to share work with Node.js, [PHP](/tag/php), Raspberry Pi and Arduino. Suggestions and corrections are welcome.

[![CircleCI](https://circleci.com/gh/moiseevigor/moiseevigor.github.io/tree/master.svg?style=svg)](https://circleci.com/gh/moiseevigor/moiseevigor.github.io/tree/master)

<script async defer id="github-bjs" src="https://buttons.github.io/buttons.js"></script>
