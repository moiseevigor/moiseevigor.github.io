---
layout: post
title:  "An opinionated take-away from JSConf 2017, Verona"
description: "Opinionated take-away from JSConf 2017, Verona"
date:   2017-05-16 10:05:45
categories:
- software
tags:
- javascript
- react
- nodejs
comments: true
---

I left [JSConf 2017 in Verona](https://2017.jsday.it/) with a question: what helps a team move quickly with JavaScript at the start, and what gets harder once more teams depend on that code? These notes, slides, and tweets record the examples that stuck with me. They describe the systems discussed in 2017.

<blockquote class="twitter-tweet" data-lang="en" data-width="720"><p lang="en" dir="ltr">We want to thank all the <a href="https://twitter.com/hashtag/jsDay?src=hash">#jsDay</a> 2017 speakers! You are awesome!! <a href="https://t.co/uEn4NAdOya">pic.twitter.com/uEn4NAdOya</a></p>&mdash; JS Italian Conf (jsconfit) <a href="https://twitter.com/jsconfit/status/862983424746934272">May 12, 2017</a></blockquote>
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>



## Uber with Dustin Whittle

[Dustin Whittle](https://twitter.com/dustinwhittle) described how Uber built and changed its software as the number of users and developers grew.

<blockquote class="twitter-tweet" data-lang="en"><p lang="en" dir="ltr">How <a href="https://twitter.com/hashtag/uber?src=hash">#uber</a> tech stack changed over the years! <a href="https://twitter.com/jsconfit">@jsconfit</a> <a href="https://twitter.com/hashtag/jsday?src=hash">#jsday</a> <a href="https://t.co/H5byJGxMxh">pic.twitter.com/H5byJGxMxh</a></p>&mdash; Luciano Mammino (loige) <a href="https://twitter.com/loige/status/862578481816903680">May 11, 2017</a></blockquote>
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>

One trade-off from the talk: JavaScript let the team get new ideas into production quickly, but the language alone did not catch every mistake at a service boundary.

<blockquote class="twitter-tweet" data-lang="en"><p lang="en" dir="ltr">Lessons learned building at scale with JS at <a href="https://twitter.com/UberEng">UberEng</a>.<br>&quot;Enables you to move fast, but allows for sloppy code.&quot; <a href="https://twitter.com/hashtag/jsday?src=hash">#jsday</a> <a href="https://t.co/OiqkGbJxpE">pic.twitter.com/OiqkGbJxpE</a></p>&mdash; Phil @ Codemotion (@philnash) <a href="https://twitter.com/philnash/status/862582052083945473">May 11, 2017</a></blockquote>
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>

- For services with tight response-time requirements, look at the 99th percentile as well as the average. That percentile is the time within which 99 out of 100 requests finish; it helps expose slow requests that the average can hide.
- Early experiments were quick, but coordinating changes got harder as the team grew. Smaller independently run services, or **microservices**, have to agree on what each sends and receives. Static typing, which checks the expected kinds of values before the program runs, can catch some of those disagreements earlier.
- In the 2017 talk, Uber's use of **universal JavaScript** meant using JavaScript across browser and server code. [React](/tag/react) handled the user interface and Express handled web requests on the server.

<blockquote class="twitter-tweet" data-lang="en"><p lang="en" dir="ltr"><a href="https://twitter.com/hashtag/Uber?src=hash">#Uber</a> uses <a href="https://twitter.com/hashtag/universal?src=hash">#universal</a> <a href="https://twitter.com/hashtag/javascript?src=hash">#javascript</a> with <a href="https://twitter.com/hashtag/react?src=hash">#react</a> and <a href="https://twitter.com/hashtag/express?src=hash">#express</a> 😮 <a href="https://twitter.com/hashtag/jsday?src=hash">#jsday</a> at <a href="https://twitter.com/jsconfit">jsconfit</a> <a href="https://t.co/dff6MakvWg">pic.twitter.com/dff6MakvWg</a></p>&mdash; Luciano Mammino (loige) <a href="https://twitter.com/loige/status/862584479721938944">May 11, 2017</a></blockquote>
<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>

The full slides give the platform history behind those trade-offs: 

<script async class="speakerdeck-embed" data-id="a097f66bb8c74a3a8da129896f1940cd" data-ratio="1.77777777777778" src="https://speakerdeck.com/assets/embed.js"></script>



