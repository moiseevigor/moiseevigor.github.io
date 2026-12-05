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

The figure follows **one reference trip**, but it shows **two shortest routes** at each slider setting. The reference trip moves the target position and supplies its heading. From the same fixed start, the blue route aims at that heading and the orange route aims at the opposite heading. The first cut below is caused by forgetting the arrow. The oriented cut and the conjugate point were already there.

</div>

<figure class="l-middle" id="projective-cut-figure" style="margin-top:1.75rem;margin-bottom:1.75rem;scroll-margin-top:65px">
  <iframe id="projective-cut-interactive" title="Interactive Figure 1: one slider controls the two routes and both distances" src="/public/research/se2-projective-cut/one-shot-three-events.html?v=synchronized#embed" loading="lazy" style="display:block;width:100%;height:590px;border:0;border-radius:12px"></iframe>
  <figcaption style="margin-top:.65rem"><strong>Figure 1.</strong> Scrub to move the target, the two routes in A, and the distance markers in B. In A the arrows are headings, not velocities. After the oriented cut, the dashed route in A is the continued original shot. The dashed line in B gives that shot’s length, not another shortest distance.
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

Here is what the four readouts above the plots measure. Each number is a cost for driving **and turning** in the metric above, not the length of the trace you see in the plane.

- **To its arrow (blue), $F(t)$.** The cheapest way from the fixed start to the moving target, facing the way the original shot faces there.
- **To opposite (orange), $G(t)$.** The cheapest way to the same position, facing the other way.
- **To the line (green), $\min(F(t),G(t))$.** Either heading is acceptable. Green must always equal at least one of the other two distances: a path to the line lifts to a path to one of the two arrows with no change in cost.
- **Shot length, $t$.** The cost already traveled along the original shot. We run it at unit speed in this metric, so this length equals the slider time. Blue equals the shot length up to and **including** the oriented cut; after that, blue is shorter.

## Read the numbers at the marked events
{: #read-the-figure-from-left-to-right}

<style>
#four-cost-table table { font-variant-numeric: tabular-nums; }
@media (max-width: 600px) {
  #four-cost-table table { font-size: .79rem; }
  #four-cost-table td, #four-cost-table th { padding: .38rem .34rem; }
}
</style>

<div id="four-cost-table" role="region" aria-label="Four costs at the marked events" markdown="1">

| Event | Arrow | Opposite | Line | Shot |
| :--- | ---: | ---: | ---: | ---: |
| 1 · First tie | 1.75532 | 1.75532 | 1.75532 | 1.75532 |
| 2 · Oriented cut | 4.94677 | 4.00026 | 4.00026 | 4.94677 |
| Later lift switch | 4.44871 | 4.44871 | 4.44871 | 5.47769 |
| 3 · First conjugate time | 4.10606 | 5.02009 | 4.10606 | 6.59773 |

</div>

**At the first tie**, blue takes the lower route in panel A and orange the upper one. They start with the same heading and finish at the same position with opposite headings. Each costs $1.75532$. Because blue is still the original shot, all four numbers agree. Just after the tie, orange is cheaper to the line, even though blue still minimizes to its own arrow.

**At the oriented cut**, blue still costs exactly what the original shot has traveled, $4.94677$. A rival to the *same* heading can now match it. Only after the cut does the blue curve fall below the dashed line. Green is already orange at this event.

**At the later lift switch**, the two shortest routes tie again, this time at $4.44871$. The original shot has already traveled $5.47769$, so neither of those arrivals is the original shot. Switching the preferred heading back to blue does not restore the old route’s optimality.

**At the conjugate time**, we are testing the original shot, not the two currently shortest routes. Vary its initial momentum while holding travel time fixed: some nonzero variation makes no first-order change in the endpoint. The rank loss belongs to the dashed shot; it need not show up as either colored distance losing smoothness. Forgetting the arrival arrow does not change this local rank test.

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

The plots below use the unit-weight reversible models, with no roll in three dimensions. The [research timeline](#research-timeline) traces which results came from which papers and compares the two possible cut orders. You can also [open the interactive companion](/public/research/se2-projective-cut/experiments/four-cut-locus-experiments.html) or [download the numerical samples](/public/research/se2-projective-cut/experiments/conjecture-samples.txt).

### C1. A smooth first planar tie can be cubic

**The original conjecture is false.** I conjectured that every smooth first tie strictly before the oriented cut was a sharp crossing. The two planar arcs below start from opposite arrows at the same position, arrive at the very same lifted state, and have identical terminal driving and turning controls. The signed distance gap still changes sign, but it does so cubically. Figure 1 remains an example of a sharp crossing.

<figure id="conjecture-figure-1" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c1-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Mirror-image minimizing paths from opposite initial arrows to the same target">
    <img src="/public/research/se2-projective-cut/experiments/c1-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Computed distance gap and its cubic approximation cross with zero slope">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 2.</strong> The blue and orange arcs are the two minimizing arrivals. In the gap plot, solid blue is the computed distance difference and dashed orange is the cubic prediction.</figcaption>
</figure>

**How to read Figure 2.** On the left I draw the two paths starting at opposite arrows and ending at one common lifted state. Flipping every heading on the orange path gives the equivalent experiment with one starting arrow and two target arrows, without changing its spatial trace. On the right, zero on the horizontal axis is the tie at $T\approx2.35823$. The vertical value is the orange cost **minus** the blue cost. It is positive just before zero and negative just after; the winner switches even though the slope at zero is flat. The dashed curve is the cubic prediction, not a second distance.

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

**How to read Figure 3.** Each point on the left comes from a *different* reference shot, stopped at its own oriented cut–conjugate endpoint. On the right, the horizontal coordinate is that shot’s cut radius $R$, not elapsed time along one trajectory. The vertical value is the cost to the opposite arrow minus $R$. At the purple zero, both arrows cost $R$; to its right on this branch the opposite arrow is cheaper.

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

**How to read Figure 4.** The left sketch shows two different ways of displacing the target, not two geodesics: along a ray in the turning plane and along a ray perpendicular to it. On either ray, the two arrival arrows have exactly the same cost by reflection. So the right plot compares **two target displacements**, not the price of one arrow against the other. The vertical axis subtracts the in-place quarter-turn cost, $\pi/2$, and both axes are logarithmic.

For a displacement of $0.008$, the computed in-plane excess is about $0.000069$. At the same displacement out of plane, the excess is bracketed between $0.01380$ and $0.03899$. The orange region is a bound, not an estimated distance curve. Near zero, the in-plane excess scales quadratically, while the transverse excess is bounded above and below by positive multiples of displacement. Those are two slices, not a reconstruction of the sphere.

### C4. The first simple spatial cusp precedes the first conjugate point

**Still open.** For a genuinely nonplanar shot in $\mathbb R^3\times S^2$ that starts with positive forward speed and reaches a finite, simple first zero of that speed, the conjecture is that the endpoint map in Hamiltonian time has full rank up to and including that zero.

<figure id="conjecture-figure-4" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c4-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Signed forward speed passes through zero at time 0.8323515">
    <img src="/public/research/se2-projective-cut/experiments/c4-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="The smallest singular value remains positive at the first spatial cusp">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 5.</strong> The purple line on both plots marks the cusp. The positive singular value there shows full rank for this shot.</figcaption>
</figure>

**How to read Figure 5.** The horizontal axis is Hamiltonian time for the same nonplanar shot in both panels. The left panel measures signed forward speed: zero means that the spatial trace stalls and then reverses along its heading. The right panel asks a different question: how much the full endpoint moves when we vary the initial momentum at fixed time. It plots the smallest singular value on a log scale. A positive value means no nonzero variation disappears to first order.

For the computed shot, the cusp is at $t\approx0.8323515$ and the smallest singular value of the five-dimensional endpoint derivative there is about $0.011377$ in the stated input units. An independent finite-difference calculation agrees with the integrated derivative. This checks one shot at the cusp itself, where spatial arclength ceases to be a regular parameter. [Duits et al., §5.1](https://arxiv.org/html/1305.6061#S5.SS1) give numerical evidence on the forward branch.

</div>

<section class="l-middle" id="research-timeline" style="scroll-margin-top:65px;margin-top:1.75rem;margin-bottom:1.75rem">
  <h2>Research timeline: how the cut-locus problem developed</h2>
  <p>Compare a cut created by forgetting the arrow with a cut that was already present. Then follow the research from the oriented planar synthesis to the three open steps above.</p>
  <p><a href="/public/research/se2-projective-cut/cut-locus-research-timeline.html">Open the timeline on its own</a> · <a href="/public/research/se2-projective-cut/cut-locus-research-timeline.pdf">Read the PDF</a></p>
  <iframe id="cut-locus-research-timeline" title="Research timeline: published theorems, numerical evidence, and open steps" src="/public/research/se2-projective-cut/cut-locus-research-timeline.html?v=source-links#embed" loading="lazy" style="display:block;width:100%;height:800px;border:0;border-radius:12px"></iframe>
</section>
<script>
(function () {
  var frame = document.getElementById('cut-locus-research-timeline');
  var observer;
  function fit() {
    var content = frame.contentDocument && frame.contentDocument.querySelector('main');
    if (!content) return;
    if (observer) observer.disconnect();
    function resize() {
      frame.style.height = Math.ceil(content.getBoundingClientRect().height + 4) + 'px';
    }
    resize();
    if (window.ResizeObserver) {
      observer = new ResizeObserver(resize);
      observer.observe(content);
    }
  }
  frame.addEventListener('load', fit);
  fit();
}());
</script>

<div class="l-body" markdown="1">

## Reproducing Figure 1

This is a rotating $C_2$ shot with elliptic modulus $k=0.86$ and initial phase $\psi=-0.55K(k)$, in the normalization above. The oriented cut uses [Sachkov’s cut-time formula](https://www.numdam.org/item/COCV_2010__16_4_1018_0/). To plot the two distances, I inverted the planar exponential map at each target lift, retaining a branch only if its length was at or before **its own** oriented cut. The largest numerical endpoint residual in the plotted samples was less than $8\times10^{-12}$. I located the conjugate point in the [first conjugate bracket](/projects/proof-atlas/article/) and checked the rank loss by independently integrating the linearized Hamiltonian equations. The curves between samples are interpolated.

[Download the numerical samples (CSV)](/public/research/se2-projective-cut/one-shot-data.csv) · [Event data and competing branches](/public/research/se2-projective-cut/event-witnesses.txt).

</div>



