---
layout: distill
title: "Beyond the Shortest Path: Geodesics on SE(2)"
subtitle: >
  When do neighboring paths focus, where does it happen, and how many paths can reach the same destination?
date: 2026-10-07 09:00:00 +0200
categories: [mathematics]
tags: [SE2, sub-riemannian, geodesics, conjugate-locus, elliptic-functions, inverse-problems]
series: se2-geodesics
series_title: "Geodesics on SE(2)"
series_part: 1
permalink: /mathematics/2026/10/07/se2-geodesics-research-program/
image: /public/img/posts/se2-geodesics-program.svg
result: '$\operatorname{sn}^2(\psi+p)=r(p)$'
published: true
comments: false
description: >
  Three questions about a vehicle that can drive and turn. An introduction to conjugate times, caustics and geodesic counts on SE(2).
---

{% include se2-assets.html %}

<div class="l-body" markdown="1">

Imagine a vehicle that can drive forward or backward and turn, but cannot move sideways. To park it, you must specify both its position and its heading. Mathematicians call the space of these states **SE(2)**, the group of motions of the plane.

Suppose the vehicle follows a shortest path and then keeps going according to the same steering law. The continued path is still a *geodesic*. Two vehicles that set off with slightly different steering can draw close again. Two quite different trips can even finish in the same parking spot, facing the same way. These observations lead to three questions about the same motion.

[Follow the research timeline](#research-timeline) for the papers behind these three questions and the remaining proof steps.

## A pendulum behind every path

The steering equations reduce to those of a pendulum. The pendulum can swing back and forth or turn all the way around. Its motion determines how the vehicle drives and turns. In the standard metric, only the rotating family has conjugate points.[^conjugate]

The figure follows one trip. Change the starting phase to see how its shape changes, then move the time slider past the cut point. The cut point marks the end of the globally shortest part of the trip.[^maxwell][^cut]

</div>

{% include se2-figure.html mode="geodesic" kicker="Start with a source" title="A geodesic, continued beyond its cut time" caption="Change the modulus and phase, then scrub or play time. Purple marks the cut point; orange marks detected conjugate points. The vehicle's heading is part of its state. Equal scales on the two spatial axes preserve the shape of the path." %}

<div class="l-body" markdown="1">

## One crossing in each bracket

**When do neighboring paths focus?** Imagine nudging the initial steering and comparing the endpoints after the same time. At a *conjugate time*, some change of the source leaves the endpoint unchanged to first order.

The first paper turns the condition into a crossing of two curves. Each of two prescribed time intervals in a later period contains exactly one bracket root. At one special modulus and phase, the two brackets share a root. As the modulus moves away from that value along the exceptional phase, the separation grows like the cube root of the change in modulus. This explains why a small change in the input can visibly split the roots. [See the crossing and the critical case](/articles/se2-conjugate-times/#how-the-two-times-separate).

## From times to a caustic

**Where does the focusing happen?** Mark the vehicle’s position *and heading* at a conjugate time. Repeat for neighboring starting conditions. The resulting set is the **conjugate locus**, also called a *caustic*. It is the analogue of the bright curves formed when neighboring light rays focus.

For the first sheet, the research connects its shape to the sign of a polynomial. A fold describes a local doubling back of the endpoint map. Determining how many sheets pass through a target is a separate, global question and is still open in general. [Explore the caustic and its proof boundaries](/articles/se2-conjugate-locus/).

## Turning the map around

**How many trips finish at the same target?** Fix a position and heading and work backward. For rotating paths, the target lets us express the unknowns in terms of one variable. A path is recovered when a function of that variable reaches an admissible integer. That integer counts complete pendulum periods. [Read the scalar inversion argument](/articles/se2-geodesic-counts/).

### Which count?

Counting all geodesics gives a different answer from counting just the rotating family. In the stated domains at strict nonzero heading, the rotating count is finite. Including oscillating geodesics and their winding can give countably many trips to the same target.

There is a particularly simple piece of algebra for distant targets on a generic ray. The equation for a limiting modulus level becomes a quadratic in the **square** of the transverse coordinate. Its roots locate the levels of the limiting profile. At finite radius there is a further question about what happens at the ends of the allowed intervals. Lean now checks which value is approached at each of the four ends and that the approach is from above. [See the quadratic](/projects/proof-atlas/se2-articles/#ray_level_quadratic) · [Read the endpoint proof](/projects/proof-atlas/se2-articles/#ray_four_cut_level_limits).

## What is proved and what remains open

| Paper | A checked result | A boundary to keep in mind |
|---|---|---|
| Conjugate times | The cell count includes the critical collision. | The cut-time comparison uses the published geometric formula. |
| Conjugate locus | At the first period edge, the kernel has dimension two precisely at the critical modulus. | The global incidence count remains open. |
| Geodesic counts | One large-radius threshold gives the endpoint limits at all four ends of a generic ray. | Uniform control of the derivative near those ends still has a manuscript proof awaiting Lean verification. |

## The three articles

Start with [Conjugate times](/articles/se2-conjugate-times/) for the crossing argument, [The conjugate locus](/articles/se2-conjugate-locus/) for the geometry, or [Geodesic counts](/articles/se2-geodesic-counts/) for the inverse problem. Each companion includes the manuscript PDF.

## A companion experiment: forget the arrow

[The Same Line, a Different Cut Locus](/mathematics/2026/12/05/se2-projective-cut-locus/) follows a single shot and compares the distance to its heading with the distance to the opposite heading. The figure separates the new projective cut from the oriented cut and the first conjugate point.

</div>

<section class="l-middle" id="research-timeline" style="scroll-margin-top:65px;margin-top:1.75rem;margin-bottom:1.75rem">
  <h2>Research timeline: beyond the shortest path</h2>
  <p>Follow the oriented planar results into the three research tracks: conjugate times, caustic geometry, and the count of geodesics. The timeline separates published theorems, numerical evidence, and program work.</p>
  <p><a href="/public/research/se2-geodesics/se2-research-program-timeline.html">Open the program timeline on its own</a> · <a href="/mathematics/2026/12/05/se2-projective-cut-locus/#research-timeline">Compare with the focused cut-locus timeline</a></p>
  <iframe id="se2-program-research-timeline" title="Research milestones for the SE(2) geodesics program" src="/public/research/se2-geodesics/se2-research-program-timeline.html?v=source-links#embed" loading="lazy" style="display:block;width:100%;height:800px;border:0;border-radius:12px"></iframe>
</section>
<script>
(function () {
  var frame = document.getElementById('se2-program-research-timeline');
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

## Sources and reproducibility

The [SE(2) proof reader](/projects/proof-atlas/se2-articles/) follows individual statements into their Lean proofs and records which clauses are still open. The [downloadable proof archive](/public/research/se2/se2-article-bridges.zip) identifies the manuscript editions used for those links. The figures and October PDFs have their own [snapshot manifest](/public/research/se2/se2-provenance.json).

[^maxwell]: I. Moiseev and Y. L. Sachkov, *Maxwell strata in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 16 (2010). [DOI](https://doi.org/10.1051/cocv/2009004). Establishes the underlying parametrization and Maxwell structure used here.

[^conjugate]: Y. L. Sachkov, *Conjugate and cut time in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 16 (2010). [DOI](https://doi.org/10.1051/cocv/2009031). The known first-time bounds and rotating-stratum conjugate results are inputs to the new manuscript.

[^cut]: Y. L. Sachkov, *Cut locus and optimal synthesis in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 17 (2011). [DOI](https://doi.org/10.1051/cocv/2010005). The complete minimizing synthesis is an established source result, distinct from post-cut counts.

</div>

