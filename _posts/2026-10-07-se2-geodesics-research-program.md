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

<style>
#one-crossing-in-each-bracket,
#from-times-to-a-caustic,
#turning-the-map-around,
#singularity-subprogram { scroll-margin-top: 56px; }
</style>

<div class="l-body" markdown="1">

Imagine a vehicle that can drive forward or backward and turn, but cannot move sideways. To park it, you must specify both its position and its heading. Mathematicians call the space of these states **SE(2)**, the group of motions of the plane.

Suppose the vehicle follows a shortest path and then keeps going according to the same steering equations. The continued path is still a *geodesic*, though it may no longer be shortest. This program asks what happens next: when nearby paths focus, where that happens, and how many different paths can reach one position and heading. Knowing only the shortest route cannot answer those questions. For instance, a numerical solver might return a perfectly valid path to the target without telling us whether there are others or whether the path it found is shortest.

The program started with three tracks: [when paths focus (conjugate times)](#one-crossing-in-each-bracket), [where focusing happens (caustic geometry)](#from-times-to-a-caustic), and [how many paths arrive](#turning-the-map-around). The [research timeline](#research-timeline) puts the results behind all three in order. [The Shape of Focusing](#singularity-subprogram) is the new companion on how the set of focusing points changes when a path can leave the plane.

## A pendulum behind every path

A change of variables turns part of the steering equations into those of a pendulum. The **modulus** selects the pendulum’s energy in this family; the **phase** says where it starts in its cycle. The pendulum is part of the equations, not equipment on the vehicle. The pendulum can swing back and forth or turn all the way around. Its motion determines how the vehicle drives and turns. In the standard metric, only the rotating family has the first-order focusing events explained below.[^conjugate]

The figure follows one trip. Change the starting phase to see how its shape changes, then move the time slider past the cut point. Up to that point the trip is shortest from its start; past it a cheaper trip can reach the same position and heading.[^maxwell][^cut]

</div>

{% include se2-figure.html mode="geodesic" kicker="Start with a source" title="A geodesic, continued beyond its cut time" caption="Change the modulus and phase, then scrub or play time. Purple marks the cut point; orange marks detected conjugate points. The vehicle's heading is part of its state. Equal scales on the two spatial axes preserve the shape of the path." %}

<div class="l-body" markdown="1">

## Three planar tracks
{: #subprograms}

All three study the **endpoint map**, which takes a choice of starting parameters and travel time and returns the final position and heading. It *loses rank* when some nonzero change of those inputs leaves the endpoint unchanged to first order. The first track asks **when** that happens, the second asks **where**, and the third asks **how many** different paths reach a given target. Each article includes its manuscript PDF.

### 1. Conjugate times: when do paths focus?
{: #one-crossing-in-each-bracket}

**When do neighboring paths focus?** Imagine nudging the initial steering and comparing the endpoints after the same time. At a *conjugate time*, some change of the starting parameters leaves the endpoint unchanged to first order.

The first paper turns the condition into a crossing of two curves. Each of two prescribed time intervals in a later period contains exactly one root of the conjugate-time equation. At one special modulus and phase, the two time intervals share a root. As the modulus moves away from that value along the exceptional phase, the separation grows like the cube root of the change in modulus. This explains why a small change in the input can visibly split the roots. [See the crossing and the critical case](/articles/se2-conjugate-times/#how-the-two-times-separate).

**What is checked.** The count on the rotating family includes this collision. The comparison with the cut time uses Sachkov’s published formula, not a new cut-time proof.[^cut]

### 2. Caustic geometry: where does focusing happen?
{: #from-times-to-a-caustic}

**Where does the focusing happen?** Mark the vehicle’s position *and heading* at a conjugate time. Repeat for neighboring starting conditions. The resulting set is the **conjugate locus**, also called a *caustic*. It is the analogue of the bright curves formed when neighboring light rays focus.

For the first sheet, the research connects its shape to the sign of a polynomial. A fold describes a local doubling back of the endpoint map. Determining how many sheets pass through a target is a separate, global question and is still open in general. [Explore the caustic and its proof boundaries](/articles/se2-conjugate-locus/).

**What remains open.** At the first period edge, two independent input directions leave the endpoint unchanged to first order precisely at the critical modulus. Local sheet geometry does not yet give a global count of how many sheets pass through a target.

### 3. Geodesic counts: how many paths reach a target?
{: #turning-the-map-around}

**How many trips finish at the same target?** Fix a position and heading and work backward. For rotating paths, the target lets us express the unknowns in terms of one variable. A path is recovered when a function of that variable reaches an admissible integer. That integer counts complete pendulum periods. [Read the scalar inversion argument](/articles/se2-geodesic-counts/).

#### Which count?

Counting all geodesics gives a different answer from counting just the rotating family. In the stated domains at strict nonzero heading, the rotating count is finite. Including oscillating geodesics and their winding can give countably many trips to the same target.

There is a particularly simple piece of algebra for distant targets on a generic ray. The equation for a limiting modulus level becomes a quadratic in the **square** of the transverse coordinate. Its roots locate the levels of the limiting profile. At finite radius there is a further question about what happens at the ends of the allowed intervals. Lean now checks which value is approached at each of the four ends and that the approach is from above. [See the quadratic](/projects/proof-atlas/se2-articles/#ray_level_quadratic) · [Read the endpoint proof](/projects/proof-atlas/se2-articles/#ray_four_cut_level_limits).

**What remains open.** One large-radius threshold controls the limits at all four ends of a generic ray. The manuscript’s uniform derivative estimate near those ends still awaits Lean verification.

## Research timeline
{: #research-timeline}

Earlier and related work is listed separately from the current program. The entries distinguish journal theorems, numerical evidence, and results stated in the program manuscripts. Each link goes to the source behind that entry. [Browse the other program timelines in Lab](/lab/#research-timelines).

### Earlier and related research

**1990–1996 · Models and local singularities**

- **1990 · A car that can reverse.** [Reeds and Shepp](https://msp.org/pjm/1990/145-2/pjm-v145-n2-p06-p.pdf) classified shortest paths for a car with bounded turning radius. The pose variables are the same, but the cost and allowed motions are different.
- **1996 · Local singularities.** [Agrachev](https://people.sissa.it/~agrachev/agrachev_files/expon.pdf) studied generic cut- and conjugate-locus singularities in three-dimensional contact structures. This is a local baseline for the caustic track, not a global count of SE(2) paths.

**2010–2011 · The oriented planar baseline**

- **2010 · Maxwell strata.** [Moiseev and Sachkov](https://www.numdam.org/item/COCV_2010__16_2_380_0/) used Jacobi elliptic functions to parameterize the planar extremals. Reflections generate equal-cost competitors and give an upper bound on when a shot ceases to minimize.
- **2010 · Conjugate and cut times.** [Sachkov](https://www.numdam.org/item/COCV_2010__16_4_1018_0/) separated the global cut from rank loss of the endpoint map and gave explicit first conjugate-time bounds for rotating shots. A bracket for the first zero does not count the later zeros.
- **2011 · Optimal synthesis.** [Sachkov](https://www.numdam.org/item/10.1051/cocv/2010005.pdf) classified the oriented planar cut locus and its minimizing routes. That answers who wins, not how many extremals continue to the same target after their cuts.

**2014–2017 · What changes with the state space?**

- **2014 · When the smooth curve model applies.** [Boscain, Duits, Rossi and Sachkov](https://www.numdam.org/articles/10.1051/cocv/2013082/) identified boundary data for which a globally minimizing cuspless SE(2) geodesic solves the planar curve problem. This distinguishes the smooth-curve question from finding the entire cut locus.

- **2016 · Spatial reconstruction.** [Duits and colleagues](https://link.springer.com/article/10.1007/s10883-016-9329-4) derived explicit formulas for cuspless spatial paths in the three-dimensional position-and-direction model associated with SE(3). The formulas reconstruct the forward branch, not the full spatial cut locus.
- **2016 · Numerical evidence.** The [Jacobian experiments in §5.1](https://arxiv.org/html/1305.6061#S5.SS1) found no conjugate points in the sampled cuspless domain. Sampling before the cusp is not a rank proof at the cusp.
- **2017 · Projective Maxwell strata.** [Bekkers, Duits, Mashtakov and Sachkov](https://arxiv.org/abs/1704.04192) separated the inherited planar ties, where two routes reach the same arrow, from new ties between routes to opposite arrows. Forgetting the arrow changes who competes for the same target.

- **2026 · A related three-dimensional synthesis.** [Albert, Borza and Gordina, §§7–8](https://arxiv.org/pdf/2509.03411#page=26) proved their symmetry-based cut candidate at regular starts in a three-dimensional Grushin model and extended it to singular starts by continuity and a separate upper bound. This suggests a proof strategy, not an SE(3) result.

### This program · Beyond the first cut (2026)

- **Conjugate times.** The [rotating-times manuscript](/articles/se2-conjugate-times/) counts roots in later elliptic brackets and studies their splitting near a critical collision.
- **Caustic geometry.** The [caustic manuscript](/articles/se2-conjugate-locus/) classifies local features of the first sheet. The global incidence count remains a separate problem.
- **Geodesic counts.** The [inverse-map manuscript](/articles/se2-geodesic-counts/) reduces the rotating inverse problem to a scalar condition in its stated chart. It does not claim that the count across all geodesic families is finite.
- **Projected motion geometry.** [The December companion](/mathematics/2026/12/05/se2-projective-cut-locus/#projected-motion-program) sets the goal of a shortest-path synthesis for line-valued headings and relates it to the oriented case. Its planar example separates the opposite-arrow tie, oriented cut, and first conjugate time. A second example refutes the conjecture that every smooth first tie crosses with nonzero slope.
- **Planar-to-spatial singularities.** [The Shape of Focusing](/mathematics/2026/12/06/se2-se3-singularity-program/) proves transverse regularity at complete planar rotating periods and opens a separate normal-form classification program.

## A new subprogram: The Shape of Focusing
{: #singularity-subprogram}

[The Shape of Focusing](/mathematics/2026/12/06/se2-se3-singularity-program/) puts Whitney’s normal forms and Agrachev’s contact geometry next to an actual geodesic. One interactive figure shows how fold and cusp preimages merge. Another changes the initial data of a planar path in directions that take it out of the plane and checks which endpoint directions still respond.

## A companion program: forget the arrow
{: #a-companion-experiment-forget-the-arrow}

[The Same Line, a Different Cut Locus](/mathematics/2026/12/05/se2-projective-cut-locus/#projected-motion-program) asks for a full theory of motion with line targets: which routes are shortest, where rivals tie, where a route stops being shortest, and how all of that relates to the geometry with a fixed arrival arrow. [The planar explorer](/mathematics/2026/12/05/se2-projective-cut-locus/#projective-cut-figure) shows the defining contrast: two opposite-arrow arrivals at the new projective tie, and two same-arrow arrivals at an inherited oriented cut.

## Sources and reproducibility

The [SE(2) proof reader](/projects/proof-atlas/se2-articles/) follows individual statements into their Lean proofs and records which clauses are still open. The [downloadable proof archive](/public/research/se2/se2-article-bridges.zip) identifies the manuscript editions used for those links. The figures and October PDFs have their own [snapshot manifest](/public/research/se2/se2-provenance.json).

[^maxwell]: I. Moiseev and Y. L. Sachkov, *Maxwell strata in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 16 (2010). [DOI](https://doi.org/10.1051/cocv/2009004). Establishes the underlying parametrization and Maxwell structure used here.

[^conjugate]: Y. L. Sachkov, *Conjugate and cut time in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 16 (2010). [DOI](https://doi.org/10.1051/cocv/2009031). The known first-time bounds and rotating-stratum conjugate results are inputs to the new manuscript.

[^cut]: Y. L. Sachkov, *Cut locus and optimal synthesis in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 17 (2011). [DOI](https://doi.org/10.1051/cocv/2010005). The complete minimizing synthesis is an established source result, distinct from post-cut counts.

</div>

