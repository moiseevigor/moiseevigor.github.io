---
layout: distill
title: "Proof Atlas: How many admissions decisions reverse a comparison?"
subtitle: >
  A worked example tracing two different questions about the same 4,526 records to their arithmetic and Lean proofs.
date: 2026-12-24 12:00:00 +0100
categories: [mathematics]
tags: [lean, formal-verification, proof-visualization, statistics]
series: proof-atlas
series_title: "Proof Atlas"
series_part: 2
permalink: /mathematics/2026/12/24/proof-atlas-article-evidence/
published: true
image: /public/img/posts/proof-atlas-1.svg
result: '260 pooled · 9 with a common department mix'
comments: false
description: >
  Two exact sensitivity bounds for Berkeley admissions illustrate how to trace an article claim to the data, the choice of weights and a Lean proof.
---

<div class="l-body" markdown="1">

It takes **260** changed decisions to reverse the pooled admission rates in the six departments of the [Berkeley admissions table](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/UCBAdmissions.html). Give both groups the same mix of departments and the ordering already runs the other way. It takes **nine** changes to reverse that comparison.

A change switches a single applicant between admitted and rejected. The department and sex recorded for each applicant stay fixed. A reversal requires a strict inequality. These are sensitivity calculations on the published counts. They tell us neither why an admission decision was taken nor whether any record was wrong.

## Why 259 changes fall short

The pooled rates are 1,198/2,691 for men and 557/1,835 for women. Cross multiplication gives a gap of

$$
1198\cdot1835-557\cdot2691=699443.
$$

Admitting one previously rejected woman closes the gap by 2,691. Reversing one man's admission closes it by 1,835. Any other switch increases the gap. Even the best 259 changes leave a gap of 2,474. Department C alone has 391 rejected women, so 260 switches of the first kind are possible. They put the comparison 217 units on the other side of zero.

There are two claims here. A particular set of 260 changes works. Every set of fewer than 260 changes fails. A reader who follows only the example has seen half the proof.

## Why nine suffice with common weights

Let each department's weight be its share of all 4,526 applications. Within each group, multiply each departmental admission rate by that common weight and sum. The resulting rates are about 38.73% for men and 43.00% for women.

Department B has 585 applications, of which 25 were from women. A single change in that small group moves the weighted rate by

$$
\frac{585}{4526}\frac{1}{25}\approx 0.005170.
$$

This is the largest possible change. To check it, divide each of the six department totals by each of its two group sizes and compare the twelve ratios. The largest is 585/25. The unrounded gap is about 8.247 times this maximum step. Eight decisions cannot close it. Of the 25 women in B, 17 were admitted, so reversing nine of those decisions is feasible.

The two arguments have the same structure. Bound the contribution of one switch, then exhibit enough switches at that bound. The weights determine which group supplies the largest step.

## What the reader can check

The [first article](/mathematics/2026/10/11/proof-atlas-research-program/) asked how to connect an article to a compiled proof. Here a useful link must distinguish the construction from the universal bound, even when both belong to the same theorem. In the standalone Proof Atlas edition, open **Article evidence** to compare the table with the calculation. In **Proof term**, follow the separate parts of the conjunction in `reversals4` in `Reversals4.lean`. The finite inequalities can be checked in Lean. The choice of standard population is an editorial decision.

To reproduce the example, install [Proof Atlas 0.128.0](https://github.com/moiseevigor/proof-atlas/releases/tag/v0.128.0) in a Python environment and run the following commands.

~~~sh
proof-atlas init admissions --example reversals
proof-atlas check admissions
proof-atlas serve admissions
~~~

Open the local address printed by the server. The edition contains the input table in `datasets/UCBAdmissions.csv` and the Lean sources in `lean/`. The edition check validates the packaged files and links. Recompiling the Lean sources is a separate check.

The [browser example](https://moiseevigor.github.io/proof-atlas/) isolates the same distinction between assumptions and deduction with two synthetic temperature intervals. Lean derives warming from two bounds. The evidence for those bounds must come from outside the proof.

One test for the [geometric language research program](/projects/proof-atlas/program/) is whether readers can find the argument excluding eight changes and explain why it applies to every permissible switch. The presence of a link alone gives no measure of that ability.

</div>
