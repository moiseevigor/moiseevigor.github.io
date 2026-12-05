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

<figure class="l-middle" id="projective-cut-figure" style="margin-top:1.75rem;margin-bottom:1.75rem;scroll-margin-top:65px">
  <iframe id="projective-cut-interactive" title="Interactive Figure 1: one slider controls the two routes and both distances" src="/public/research/se2-projective-cut/one-shot-three-events.html?v=synchronized#embed" loading="lazy" style="display:block;width:100%;height:590px;border:0;border-radius:12px"></iframe>
  <figcaption style="margin-top:.65rem"><strong>Figure 1.</strong> The slider moves the target, both shortest routes, and both distance markers together. Blue goes to the shot’s heading; orange goes to the opposite heading at the same position. Their smaller cost is the distance to the unoriented line. After the oriented cut, the dashed route in panel A is the continued original shot, not the blue minimizing route. At a cut, the chosen shortest route can change without changing the selected view.
  <a href="/public/research/se2-projective-cut/one-shot-three-events.html">Open the interactive figure in its own tab</a> · <a href="/public/img/posts/one-shot-three-events.svg">Timeline (SVG)</a> · <a href="/public/research/se2-projective-cut/first-tie-two-paths.svg">Two paths at the tie (SVG)</a>.</figcaption>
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

## Conjectures and computed tests
{: #conjectures-to-test}

The plots below use the unit-weight reversible models, with no roll in three dimensions. You can also [open the interactive companion](/public/research/se2-projective-cut/experiments/four-cut-locus-experiments.html) or [download the numerical samples](/public/research/se2-projective-cut/experiments/conjecture-samples.txt).

### C1. A smooth first planar tie can be cubic

**The original conjecture is false.** I conjectured that every smooth first tie strictly before the oriented cut was a sharp crossing. The two planar arcs below start from opposite arrows at the same position, arrive at the very same lifted state, and have identical terminal driving and turning controls. The signed distance gap still changes sign, but it does so cubically. Figure 1 remains an example of a sharp crossing.

<figure id="conjecture-figure-1" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c1-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Mirror-image minimizing paths from opposite initial arrows to the same target">
    <img src="/public/research/se2-projective-cut/experiments/c1-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Computed distance gap and its cubic approximation cross with zero slope">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 2.</strong> The blue and orange arcs are the two minimizing arrivals. In the gap plot, solid blue is the computed distance difference and dashed orange is the cubic prediction.</figcaption>
</figure>

Here is how to obtain the flat crossing without fitting a curve to the plot. Run the paths backwards from an upward arrow with spatial momentum $(b,1)$, where $0<b<1$. During a quarter-turn towards the left, write $u(\beta)=\cos\beta-b\sin\beta$ for the signed forward speed. The horizontal displacement is

$$
 X(b)=-\int_0^{\pi/2}
 \frac{u(\beta)\sin\beta}{\sqrt{1-u(\beta)^2}}\,d\beta .
$$

This is strictly increasing in $b$, with $X(0)=-1$ and $X(1)>0$ (pair $\beta$ with $\pi/2-\beta$). At the unique zero $b\approx0.6776722$, reflection gives the second arc. Reversing the paths gives the two arrivals in the figure. Their duration $T$ is less than $2kK(k)$ in the [elliptic parametrization](https://arxiv.org/abs/0807.4731), with $k=(1+b^2)^{-1/2}$, so both are strictly before their [oriented cut](https://www.numdam.org/item/COCV_2010__16_4_1018_0/) and their distances are smooth at the tie.

In a common oriented lift, the derivative of the gap is minus half the squared difference of the two unit control vectors. Here those vectors agree at $T$ but their first derivatives differ by $2b$ in the angular component. Thus the leading term of the gap is $-(2b^2/3)(t-T)^3$. Since the gap is positive just before $T$ and is nonincreasing while the original shot minimizes, this is its first tie. **The next question is which initial shots give a cubic tie.**

### C2. The first planar collision with the old cut locus has a unique analytic threshold

**Still open as stated.** On the opposite-arrow Maxwell set, minimize the common arrival distance over endpoints that are also on an oriented cut locus of either lift. The conjecture is that, up to planar symmetries, the minimizing collision is isolated and is characterized by a unique admissible elliptic root on the rotating cut–conjugate branch.

<figure id="conjecture-figure-2" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c2-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Spatial endpoints of the rotating cut–conjugate branch">
    <img src="/public/research/se2-projective-cut/experiments/c2-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Opposite-arrow distance minus oriented cut radius crosses zero at about 2.96044">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 3.</strong> The purple marker identifies the computed contact on the rotating branch.</figcaption>
</figure>

The scan finds a root at $k\approx0.5011754$, radius $R\approx2.96044$, on that branch. The other arrow is reached strictly before its own oriented cut. [Bekkers et al., Proposition 3](https://arxiv.org/abs/1704.04192) report four symmetry-related conjugate contacts near $17\pi/18$. The scan checks one branch; it does not exclude an earlier collision elsewhere.

### C3. The first spatial opposite-arrow section is a sphere

**Still open.** In $\mathbb R^3\times\mathbb{RP}^2$, fix the initial arrow and restrict the final line to a chosen turning plane through it, near the perpendicular line. For each common distance $R$ just above $\pi/2$, the conjecture is that the nearby opposite-arrow tie section is an embedded topological $S^2$, with one point for each displacement ray from the source.

<figure id="conjecture-figure-3" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c3-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Schematic of the two displacement rays in and perpendicular to the turning plane">
    <img src="/public/research/se2-projective-cut/experiments/c3-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="On log axes the in-plane excess grows quadratically while the transverse bounds grow approximately linearly">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 4.</strong> The blue line is the in-plane distance excess. The orange band brackets the transverse distance excess; the upper curve is the cost of a feasible path.</figcaption>
</figure>

Both rays in the diagram give exact two-arrow ties by reflection. The in-plane excess distance is quadratic to leading order, whereas the transverse excess is bounded above and below by positive multiples of the displacement near zero. The blue curve gives computed distances. The shaded band uses an analytic lower bound and feasible path costs above it. These are two slices, not a reconstruction of the sphere.

### C4. The first simple spatial cusp precedes the first conjugate point

**Still open.** For a genuinely nonplanar shot in $\mathbb R^3\times S^2$ that starts with positive forward speed and reaches a finite, simple first zero of that speed, the conjecture is that the endpoint map in Hamiltonian time has full rank up to and including that zero.

<figure id="conjecture-figure-4" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c4-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Signed forward speed passes through zero at time 0.8323515">
    <img src="/public/research/se2-projective-cut/experiments/c4-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="The smallest singular value remains positive at the first spatial cusp">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 5.</strong> The purple line on both plots marks the cusp. The positive singular value there shows full rank for this shot.</figcaption>
</figure>

For the computed shot, the cusp is at $t\approx0.8323515$ and the smallest singular value of the five-dimensional endpoint derivative there is about $0.011377$ in the stated input units. An independent finite-difference calculation agrees with the integrated derivative. This checks one shot at the cusp itself, where spatial arclength ceases to be a regular parameter. [Duits et al., §5.1](https://arxiv.org/html/1305.6061#S5.SS1) give numerical evidence on the forward branch.

## Reproducing Figure 1

This is a rotating $C_2$ shot with elliptic modulus $k=0.86$ and initial phase $\psi=-0.55K(k)$, in the normalization above. The oriented cut uses [Sachkov’s cut-time formula](https://www.numdam.org/item/COCV_2010__16_4_1018_0/). To plot the two distances, I inverted the planar exponential map at each target lift, retaining a branch only if its length was at or before **its own** oriented cut. The largest numerical endpoint residual in the plotted samples was less than $8\times10^{-12}$. I located the conjugate point in the [first conjugate bracket](/projects/proof-atlas/article/) and checked the rank loss by independently integrating the linearized Hamiltonian equations. The curves between samples are interpolated.

[Download the numerical samples (CSV)](/public/research/se2-projective-cut/one-shot-data.csv) · [Event data and competing branches](/public/research/se2-projective-cut/event-witnesses.txt).

</div>


