---
layout: distill
title: "The Shape of Focusing"
subtitle: "Which geodesics focus, what kind of singularity forms, and what changes when the arrival arrow becomes a line."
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
description: "Classify how geodesics focus in the plane and in space, and separate that local geometry from the changes in shortest paths when an arrival arrow becomes a line."
---

<style>
#focusing-program, #normal-forms-lab, #transverse-lab, #axial-meridian-lab, #research-timeline { scroll-margin-top: 68px; }
</style>

<div class="l-body" markdown="1">

Fix a starting position and heading, then shoot a family of geodesics. Usually, changing the shot slightly moves its endpoint to first order. At a **conjugate point**, some nonzero change in the shooting parameters leaves the final position and heading unchanged to first order. That alone does not tell us how many routes actually arrive there, or which are shortest.

## The goal: classify focusing, then track what survives projection
{: #focusing-program}

The long-term goal of [Beyond the Shortest Path](/mathematics/2026/10/07/se2-geodesics-research-program/) is a full theory of **projected motion** and its relation to motion with a preserved heading: describe the geodesics, classify their singularities and count the shortest arrivals when the target specifies a line rather than an arrow. [The Same Line, a Different Cut Locus](/mathematics/2026/12/05/se2-projective-cut-locus/#projected-motion-program) studies the global shortest-path comparison.

This article is the local classification part of that program. First classify the shapes of the endpoint map in the plane. Then ask which survive when a shot can leave the plane and which occur only in space. Finally, put the local classification beside the global one: identifying opposite arrows preserves each local branch but can bring two branches to the same target or make one of them cease to be shortest.

We use two meanings of dimension carefully. Planar motion has two spatial coordinates but its configuration manifold is the **3D** space $SE(2)$. Spatial motion with no roll has the **5D** state $(x,n)\in\mathbb R^3\times S^2\simeq SE(3)/SO(2)$. A two-dimensional plot of either endpoint map can hide a regular direction or make unrelated branches appear to cross.

[Explore the model singularities](#normal-forms-lab) · [Perturb the rotating shot](#transverse-lab) · [Rotate a circle of arrivals](#axial-meridian-lab) · [Research timeline](#research-timeline)

## Four different events

The model is reversible and has unit weights: $\dot x=u n$ with signed forward speed $u$, and the cost per unit time is $\sqrt{u^2+\lVert\dot n\rVert^2}$. The normal endpoint map $\operatorname{Exp}$ takes a unit-speed initial covector (the shooting parameters) and travel time to the full final state $(x,n)$.

- **Conjugate point:** this endpoint map loses rank. The set of critical endpoint values is the **caustic**. A fold or cusp of the map describes how nearby preimages merge; it is not the shape of one route drawn in physical space.
- **Spatial cusp:** the projection $(x,n)\mapsto x$ of one geodesic stops and reverses its direction of travel at a simple zero of $u$. Its heading can stay smooth, and the full endpoint map can remain regular. The arrows in the plots are headings, not velocities.
- **Maxwell tie:** distinct extremals reach the same target at the same cost. A tie matters to the cut problem only when no cheaper route reaches that target. For an oriented target, the two arriving arrows must match. For a line target, opposite arrows also qualify.
- **Cut time:** the end of the interval on which the reference shot is globally shortest to its prescribed target. Rank loss and ties are different tests; the event that ends shortestness need not be the same in the oriented and projective models.

Here “projected motion” means **forgetting the sign of the arrow**, not dropping the heading altogether. The antipodal quotient $(x,n)\mapsto(x,[n])$ is a local diffeomorphism. Composing with it does not change the rank or local Lagrangian type of an individual lifted branch, but the quotient can identify images of distinct branches. Compare the three explorers below: a local model, a real planar shot whose focusing persists in space, and a real planar shot that acquires focusing only in space.

### A model before a geodesic
{: #normal-forms-lab}

The first explorer is deliberately not a geodesic simulation. Its maps are exact local models of how preimages merge. Cross the fold to go from two local solutions to none. In the cusp model, start at **Inside: three**. The slider moves the target vertically on the slice $a=-1$. Move across either edge of the three-solution region or use **On a fold edge** to land exactly on it. There the merging pair counts as one distinct solution; the third stays separate. **At the cusp tip** switches to $a=0$, where all three roots coincide at the marked target. These counts describe the local model, not the total number of geodesics or minimizers for a physical target.

</div>

<div class="l-middle">
{% include singularity-normal-app.html %}
</div>

<div class="l-body" markdown="1">

For a corank-one smooth map let $J=\det D\operatorname{Exp}$ and choose a smooth field $\nu$ spanning the kernel along the nearby corank-one set and extend it off that set. At a candidate fold, require $J=0$ and $\nu J\ne0$. At a candidate cusp, require $J=\nu J=0$, $\nu^2J\ne0$, and $\operatorname{rank}d(J,\nu J)=2$. These derivatives are taken **along the kernel**, not simply along the time axis of a shot. At corank two, use the local Lagrangian generating family and check its unfolding. A fourth-order zero along one trajectory does not by itself identify an umbilic.

## What survives when the shot leaves the plane?
{: #transverse-lab}

The second explorer uses an actual normal extremal. Start with the critical planar rotating shot at $\psi=-K$ and $k\approx0.90890856$, where $K(k)=2E(k)$, using the modulus convention. After one Hamiltonian period $T=4kK\approx8.43849$, the planar differential has a two-dimensional kernel. Scrub time to update both out-of-plane responses at once, or jump to **Complete period**. Read the two rows of the matrix separately: transverse displacement is how far the endpoint moves out of the plane to first order; final tilt is how much the arrival heading moves out of the plane to first order. These are responses to infinitesimal inputs, not extra routes or a shortest-path comparison. At the marked period, one input moves only the endpoint position and the other moves only the heading. The planar rank loss survives because the two extra spatial directions remain independent.

</div>

<div class="l-middle">
{% include singularity-transverse-app.html %}
</div>

<div class="l-body" markdown="1">

### The rank result

Reflection through the turning plane splits the derivative of the full spatial endpoint map into a planar block and a transverse block. For a planar shot, write $P$ for the conserved spatial momentum, $u=P\cdot n$ for signed forward speed and $\omega$ for angular velocity. If $b$ is the infinitesimal tilt out of the plane, the transverse block is

$$
\begin{gathered}
 b''=(u^2-\omega^2)b-up,\\
 b(0)=0,\qquad b'(0)=\eta,\\
 (p,\eta)\longmapsto\left(\int_0^T u b\,dt,\ b(T)\right).
\end{gathered}
$$

Here $p$ is the initial perturbation in spatial momentum perpendicular to the plane and $\eta$ is the initial perturbation of tilt velocity. No division by $u$ is needed, so this test continues through zeros of forward speed.

There is an exact reason the block is invertible at a complete period of a planar rotating shot. When the heading and angular velocity return, the net displacement is parallel to $P$ and its dot product with $P$ is $\int_0^T u^2\,dt>0$. Rotate the whole shot about its initial heading: the final heading stays fixed, but the final position moves out of the plane. For a second perturbation, leave $p=0$ and change the initial tilt velocity by one unit. The in-plane component $f$ of the heading perpendicular to $P$ solves the homogeneous tilt equation and never vanishes: $\lVert P\rVert=1/k>1$ and $\lvert u\rvert\le1$. Reduction of order gives $b(T)=f(0)^2\int_0^T f^{-2}\,dt>0$. The two endpoint variations are independent. For the figure’s phase, the starting and returning angular velocities are both zero. The plane-rotation variation has zero initial tilt velocity and zero final tilt, and its Wronskian identity with the unit-tilt variation gives zero transverse displacement for that second input. This explains the two zeros in the return matrix.

For the figure’s shot, the two diagonal responses are about **4.21924**, the two off-diagonal responses vanish at the return, and the transverse determinant is about **17.80202**. The determinant is computed in the coordinates above; it is its **nonvanishing**, not its size, that has invariant meaning here. The planar point retains corank two in the spatial endpoint map. That is a rank statement, not a classification of the full spatial germ.

In fact, the same regularity holds at **every positive time on a planar rotating shot**. If both transverse outputs vanish, multiply the tilt equation by $b$ and integrate by parts. The zero final tilt and zero transverse displacement give

$$
\begin{aligned}
0&=\int_0^T \bigl(b'^2+(u^2-\omega^2)b^2\bigr)\,dt\\
 &=\int_0^T f^2\bigl((b/f)'\bigr)^2\,dt .
\end{aligned}
$$

The second identity uses $f''=(u^2-\omega^2)f$ and $b=0$ at the endpoints. Because $f$ never vanishes in the rotating regime, $b=0$ and both inputs vanish. Adding the third spatial dimension therefore preserves the planar conjugate times and coranks on this family, even after a projected cusp.

## A half-turn that focuses only in space
{: #axial-meridian-lab}

Now reverse the comparison. Take an **oscillating-pendulum** shot whose conserved momentum points along its initial heading. The physical heading turns monotonically, despite the name of the pendulum regime. In the plane the endpoint map never loses rank, by [Sachkov’s theorem](https://www.numdam.org/item/10.1051/cocv/2009031.pdf#page=6). In space, rotate the entire turning plane around the initial heading. Normally the endpoint moves. At a half-turn, both the position and the arrival arrow lie on that axis, so the endpoint stays put as the path rotates.

The explorer uses unit weights and momentum magnitude $c=0.4$. Start at **Half-turn 1** and move the turning-plane control: the blue curve changes while its endpoint and arrow stay fixed. The faint curves are a sample of a whole circle of arrivals, not extra segments of the blue path. Then try **Opposite-arrow tie**: two different routes reach the same point with different arrows, and neither event should be confused with the earlier **Projected cusp**.

</div>

<div class="l-middle">
{% include singularity-axial-app.html %}
</div>

<div class="l-body" markdown="1">

### Three events, two kinds of tie

- **At 1.640, the path has a spatial cusp.** The translation speed passes through zero at a quarter-turn. The endpoint map is still regular.
- **At about 1.736, forgetting the arrow changes the winner.** The blue and orange curves in the explorer have equal cost and opposite terminal arrows. Each is shortest to its own arrow in the full spatial model. The cut time for a line target is this first tie.
- **At 3.280, the oriented problem cuts and the spatial endpoint map loses a rank.** Here all the rotated copies arrive with the *same* arrow, opposite the starting arrow, and all are shortest. There are exactly two minimizing meridians if motion is constrained to one plane, but a circle of them in space.

The reference route and its same-arrow rivals together form the circle at the oriented cut. The orange path belongs to the earlier opposite-arrow comparison, not to that circle. The determinant below the paths tests only the transverse block: its zero at the half-turn detects rank loss, not an equal-cost tie or shortestness.

The half-turn is **neither a fold nor a cusp of the endpoint map**: even locally, a continuous arc of initial conditions reaches the very same endpoint, whereas fold and cusp models have finite local fibers. A simple zero of the determinant as *time* advances does not make this a fold; the fold test differentiates in the *kernel* direction. The later half-turns at **6.560** and **9.840** still lose one spatial rank, but these arrivals are not minimizing.

### Why the half-turns and the shortest paths are exact

Let $P=c n_0$, $0<c<1$, with unit weights and unit Hamiltonian speed. In a meridian with transverse unit vector $e$, write $n=\cos\theta\,n_0+\sin\theta\,e$. Then $\dot\theta=w(\theta)=\sqrt{1-c^2\cos^2\theta}$, and the displacement perpendicular to $n_0$ is $(w(\theta)-w(0))e/c$. It vanishes at every half-turn. By reflection, the transverse variation is independent of the planar one, and Sachkov’s theorem keeps the planar block regular on this family. The transverse determinant in the coordinates of the earlier explorer factors as

$$
\begin{gathered}
\Delta_\perp(\theta)=\frac{\sin\theta}{w(0)} S(\theta),\\
S(\theta)=\int_0^\theta\frac{c^2\sin^2 a}{w(a)\bigl(w(a)+w(0)\bigr)^2}\,da .
\end{gathered}
$$

The integral is strictly positive for $\theta>0$. Thus the full list of spatial conjugate times on this slice is $2mK(c)$ for positive integers $m$, with corank one in the five-dimensional state space. In $\mathbb R^d\times S^{d-1}$, the meridian directions form a sphere $S^{d-2}$ and there are $d-2$ missing ranks at the same times. This does not classify the singularity germ or cover general oscillating phases and nonplanar shots.

To obtain the factorization, use $f=\sin\theta$, $g=\cos\theta$ and $I(t)=\int_0^t f^2\,ds$. The two response columns are $b_\eta=f/w(0)$ and $b_p=(g-A)/c$ with $A=(wg+c^2 fI)/w(0)$. Here $f$ and $A$ solve the homogeneous tilt equation, with $A(0)=1$, $A'(0)=0$. Substitution and integration by parts give $\Delta_\perp=(f/w(0))S(\theta)$, where $S=\int_0^\theta\cos(2a)/w(a)\,da-2fg/(w+w(0))$. Differentiating $S$ gives the positive integrand above.

For shortestness up to the first half-turn, let $\alpha=\arccos(n_0\cdot n)$ along any competitor. The pointwise bound

$$
\sqrt{u^2+\lVert\dot n\rVert^2}\ \ge\ u(c n_0\cdot n)+w(\alpha)\lvert\dot\alpha\rvert .
$$

integrates to $c\, n_0\cdot x+\int_0^{\alpha_{\rm end}} w(a)\,da$ from the common start $x=0$. The reference meridian attains it. At an antipodal arrival, equality forces a monotone great-circle meridian, and every such meridian has the same displacement $2(K(c)-E(c))n_0/c$. This certifies the entire minimizing circle, not just the two routes in the planar slice.

The reference cannot stay minimizing past the half-turn: replacing its minimizing prefix with a different meridian would give a minimizing continuation with a corner in the heading velocity. For this nonzero displacement every minimizer is normal and smooth; the abnormal equations force zero translation. For the projective comparison, the opposite-arrow distance minus the shot length is nonincreasing by the triangle inequality. If a tie persisted over an interval, the opposite-arrow minimizer joined to the flipped tail would have to be a smooth normal geodesic. Analytic continuation of that tail would start at the opposite initial arrow, not the prescribed one. Thus the bracket below isolates the first tie.

The explorer uses $c=0.4$ so the **opposite-arrow** route at the first tie can also be certified. The planar shot to the opposite arrow has momentum $Q\approx(0.836905,0.839092)$ in the displayed meridian. The sufficient condition below tests that candidate against all spatial competitors, not just against other planar shots. On the fixed interval $[0,1]$ its speed is $L$ and its momentum is $LQ$; the exact energy difference, completed in the longitudinal control and bounded by the Dirichlet Poincaré inequality in the heading variation, is strictly positive for any distinct competitor when $L^2(1+\lVert Q\rVert^2)<\pi^2$. The margin here is about $2.625$. A shooting solve and independent quadrature give a positive opposite-minus-original cost at reference time $1.735827$ and a negative one at $1.735867$. That is a numerical bracket using the analytic shortestness criterion, not a closed-form time or an interval-arithmetic enclosure. The cusp and conjugate markers use the exact elliptic times $K(c)$ and $2mK(c)$.

## Three problems to work on

1. **Certify the planar atlas.** Start on the open rotating sheets, then check the cusp seams and the corank-two period center. The [planar manuscript](/articles/se2-conjugate-locus/#edges-and-the-critical-point) identifies a $D_4^+$ germ. The Lean record covers the physical coordinate derivatives and several algebraic steps; the full smooth classification is not yet a Lean theorem.
2. **Transfer the type, then classify new types.** Use the two regular transverse coordinates in a mixed generating family and check that its planar restriction retains the unfolding parameters. The first target is a stabilized $D_4^+$ germ. The axial meridian gives a different, non-discrete fiber; classify its germ before going on to general oscillating phases, coincidences between blocks, and genuinely nonplanar shots. Treat pure turns separately: in space, changing the momentum perpendicular to the turning plane can give several covectors for the *same* path, not several minimizing paths.
3. **Overlay the global events.** Keep rank loss, equal-cost routes, and loss of minimality on separate layers. Compare the oriented model with the antipodal quotient, which adds competitors but leaves the local endpoint-map germ of a single lifted shot unchanged. [The same-line experiment](/mathematics/2026/12/05/se2-projective-cut-locus/#projective-cut-figure) is a test case for this distinction.

The first paper should be narrow: **the rotating rank transfer, the axial half-turn sequence, and one spatial normal-form transfer**. The first two results are derived above; the last still requires a proof of the local classification and its unfolding. The longer-term deliverable is an atlas of local types, with a separate layer showing which arrivals are minimizing before and after forgetting the arrow. A complete spatial cut locus or a classification of all five-dimensional caustics is not claimed here.

## Research timeline
{: #research-timeline}

### Earlier and related research

- **1955 and 1958 · Smooth-map singularities.** [Whitney’s plane-to-plane paper](https://doi.org/10.2307/1970070) supplies the fold and cusp models; his [1958 survey, translated in 1969](https://www.mathnet.ru/rus/mat504), sets the wider problem of singularities of smooth maps.
- **1990 · Caustics are Lagrangian projections.** [Arnold](https://link.springer.com/book/10.1007/978-94-011-3330-2) organizes generating families, caustics and wave fronts. Equivalence of a Lagrangian germ is a different question from classifying a drawn curve.
- **1996 · The three-dimensional contact baseline.** [Agrachev](https://people.sissa.it/~agrachev/agrachev_files/expon.pdf) extracts differential invariants from the small-time exponential map and classifies generic near-source cut and conjugate singularities. It is not a global result on the five-dimensional spatial model.
- **2010–2011 · A solvable planar metric.** [Moiseev and Sachkov](https://arxiv.org/abs/0807.4731) parameterize the normal extremals and analyze Maxwell strata; [Sachkov](https://www.numdam.org/articles/10.1051/cocv/2010005/) gives the minimizing synthesis. This gives independent checks on which branches are shortest.
- **2016–2017 · Change the state space.** [Duits and colleagues](https://link.springer.com/article/10.1007/s10883-016-9329-4) reconstruct spatial geodesics on the forward, cuspless branch; those formulas alone do not classify the full Hamiltonian-time endpoint map. [Bekkers and colleagues](https://arxiv.org/abs/1704.04192) distinguish inherited and opposite-arrow competitors in the planar projective quotient.
- **2023 preprint · Low-dimensional normal-form examples.** [Borza](https://arxiv.org/abs/2302.00524) computes normal forms in the α-Grushin plane, $SU(2)$ and $SL(2)$. These are calibration cases, not labels for SE(2) or the no-roll spatial model.

### This program

- **2026 · Planar input.** The [rotating caustic manuscript](/articles/se2-conjugate-locus/) supplies the period-center differential and the planar generating-family calculation.
- **2026 · Spatial rank transfer.** The transverse block is invertible throughout the planar rotating family. The period explorer shows its two independent responses for one shot.
- **2026 · Spatial-only focusing.** [The axial meridian](#axial-meridian-lab) loses a transverse rank at each half-turn, and the first event gives a circle of oriented minimizers. Its local normal form and the general nonplanar atlas remain open here.

[Back to Beyond the Shortest Path](/mathematics/2026/10/07/se2-geodesics-research-program/#singularity-subprogram) · [Browse timelines in Lab](/lab/#research-timelines)

</div>
