---
layout: distill
title: "The Same Line, a Different Cut Locus"
subtitle: >
  Follow one planar geodesic through a projective cut, an oriented cut, and a conjugate point.
date: 2026-12-05 19:00:00 +0100
categories: [mathematics]
tags: [SE2, sub-riemannian, geodesics, cut-locus, Maxwell-strata]
series: se2-geodesics
series_title: "Geodesics on SE(2)"
series_part: 2
permalink: /mathematics/2026/12/05/se2-projective-cut-locus/
image: /public/img/posts/one-shot-three-events.svg
math: true
published: true
comments: false
description: >
  When a heading is a line rather than an arrow, a geodesic can lose optimality sooner. One shot shows which event changes and which does not.
---

<div class="l-body" markdown="1">

A car pulls into a parking space. There are two ways to specify where it should finish. You can give it a position and an arrow: face this way. Or you can give it a position and a painted line: face along this line, either way. The car, its steering law, and the cost of driving have not changed. But the answer to *when does this trip stop being shortest?* has.

The figure follows one trip long enough to see three different events. The first is caused by forgetting the arrow. The other two were already there.

</div>

<figure class="l-middle" id="projective-cut-figure" style="margin-top:1.75rem;margin-bottom:1.75rem">
  <iframe id="projective-cut-interactive" title="Interactive Figure 1: one shot, three events" src="/public/research/se2-projective-cut/one-shot-three-events.html#embed" loading="lazy" style="display:block;width:100%;height:780px;border:0;border-radius:12px"></iframe>
  <figcaption style="margin-top:.65rem"><strong>Figure 1.</strong> The top panel follows the spatial trace; the bottom compares the two oriented distances. Use the buttons to jump to each event.
  <a href="/public/research/se2-projective-cut/one-shot-three-events.html">Open the interactive figure in its own tab</a> · <a href="/public/img/posts/one-shot-three-events.svg">Static figure (SVG)</a>.</figcaption>
</figure>
<script>
(function () {
  var frame = document.getElementById('projective-cut-interactive');
  function fit() {
    var content = frame.contentDocument && frame.contentDocument.querySelector('main');
    if (!content) return;
    function resize() {
      frame.style.height = Math.ceil(content.getBoundingClientRect().height + 4) + 'px';
    }
    resize();
    if (window.ResizeObserver) new ResizeObserver(resize).observe(content);
  }
  frame.addEventListener('load', fit);
  fit();
}());
</script>

<div class="l-body" markdown="1">

## One trip, two distances

The car can move forward or backward and turn, but it cannot slide sideways. Its state is a position and heading, $q=(x,y,\theta)$, in $SE(2)$. With the same weight for driving and turning, the motion and its cost are

$$
 \dot x=u\cos\theta,\qquad \dot y=u\sin\theta,\qquad \dot\theta=\omega,\qquad
 L=\int \sqrt{u^2+\omega^2}\,dt.
$$

Start the car at the origin pointing along the positive $x$-axis. Let $q(t)$ be the shot in the figure, run at unit speed, and let $Aq(t)$ be the same position with the heading reversed. The lower panel plots two **shortest distances** from the same start $q_0$:

$$
 F(t)=d(q_0,q(t)),\qquad G(t)=d(q_0,Aq(t)).
$$

The blue curve is $F$; the orange curve is $G$. Neither should be confused with the length $t$ of the shot itself, shown as a dashed line. If you only specify a line, either arrow is acceptable, so your distance is $\min(F,G)$. This is an exact identity: a path in the line space, lifted from the fixed starting arrow, must finish at one of the two arrows. Lifting preserves its length.

## Read the figure from left to right

**1. First opposite-arrow tie, $t\approx1.755$.** Until here the shot minimizes for both the arrow and the line. At the tie, a different path reaches the reversed arrow for the same cost. Just after it, orange is below blue. The car still has a shortest route to its *own* arrow, but that route is no longer shortest to the *line*.

**2. Oriented cut, $t\approx4.947$.** Now a rival can reach the same arrow. The blue curve peels away from the length of the original shot. From here on, continuing that shot is no longer shortest even when you insist on its heading.

**3. First conjugate time, $t\approx6.598$.** Nudge the initial momentum and look at the endpoint at the same time. At this instant one direction of perturbation makes no first-order change in the endpoint. That is a loss of rank of the endpoint map of the original shot. It says nothing about whether that shot still wins; here it has already lost. Forgetting the arrow does not change this rank test, since locally the map from arrows to lines is invertible.

There is one more crossing to notice. At $t\approx5.478$, blue becomes cheaper than orange again. Both distances there are about $4.449$, below the length $5.478$ already traveled by the shot. The preferred arrow switches back; the old route does not become optimal again.

## Why the first crossing counts

The part of the trip between times $s$ and $t$ costs $t-s$. The same is true after reversing every heading: reverse the sign of the driving control, leave the angular control alone, and the cost is unchanged. The triangle inequality then gives

$$
 G(t)-t\ \le\ G(s)-s \qquad (s\le t).
$$

Before the oriented cut, $F(t)=t$. So while the original shot is shortest to its arrow, the orange curve can catch up but cannot fall behind again. For this shot the first tie is a genuine crossing, not a touch; its distance gap has slope about $-1.822$. The later crossing is possible precisely because blue no longer follows the dashed line.

This distinction also tells us what *not* to conjecture. Forgetting the arrow cannot make a minimizing segment of the same shot longer. It can make it strictly shorter, as it does here, but it need not do so on every shot. For instance, before time $\pi/2$ no opposite-arrow tie is possible in this normalization: the two starting arrows are distance $\pi$ apart, so $G(t)\ge\pi-t>t$. Any oriented cut earlier than that is therefore unchanged.

## From the figure to the research question

The planar projective Maxwell strata are not new: [Bekkers, Duits, Mashtakov and Sachkov](https://arxiv.org/abs/1704.04192) describe the competing kinds of ties and plot their constant-distance sections. Figure 1 looks at that geometry from a different angle: instead of holding the distance fixed and drawing a section, it follows a single shot and lets the distance vary.

The next question is how this picture changes in three dimensions. There the tangent can be an arrow on $S^2$ or an unoriented line in $\mathbb{RP}^2$. The same two-lift comparison still works. It tells us what to measure, not what the new Maxwell set looks like: follow a spatial shot, identify when the other lift first catches it, and track the rank of the original endpoint map independently. Only then ask where different pairs of minimizing paths meet.

## Conjectures to test

The figure gives one example, not a classification. Here are four statements I would try to prove or break. Throughout, the controls are reversible, the weights are one, and in three dimensions the state includes the direction but not roll.

**C1. A smooth first tie in the plane is a sharp crossing.** If the opposite arrow catches the original shot strictly before its oriented cut, and both oriented distances are smooth at the tie, then the gap $G-F$ has strictly negative derivative there. The proposed test is simple: compare the terminal unit controls of the two minimizers after putting them in the same oriented lift. The derivative is minus half their squared difference. In Figure 1 it is about $-1.822$; a minimizing pair with identical terminal controls would refute the conjecture. The claim excludes ties on the oriented cut locus, where a distance need not be smooth.

**C2. The first planar collision with the old cut locus has a unique analytic threshold.** On the opposite-arrow Maxwell set, minimize the common arrival distance over endpoints that are also on an oriented cut locus of either lift. I conjecture that, up to planar symmetries, the minimizing collision is isolated and occurs on the rotating cut–conjugate branch. The goal is to characterize that threshold by a unique admissible elliptic root and rule out any earlier collision. [Bekkers et al., Proposition 3](https://arxiv.org/abs/1704.04192) report the four symmetry-related conjugate contacts near $17\pi/18$; the conjecture asks for an analytic characterization, not a new numerical value.

**C3. The first spatial opposite-arrow section is a sphere.** In $\mathbb R^3\times\mathbb{RP}^2$, fix the initial arrow and restrict the final line to a chosen turning plane through it, near the perpendicular line. For each common distance $R$ just above $\pi/2$, I conjecture that the opposite-arrow tie section near the in-place quarter-turn is an embedded topological $S^2$, with one point for each displacement ray from the source. Its radius need not scale the same way in every direction: the expected displacement scale is $\sqrt{R-\pi/2}$ within the turning plane and $R-\pi/2$ perpendicular to it. The question is whether these two regimes join into one section without extra branches.

**C4. The first spatial cusp is not a conjugate point.** For a genuinely nonplanar shot in $\mathbb R^3\times S^2$ that starts with positive forward speed and reaches a finite, simple first zero of that speed, I conjecture that the endpoint map in Hamiltonian time has full rank up to and including that zero. Equivalently, if there is a first conjugate point, it occurs strictly after the spatial cusp. [Duits et al., §5.1](https://arxiv.org/html/1305.6061#S5.SS1) give numerical evidence on the forward branch; the test here includes the endpoint where spatial arclength stops being a regular parameter. This is a rank conjecture, not a claim that the shot stays shortest.

## Reproducing Figure 1

This is a rotating $C_2$ shot with elliptic modulus $k=0.86$ and initial phase $\psi=-0.55K(k)$, in the normalization above. The oriented cut uses [Sachkov’s cut-time formula](https://www.numdam.org/item/COCV_2010__16_4_1018_0/). To plot the two distances, I inverted the planar exponential map at each target lift, retaining a branch only if its length was at or before **its own** oriented cut. The largest numerical endpoint residual in the plotted samples was less than $8\times10^{-12}$. I located the conjugate point in the [first conjugate bracket](/projects/proof-atlas/article/) and checked the rank loss by independently integrating the linearized Hamiltonian equations. The curves between samples are interpolated.

[Download the numerical samples (CSV)](/public/research/se2-projective-cut/one-shot-data.csv) · [Event data and competing branches](/public/research/se2-projective-cut/event-witnesses.txt).

</div>

