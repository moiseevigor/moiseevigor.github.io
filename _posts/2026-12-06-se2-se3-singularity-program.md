---
layout: distill
title: "The Shape of Focusing"
subtitle: "A research program on singularities of planar and spatial geodesics."
date: 2026-12-06 14:29:00 +0100
categories: [mathematics]
tags: [SE2, SE3, sub-riemannian, singularity-theory, caustics, Jacobi-fields]
series: se2-geodesics
series_title: "Geodesics on SE(2)"
series_part: 3
permalink: /mathematics/2026/12/06/se2-se3-singularity-program/
image: /public/img/posts/se2-se3-singularity-program.svg
math: true
published: true
comments: false
description: "A new subprogram of Beyond the Shortest Path. Learn Whitney’s model singularities, then perturb a real planar geodesic into the spatial geometry."
---

<style>
#normal-forms-lab, #transverse-lab, #research-timeline { scroll-margin-top: 68px; }
</style>

<div class="l-body" markdown="1">

Two cars set off from the same place. Turn the steering of one a little and, for most of the trip, it ends up somewhere else. But at certain times a change in the initial steering leaves **no first-order change in the final position and heading**. An endpoint can then have several nearby routes, even if none of those routes is still shortest.

[Beyond the Shortest Path](/mathematics/2026/10/07/se2-geodesics-research-program/) asks when that focusing happens and how many geodesics arrive. This subprogram asks **what shape the focusing takes**, and whether the same shape survives when a route can leave the plane.

We use two meanings of dimension carefully. Planar motion has two spatial coordinates but its configuration manifold is the **3D** space $SE(2)$. Spatial motion with no roll has the **5D** state $(x,n)\in\mathbb R^3\times S^2\simeq SE(3)/SO(2)$. A two-dimensional plot of either endpoint map can hide a regular direction or make unrelated branches appear to cross.

[Explore the model singularities](#normal-forms-lab) · [Perturb the spatial shot](#transverse-lab) · [Research timeline](#research-timeline)

## What is singular?

A **conjugate point** comes from loss of rank in the map from initial shot to endpoint. A **projected cusp** comes from zero forward speed on one particular path. A **Maxwell point** is a tie between distinct arrivals of equal cost; the cut problem asks whether they are minimizing. None of these definitions can substitute for the others.

### A model before a geodesic
{: #normal-forms-lab}

The first explorer is deliberately not a geodesic simulation. Its maps are exact local models of how preimages merge. Cross the fold to see two preimages disappear. In the cusp model, use a negative value of the unfolding parameter and cross either edge of the three-preimage region. A hit on an edge counts the merged pair as **one distinct** preimage.

</div>

<div class="l-middle">
{% include singularity-normal-app.html %}
</div>

<div class="l-body" markdown="1">

For a corank-one smooth map let $J=\det D\operatorname{Exp}$ and extend a kernel direction $\nu$ along the nearby rank-loss set. At a candidate fold, require $J=0$ and $\nu J\ne0$. At a candidate cusp, require $J=\nu J=0$, $\nu^2J\ne0$, and $\operatorname{rank}d(J,\nu J)=2$. These derivatives are taken **along the kernel**, not simply along the time axis of a shot. At corank two, use the local Lagrangian generating family and check its unfolding. A fourth-order zero along one trajectory does not by itself identify an umbilic.

## What survives when the shot leaves the plane?
{: #transverse-lab}

The second explorer uses an actual normal extremal. Start with the critical planar rotating shot at $\psi=-K$ and $k\approx0.90890856$, where $K(k)=2E(k)$, using the modulus convention. After one Hamiltonian period $T=4kK\approx8.43849$, the planar differential has a two-dimensional kernel. Choose either out-of-plane perturbation and scrub time. The plotted response is a **first variation**, not a second shortest path and not a finite-distance perturbation.

</div>

<div class="l-middle">
{% include singularity-transverse-app.html %}
</div>

<div class="l-body" markdown="1">

### The rank result

Reflection through the turning plane splits the derivative of the full spatial endpoint map into a planar block and a transverse block. For a planar shot, write $P$ for the conserved spatial momentum, $u=P\cdot n$ for signed forward speed and $\omega$ for angular velocity. If $b$ is the infinitesimal tilt out of the plane, the transverse block is

$$
 b''=(u^2-\omega^2)b-up,\qquad
 b(0)=0,\quad b'(0)=\eta,\qquad
 (p,\eta)\longmapsto
 \left(\int_0^T u b\,dt,\ b(T)\right).
$$

Here $p$ is the initial perturbation in spatial momentum perpendicular to the plane and $\eta$ is the initial perturbation of tilt velocity. No division by $u$ is needed, so this test continues through zeros of forward speed.

There is an exact reason the block is invertible at a complete period of a planar rotating shot. When the heading and angular velocity return, the net displacement is parallel to $P$ and its dot product with $P$ is $\int_0^T u^2\,dt>0$. Rotate the whole shot about its initial heading: the final heading stays fixed, but the final position moves out of the plane. For a second perturbation, leave $p=0$ and change the initial tilt velocity by one unit. The in-plane component $f$ of the heading perpendicular to $P$ solves the homogeneous tilt equation and never vanishes: $|P|=1/k>1$ and $|u|\le1$. Reduction of order gives $b(T)=f(0)^2\int_0^T f^{-2}\,dt>0$. The two endpoint variations are independent. At this shot’s starting phase the angular velocity is zero when it returns. The rotation variation therefore gives zero final tilt, and its Wronskian with the unit-tilt variation gives zero transverse displacement for that second input. This explains the two zeros in the return matrix.

For the figure’s shot, the two diagonal responses are about **4.21924**, the two off-diagonal responses vanish at the return, and the transverse determinant is about **17.80202**. The determinant is computed in the coordinates above; it is its **nonvanishing**, not its size, that has invariant meaning here. The planar point retains corank two in the spatial endpoint map. That is a rank statement, not a classification of the full spatial germ.

## Three problems to work on

1. **Certify the planar atlas.** Start on the open rotating sheets, then check the cusp seams and the corank-two period center. The [planar manuscript](/articles/se2-conjugate-locus/#edges-and-the-critical-point) identifies a $D_4^+$ germ. The Lean record covers the physical coordinate derivatives and several algebraic steps; the full smooth classification is not yet a Lean theorem.
2. **Transfer the type, then find new types.** Use the two regular transverse coordinates in a mixed generating family and check that its planar restriction retains the unfolding parameters. The first target is a stabilized $D_4^+$ germ. Then look for zeros of the transverse block away from period centers, coincidences between the two blocks, and genuinely nonplanar germs. Treat pure turns separately, since many normal covectors that differ by momentum perpendicular to the turning plane can generate the same turn.
3. **Overlay the global events.** Keep rank loss, equal-cost routes, and loss of minimality on separate layers. Compare the oriented model with the antipodal quotient, which adds competitors but leaves the local endpoint-map germ of a single lifted shot unchanged. [The same-line experiment](/mathematics/2026/12/05/se2-projective-cut-locus/#projective-cut-figure) is a test case for this distinction.

The first paper should be narrow: **transverse regularity at period centers and one spatial normal-form transfer**. A complete spatial cut locus or a general classification of all 5D caustics is not a prerequisite, and neither is claimed here.

## Research timeline
{: #research-timeline}

### Earlier and related research

- **1955 and 1958 · Smooth-map singularities.** [Whitney’s plane-to-plane paper](https://doi.org/10.2307/1970070) supplies the fold and cusp models; his [1958 survey, translated in 1969](https://www.mathnet.ru/rus/mat504), sets the wider problem of singularities of smooth maps.
- **1990 · Caustics are Lagrangian projections.** [Arnold](https://link.springer.com/book/10.1007/978-94-011-3330-2) organizes generating families, caustics and wave fronts. Equivalence of a Lagrangian germ is a different question from classifying a drawn curve.
- **1996 · The three-dimensional contact baseline.** [Agrachev](https://people.sissa.it/~agrachev/agrachev_files/expon.pdf) extracts differential invariants from the small-time exponential map and classifies generic near-source cut and conjugate singularities. It is not a global result on the five-dimensional spatial model.
- **2010–2011 · A solvable planar metric.** [Moiseev and Sachkov](https://arxiv.org/abs/0807.4731) parameterize the normal extremals and analyze Maxwell strata; [Sachkov](https://www.numdam.org/articles/10.1051/cocv/2010005/) gives the minimizing synthesis. This gives independent checks on which branches are shortest.
- **2016–2017 · Change the state space.** [Duits and colleagues](https://link.springer.com/article/10.1007/s10883-016-9329-4) reconstruct spatial geodesics on the forward, cuspless branch. [Bekkers and colleagues](https://arxiv.org/abs/1704.04192) distinguish inherited and opposite-arrow competitors in the planar projective quotient.
- **2023 · Low-dimensional normal-form controls.** [Borza](https://arxiv.org/abs/2302.00524) computes normal forms in the α-Grushin plane, $SU(2)$ and $SL(2)$. These are calibration cases, not labels for SE(2) or the no-roll spatial model.

### This program

- **2026 · Planar input.** The [rotating caustic manuscript](/articles/se2-conjugate-locus/) supplies the period-center differential and the planar generating-family calculation.
- **2026 · Spatial rank transfer.** At a complete rotating period the transverse block is analytically invertible. The numerical figure shows its two independent responses for one shot. The spatial normal form and the off-plane atlas are separate next steps.

[Back to Beyond the Shortest Path](/mathematics/2026/10/07/se2-geodesics-research-program/#singularity-subprogram) · [Browse timelines in Lab](/lab/#research-timelines)

</div>
