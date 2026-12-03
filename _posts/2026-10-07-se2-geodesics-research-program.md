---
layout: distill
title: "Beyond the Shortest Path: Geodesics on SE(2)"
subtitle: >
  One research program, three questions: when a path loses local optimality,
  where nearby paths focus, and how many paths reach the same position and heading.
  Follow the pendulum, explore the conjugate locus, and count the inverse images.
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
  A unified SE(2) research program connecting exact conjugate-time brackets,
  the geometry of the caustic and scalar inversion of the exponential map,
  with interactive figures and a current ledger of manuscript claims and open questions.
---

{% include se2-assets.html %}

<div class="l-body" markdown="1">

<div class="se2-review"><strong>First conjugate time · 3 December 2026.</strong> This guide accompanies three author manuscripts on rotating geodesics. The linked PDFs preserve the October web edition. The conjugate-times section also reports subsequent results checked in Lean.</div>

A point in the plane is not enough to describe a moving vehicle. We also need its heading. Write its state as $(x,y,\theta)$: a position and an angle. Together these states form **SE(2), the group of plane motions**.

Now forbid sideways motion. The vehicle may drive, reverse and turn, with equal cost for the two allowed controls. Its equations are

$$
\dot x=u_1\cos\theta,\qquad
\dot y=u_1\sin\theta,\qquad
\dot\theta=u_2,
\qquad \text{length}=\int\sqrt{u_1^2+u_2^2}\,dt.
$$

The shortest paths for this problem are already understood through the work of Moiseev and Sachkov.[^maxwell][^cut] But the equations produce more than shortest paths. Continue a geodesic after its cut time and it still solves the Hamiltonian equations. Nearby geodesics can focus, and several different sources can reach exactly the same position **and heading**.

This program follows that continuation. Its three articles examine the same exponential map from three directions:

- **Times:** locate the losses of rank along a source geodesic.
- **Geometry:** map those singular sources into the target space.
- **Counts:** hold a target fixed and recover every source in the stated class.

<aside class="marginnote">Here “source” means an initial normal covector of energy ½ together with a positive travel time. Different sources count separately. A plane crossing alone does not mean the paths share a target: their headings must agree too.</aside>

<div class="se2-jump"><a href="#a-pendulum-behind-every-path">The flow</a><a href="#one-crossing-in-each-bracket">Conjugate times</a><a href="#from-times-to-a-caustic">The caustic</a><a href="#turning-the-map-around">The inverse</a><a href="#what-is-proved-and-what-remains-open">Status</a></div>

</div>

{% include se2-figure.html mode="geodesic" kicker="Start with a source" title="A geodesic, continued beyond its cut time" caption="Change the modulus and phase, then scrub or play time. Purple marks the cut point; orange marks detected conjugate points. The vehicle's heading is part of its state. Equal scales on the two spatial axes preserve the shape of the path." %}

<div class="l-body" markdown="1">

## A pendulum behind every path

The maximum principle reduces the normal Hamiltonian equations to a mathematical pendulum. Oscillating and rotating pendulum motions produce different families of geodesics. In the standard metric considered here, **only the rotating family has conjugate points**.[^conjugate]

A rotating source is specified by a modulus $0<k<1$, an initial phase $\psi$ modulo $4K$, and a rotation sign $\varepsilon=\pm1$. The source-flow figures show $\varepsilon=1$; the inverse search considers both signs. We use the parameter $m=k^2$ in numerical elliptic functions, and the scaled time

$$p=\frac{t}{2k},\qquad \tau=\psi+p,\qquad K=K(k^2).$$

These conventions matter. A statement about $p$ is a statement about physical time only after multiplying by $2k$; a complete elliptic integral written in the modulus convention has $k^2$ inside its defining integral.

There are also two different ways for a shortest path to stop being shortest. At a **Maxwell point**, another path reaches the same target with the same length. At a **conjugate point**, the differential of the exponential map loses rank: changing the source can cease to change the endpoint to first order. A global competitor and a local degeneracy are different events. The cut time occurs no later than the first conjugate time.

## One crossing in each bracket

The first article starts from Sachkov's reduced Jacobian,

$$J_2(\tau,p)=\alpha(p)\,\operatorname{sn}^2\tau+\beta(p)\,\operatorname{cn}^2\tau.$$

On the relevant brackets, its zero equation becomes a crossing problem:

$$\operatorname{sn}^2(\psi+p)=r(p),\qquad r(p)=-\frac{\beta(p)}{\alpha(p)-\beta(p)}.$$

The useful step is to lift $r$ back to phase. A Riccati identity and the arithmetic–geometric mean inequality give a slope bound for the two lifted branches. Each line $\tau=\psi+p$ then crosses the appropriate closed branch exactly once. The manuscript proves one conjugate time in the first bracket and one root on each of two brackets in every later Maxwell cell.

At one modulus, $k_0\approx0.90890856$, the complete elliptic integrals satisfy $K=2E$. At phase $\psi\equiv K\pmod{2K}$, the two roots then meet at $p=2nK$ and the determinant has a fourth-order zero. Keep that phase relation and vary $k$ slightly. One root stays at the moving cell center $2nK(k)$. The distance to the other scales as $\lvert k-k_0\rvert^{1/3}$ for each fixed $n\ge1$. Thus even a small error in the modulus can visibly separate the roots. The [conjugate-times companion](/articles/se2-conjugate-times/#how-the-two-times-separate) gives the signed displacement and its proof. The half-open convention $[p_n^1,p_{n+1}^1)$ assigns each boundary root to one cell.

</div>

{% include se2-figure.html mode="brackets" kicker="Article A · the crossing mechanism" title="Two equations, one root per bracket" caption="Orange is the target ratio r(p); blue is the geodesic's sn² phase. Dots show detected intersections inside the half-open cell. Select the critical case to see the two bracket roots coalesce. The browser root detector illustrates the analytical result; it is not a root-isolation certificate." %}

<div class="l-body" markdown="1">

Lean also verifies the [Floquet determinant and its limiting curves](/articles/se2-conjugate-times/#the-floquet-determinant-and-its-limiting-curves): after an integer number of pendulum periods, the Jacobian is a polynomial of degree at most two in that integer. Away from the exceptional phase, this gives an arithmetic-progression law for late conjugate times. It explains regular spacing without assuming the entire endpoint map is periodic: each pendulum period also produces a spatial drift. At the [exceptional phase](/articles/se2-conjugate-times/#ordering-the-exceptional-phase-roots), Lean verifies which root comes first on either side of the critical modulus and why the two coincide at criticality.

Lean verifies that the first conjugate time varies continuously with the modulus and initial phase, including at tangencies. It also identifies the unique phase at each extreme. The cut-time comparison uses Sachkov’s published geometric formula. [Proof and formal sources](/articles/se2-conjugate-times/#how-the-first-root-varies)

A [shorter proof of the bracket count](/articles/se2-conjugate-times/#why-the-crossing-is-unique) folds the two phase branches into one distance function. The same proof works on either bracket and includes its endpoints.

## From times to a caustic

A conjugate time is a location in source coordinates. Apply the exponential map and it becomes a point on the **conjugate locus**, or caustic. The second article studies this image.

The central calculation expresses the derivative of the determinant along its kernel through a polynomial $Q$. Exact rational positivity certificates establish the fold behavior of the open sheets. Separate derivative and rank conditions identify their cusp seams. At the critical point, the manuscript treats a corank-two $D_4^+$ singularity through a generating-family calculation and its versality conditions.

This is why plotting a scalar double root does not by itself classify a caustic. A singularity belongs to the full map, with its kernel, rank and higher derivatives. The article keeps those geometric tests separate from the time equation.

</div>

{% include se2-figure.html mode="caustic" kicker="Article B · the image of the singular set" title="Where a family of geodesics focuses" caption="For a fixed modulus, orange joins sampled conjugate endpoints and blue shows selected paths leading to them. Switch between the first and second distinct conjugate points. This is a plane projection of a locus in (x, y, θ), so a projected crossing is not automatically a shared SE(2) endpoint." %}

<div class="l-body" markdown="1">

## Turning the map around

The third article fixes a target $q=(x,y,\theta)$ and asks which sources reach it. A direct search would vary phase, modulus and time. The scalar inverse removes two of those unknowns algebraically.

For an admissible axis angle $a$, write $z=\tan a$. The target determines a modulus $m(z)$, two endpoint amplitudes, a residual displacement $Q_0(z)$ and a positive drift per full period

$$L(m)=4\bigl(K(m)-E(m)\bigr).$$

The remaining equation is a level crossing:

$$N(z)=\frac{A(z)-Q_0(z)}{L(m(z))}=n,\qquad n\in\mathbb Z_{\ge0}.$$

Each admissible integer intersection reconstructs an actual rotating source. Both spatial signs must be considered, and the chart's seam needs its own treatment. This gives the bridge between the three articles: a critical integer intersection of $N$ corresponds to a singular source, whose image lies on a caustic sheet.

</div>

{% include se2-figure.html mode="inverse" kicker="Article C · hold the target fixed" title="Different paths, the same position and heading" caption="The nine-source preset is a regression example for the rotating inverse. Every displayed source is reconstructed and checked forward; seam sources use a separate chart. Move the target or its heading to explore nearby fibers. The displayed search is bounded by t ≤ 40 and uses floating-point detection; it does not certify completeness for arbitrary targets." %}

<div class="l-body" markdown="1">

### Which count?

The word “count” needs a declared object. The **rotating fiber** is finite at strict nonzero headings in the manuscript's stated domains. The **full normal fiber** can be countably infinite, because it includes oscillating geodesics in nonzero winding classes. The **minimizing fiber** is smaller still, and its classification uses the published optimal synthesis.

On one especially tractable half-heading ray, the manuscript gives an exact rotating count at every positive radius. Changes occur at analytically defined seam and cusp thresholds. At a threshold itself, equality matters; the count there cannot be inferred simply by drawing a step between the two neighboring values.

The [pure-orientation proof](/articles/se2-geodesic-counts/#pure-orientation-return) now derives the rotation time and sign from the Hamilton equations: a spatial return forces the translational control to vanish throughout the flight.

The [rotation length comparison](/articles/se2-geodesic-counts/#pure-orientation-minimizers) now proves which lifted rotations minimize among all horizontal controls, including the two-way tie at a half-turn.

The [spatial variation of a pure rotation](/articles/se2-geodesic-counts/#rotation-spatial-variation) now has a Lean derivation. The [full pendulum-chart determinant](/articles/se2-geodesic-counts/#rotation-chart-determinant) now follows from the local unit-energy heading equations, including the flight-time variation. The [inverse elapsed-time construction](/articles/se2-geodesic-counts/#pure-rotation-flow) now supplies the jointly continuous Hamiltonian flow and its uniqueness, completing the regularity clause for either pure rotation at every positive flight time.

The [half-turn time comparison](/articles/se2-geodesic-counts/#half-turn-time-spectrum) now has Lean proofs of the unique radius modulus, the bounds on consecutive time gaps, and their strict increase with winding index. Both gap claims follow from the strict concavity of the complete second integral.

The [radial variation proof](/articles/se2-geodesic-counts/#half-turn-radial-gaps) now gives both time-offset bounds, strict decrease of the gap with radius, and its two limiting values. The large-index asymptotic expansion remains open in Lean.

The [zero-heading winding reconstruction](/articles/se2-geodesic-counts/#winding-reconstruction) now has a Lean proof of existence and uniqueness for the oscillating endpoint chart at every nonzero spatial target and positive winding magnitude. Lean also verifies the separatrix exclusion and the canonical phase equations at heading π.

The [first-caustic late-sheet expansion](/articles/se2-conjugate-locus/#late-fold-expansion) now has a Lean proof for the original fold polynomial. Its fixed-modulus remainder is uniform through both ends of the offset interval, and its sign stabilizes uniformly on compact sets avoiding the zeros of the leading term.

The [sheet and level proof](/articles/se2-conjugate-locus/#sheet-levels) now identifies the integer period count and residual half-period for each open bracket. Compact positive superlevels give two distinct roots whenever the component reaches a height strictly above the level. The [conditional root-count proof](/articles/se2-conjugate-locus/#conditional-root-count) now gives exactly two distinct slope roots below the component maximum, one at the maximum and zero above, for real levels at least one. The [chart modulus proof](/articles/se2-conjugate-locus/#chart-modulus) now derives the component modulus bound from the two moving endpoint circles. Only the inequality at local minima of the level function remains an analytic hypothesis for this count.

The [generic-ray proof](/articles/se2-geodesic-counts/#ray-profile) now gives the four signed interval endpoints and the two exact maxima of the limiting profile. A square identity solves every limiting modulus level. The actual normalized levels converge uniformly in value on compact interior sets. The [smooth extension in reciprocal radius](/articles/se2-geodesic-counts/#ray-derivatives) now proves compact uniform convergence of every fixed transverse derivative, including the two orders claimed in the paper. Each limiting peak continues uniquely nearby, with a bounded error in its unnormalized height. The [proof near all four endpoints](/articles/se2-geodesic-counts/#tail-monotonicity) uses the squared modulus as a coordinate. The numerator grows with the radius while its modulus derivative stays bounded, giving strict monotonicity and the endpoint limit from above. Lean now verifies the [physical wrap formula](/projects/proof-atlas/se2-articles/#physical_tail_formula), the uniform short-integral bounds and the endpoint limit under explicit convergence and positivity hypotheses. At each of the four explicit cuts, the [unit-modulus numerator divided by the radius tends to one](/projects/proof-atlas/se2-articles/#ray_cut_residue_ratio). Lean also identifies the signed cosine pair there. Lean now proves the [one-sided physical level limit at all four cuts](/projects/proof-atlas/se2-articles/#ray_four_cut_level_limits) with a common large-radius threshold for a generic ray. The uniform derivative sign in the endpoint neighborhoods remains open.

Lean verifies the zero-transverse contribution on the positive half-heading ray, including the shared branch endpoint. Each positive period cell contributes zero, one or two sources according to the target radius relative to its minimum. The sum differs from twice the radius divided by the limiting cell drift by at most four. [Read the exact seam count and its hypotheses](/articles/se2-geodesic-counts/#physical-seam-fiber). The [uniform bound on the target seam](/articles/se2-geodesic-counts/#seam-uniform-bound) follows by assigning even and odd labels to the two contributions in the exact count. Lean now checks the [integer bound including threshold equality](/projects/proof-atlas/se2-articles/#weighted_seam_bound). The [physical ceiling](/projects/proof-atlas/se2-articles/#signed_seam_ceiling) is now verified at all nonzero signed radii and strict nonzero half-headings. A compact family contained in the seam has a single finite bound.

Two further proofs connect the first-time and first-caustic articles. [Each interior first time has two determinant phase classes](/articles/se2-conjugate-times/#first-time-phase-fiber), merging at each extremal value. [The first determinant sheet has nonzero differential outside its critical corner](/articles/se2-conjugate-locus/#regular-determinant-sheet).

[The count in each Maxwell cell](/articles/se2-conjugate-times/#distinct-cell-times) now includes the endpoint convention. Passing to an open interval loses the left root exactly at its corner phase. At the critical modulus and exceptional phase the two branches meet at a single interior time with a positive quartic coefficient.

In the first-caustic article, the slope increases strictly between the two seams at fixed modulus. A unit-vector estimate at the upper seam puts its slope between $k/(\sqrt2\,k^{\prime})$ and $k/k^{\prime}$, yielding both endpoint limits. [Read the slope estimates](/articles/se2-conjugate-locus/#slope-between-seams).

The three supercritical endpoint bounds in the first-caustic appendix now have Lean proofs. The energy estimate follows from monotonicity of epsilon plus the Jacobi sine and a single inequality at the endpoint. [Read the shorter endpoint proof](/articles/se2-conjugate-locus/#supercritical-energy).

The upper endpoint is the maximum of the first-time function over the phase circle. This gives continuity across the critical modulus and identifies the supercritical endpoint with the local implicit branch. Lean now checks the derivative of the upper slope on that branch. Differentiating the product constraint on the endpoint gives the sign from the two positive factors in the manuscript. Lean now proves strict increase over the full modulus interval, completing the upper-slope lemma. [Inspect the sign calculation](/articles/se2-conjugate-locus/#upper-slope-monotonicity). [Read the derivative proof](/articles/se2-conjugate-locus/#moving-upper-slope).

The conjugate-time and geodesic-count papers share a quotient derivative. Lean gives one simple Maxwell root per actual period and excludes every other positive root. [Compare the two manuscript passages](/projects/proof-atlas/se2-articles/#hasDerivAt_f1_div_c) and [read the period calculation](/articles/se2-geodesic-counts/#maxwell-period-root).

At each Maxwell root the prescribed heading cuts out zero, one or two phases. Equality gives exactly one phase modulo a full period. [Read the phase-count proof](/articles/se2-geodesic-counts/#maxwell-heading-phases).

Both Maxwell phases have the same radius at fixed modulus. The verified radius equation reduces the remaining ray count to a scalar condition in each period. [Read the radius identity and strict bound](/articles/se2-geodesic-counts/#maxwell-common-radius).

Differentiating the Maxwell equation gives a positive derivative for the quantity that determines the radius. In each period, every radius above the heading threshold selects exactly one modulus above that threshold. [Read the monotonicity and range proof](/articles/se2-geodesic-counts/#moving-maxwell-root).

The nonzero-transverse ray count now has a physical source theorem for every radius and period, including equality at the threshold. Both sources above threshold are regular. [Read the exact count](/articles/se2-geodesic-counts/#nonzero-ray-count) and [the regularity proof](/articles/se2-geodesic-counts/#nonzero-ray-regularity).

Lean now proves the exact count on the ray for both rotating signs and every positive radius. It also identifies each transition as the unique root of the long-branch equation. [Read the exact count](/articles/se2-geodesic-counts/#full-ray-count) and [the threshold proof](/articles/se2-geodesic-counts/#long-branch-threshold).

Increasing the period moves the long-branch intersection to a smaller modulus and a larger radius. For radii above twice the sine of the half-heading, counting the eligible periods gives an exact ceiling formula. [Read the ordering proof](/articles/se2-geodesic-counts/#ordered-ray-thresholds) and [the ceiling formula](/articles/se2-geodesic-counts/#ray-center-level).

At the half-period edge, the modulus column of the endpoint differential vanishes exactly at the critical modulus. Lean now checks the jump in kernel dimension and identifies the image in half-angle coordinates. [Edge differential](/articles/se2-conjugate-locus/#edge-differential) · [Critical image](/articles/se2-conjugate-locus/#critical-image-axis). The [every-sheet statement](/projects/proof-atlas/se2-articles/#statement-first_caustic_se2-thm-every-sheet) now links these edge results to the first-period case of clause (iii) and records the fixed-time kernel implication used in clause (i).

The critical cubic printed in the manuscript now has a checked discriminant, polynomial Jacobi algebra and independent parameter classes. The physical coordinate derivatives are now checked separately. Smooth germ recognition remains open in Lean. [Read the polynomial proof](/articles/se2-conjugate-locus/#critical-cubic-algebra).

At the critical caustic source the physical endpoint now gives all five printed quadratic coefficients in the manuscript frame. The regular direction and kernel directions are checked by differentiating the target coordinates. [Physical critical derivatives](/articles/se2-conjugate-locus/#physical-critical-jet).

The critical caustic proof now has an exact local coordinate $\sigma=V-V_0$. Its inverse preserves the other amplitude and the modulus. The smooth singularity classification remains open in Lean. [Regular-coordinate proof](/articles/se2-conjugate-locus/#critical-regular-chart).

In the exact regular chart the heading quadratic follows from the two vanishing trigonometric factors in the physical heading. The resulting coefficient holds along every line in that chart. [Straightened heading proof](/articles/se2-conjugate-locus/#straightened-heading).

Both singular quadratic components are now proved on the same smooth curve in the exact regular chart. The spatial proof uses the vanishing first differential to eliminate the acceleration of the curve. [Spatial quadratic and joint result](/articles/se2-conjugate-locus/#straightened-spatial-quadratic).

For the counts paper, Lean now proves finiteness on the entire nonzero target seam by two source symmetries. It also proves the strict finite-radius error bound for the full rotating ray count, including equality at a fold. [Seam finiteness](/articles/se2-geodesic-counts/#signed-seam-finiteness) · [Count error](/articles/se2-geodesic-counts/#ray-count-error).

The small-heading inverse-square law for the rotating count is also verified, with an explicit error estimate uniform across a compact interval of positive radii. [Proof and coefficient](/articles/se2-geodesic-counts/#uniform-heading-asymptotic).

For the scalar inverse, the two quadratic boundary factors split into four affine factors by a rotation identity. Together with three linear boundaries they give an exact domain test using at most eight sample slopes. [Eight slope tests](/articles/se2-geodesic-counts/#eight-slope-tests). The off-seam finiteness proof has verified period, time and momentum bounds. A compact enclosure now controls fixed-target slopes under a positive displacement floor and a strict modulus cap. Its boundary proof reduces a possible singular limit to the excluded seam. [Compact slope enclosure](/articles/se2-geodesic-counts/#compact-slope-enclosure). Both estimates now hold for the real-valued physical level, even between integer intersections. The modulus cap is uniform over bounded target radii. Oriented local amplitude lifts now prove continuity across the phase cuts for continuous admissible families. At a fixed strict off-seam target every positive superlevel is compact, including on each individual component. Lean proves joint real analyticity of both incomplete elliptic integrals and the physical level across phase cuts. The root graph is now compact over compact target families with both rotation signs and the integer period label retained. Finite root multiplicity and repeated Rolle give a uniform bound on the actual positive-period source fibers, including both rotation signs, over compact families of strict off-seam targets. [Uniform positive-period source bound](/articles/se2-geodesic-counts/#uniform-positive-period-fibers). [Compact family root graph](/articles/se2-geodesic-counts/#compact-family-root-graph). [Phase cuts and compactness](/articles/se2-geodesic-counts/#continuity-across-phase-cuts). [Physical superlevel bounds](/articles/se2-geodesic-counts/#physical-superlevel-bounds). [Polynomial cuts](/articles/se2-geodesic-counts/#polynomial-domain-cuts) · [Positive periods](/articles/se2-geodesic-counts/#positive-period-cutoff) · [Period zero](/articles/se2-geodesic-counts/#period-zero-bounds).

For the open-patch embedding theorem, Lean now gives the exact interval of moduli with a prescribed positive slope and a unique interior source time at each such modulus. [Read the level-set argument](/articles/se2-conjugate-locus/#slope-levels).

Lean verifies the first-caustic fold polynomial is positive throughout the open first sheet and at the supercritical upper edge. Lean also checks the physical heading and Jacobian phase derivatives, the endpoint gamma identities and the on-sheet denominator in the fold calculation. Differentiating the inverse amplitude gives all four Jacobi modulus derivatives. Following the moving terminal phase gives the physical heading derivative at fixed flight time. [Modulus derivatives](/articles/se2-conjugate-locus/#fold-modulus-derivatives). Lean proves that the midpoint gamma cancels from the physical kernel derivative and gives the rational expression before restriction to the zero sheet. After extracting the signed phase factor, the remaining expression is affine in the squared midpoint sine. Lean evaluates it on the zero sheet, leaving a scalar comparison with the fold polynomial in half-time variables. [Affine phase formula](/articles/se2-conjugate-locus/#fold-affine-phase). The five half-time rates have a common scale. Lean checks the cancellation in the amplitude rate and the polynomial expressions for both scaled coefficient rates. [Derivation and proof links](/articles/se2-conjugate-locus/#fold-scaled-rates). The [physical coefficient theorem](/articles/se2-conjugate-locus/#physical-coefficient-rates) identifies these two polynomials with the actual fixed-time modulus derivatives for every interior modulus. The [signed physical fold identity](/articles/se2-conjugate-locus/#physical-fold-identity) now has a Lean proof on the open first sheet. Reducing the two Jacobi squares gives twelve matching coefficient polynomials. Positivity then fixes the sign of the kernel derivative throughout that sheet. The [endpoint kernel proof](/articles/se2-conjugate-locus/#first-sheet-kernel-line) now identifies the full stationary line and proves rank two throughout the open first sheet.

In the inversion paper, three elementary differentiations give a shorter proof of the hyperbolic inequality used for fixed-heading convexity. Lean also verifies the resulting interior curvature sign. [Proof and manuscript passage](/articles/se2-geodesic-counts/#separatrix-curvature-sign).

For the conjugate-time paper, three compiled proofs now link to the large-index profile formulas and their two limiting phase branches. The rate for the phases is uniform on compact regular offsets. [Floquet profiles and proof links](/articles/se2-conjugate-times/#uniform-floquet-profiles). The [ranked time law](/articles/se2-conjugate-times/#ranked-floquet-law) now links all three bracket endpoint expansions and the improved critical error. A separate [exceptional-phase calculation](/articles/se2-conjugate-times/#exceptional-offset-ranks) explains why the center changes rank when the integral offset changes sign. [Kernel derivative calculation](/articles/se2-conjugate-locus/#fold-kernel-cancellation). [Midpoint calculation](/articles/se2-conjugate-locus/#fold-midpoint-identities). The same polynomial gives a strict sign for the spatial projection determinant. Each signed open patch is embedded. Lean also identifies the signed parametric map with the actual SE(2) endpoint at each on-sheet phase. [Read the half-angle calculation](/articles/se2-conjugate-locus/#physical-half-angle-endpoint). [Read the determinant proof](/articles/se2-conjugate-locus/#open-patch-determinant) and [the embedding argument](/articles/se2-conjugate-locus/#open-patch-embedding). [Read the certificate proof](/articles/se2-conjugate-locus/#fold-polynomial-certificate) and [the Rolle argument](/articles/se2-conjugate-locus/#projection-level-derivative).

</div>

{% include se2-figure.html mode="ray" kicker="A count with explicit thresholds" title="How the rotating fiber grows along a ray" caption="The ray is q(R) = (R(sin α, −cos α), 2α), with α = 0.35. The diagram evaluates the manuscript's threshold formula using tabulated numerical thresholds. It shows values away from equality cases; purple guides identify Sₙ. The formula in Article C states the exact threshold values." %}

<div class="l-body" markdown="1">

## What is proved and what remains open

The program now has three manuscript snapshots, with different proof boundaries. The table reports their author-level status; none has external journal approval.

<div class="se2-ledger" markdown="1">

| Layer | What the current record supports | Remaining boundary |
|---|---|---|
| Conjugate times | Lean verifies the [coefficient sign chart](/articles/se2-conjugate-times/#why-the-alpha-endpoint-is-simple), the [exact Riccati slope deficit and equality condition](/articles/se2-conjugate-times/#equality-in-the-riccati-slope-bound), the [signed simple and cubic interior crossings](/articles/se2-conjugate-times/#which-branch-has-a-cubic-crossing), the [ordinary corner orders and finiteness of tangency phases](/articles/se2-conjugate-times/#ordinary-corners-and-finite-tangency-phases), [simplicity at every ordinary cell endpoint](/articles/se2-conjugate-times/#why-the-ordinary-cell-endpoints-are-simple), the first rotating conjugate time, the [exact cell count including the critical singleton](/articles/se2-conjugate-times/#when-the-two-bracket-roots-coincide), the [interior tangency count in all modulus regimes](/articles/se2-conjugate-times/#counting-interior-tangencies), the exceptional modulus, fourth-order contact, the fixed-cell cube-root splitting and the [ordered large-index law](/articles/se2-conjugate-times/#periodic-velocity-spatial-drift-late-times), including its critical quadratic rate, and [all three bracket endpoint expansions](/articles/se2-conjugate-times/#the-three-bracket-endpoints) | Geometric fold recognition and the variational index theorem retain analytic steps outside the formalization |
| Caustic geometry | Exact fold identities and rational certificates, separate cusp/umbilic arguments and bounded independent differential checks | The global incidence/count conjecture is open; excluded endpoint domains require additional arguments |
| Interval criterion | All 38,400 grid cells are covered outside the four original analytic exclusions. Later analysis covers both corners and a neighborhood of the double flip. | The remaining slab, the full width of the double-flip tube and regimes outside the grid still limit the global count. |
| Inversion and counts | Exact scalar reconstruction and domain-specific count statements in the manuscript, with stored symbolic, interval and ODE checks | General effective onset scales, full publication review and the stated novelty checks remain open |

</div>

The October snapshot listed 304 residual boxes in 32 grid cells. A later audit found that six boxes lay outside the rounded rectangle used to describe the fifth exclusion. Subsequent interval proofs closed all 304 boxes. The earlier percentage estimate for the excluded volume was withdrawn. The [caustic companion](/articles/se2-conjugate-locus/#what-the-interval-run-establishes) distinguishes this grid result from the global incidence question.

The Lean construction starts with the real elliptic integral and its inverse. For every $0<k<1$ it produces the Jacobi functions used by the counting theorem and connects the reduced determinant to the derivative of the endpoint map. A separate interval calculation bounds the scaled profile error at every offset in every cell $n\ge5$ for two moduli. The bounds are $0.5700$ at $k=0.60$ and $0.0481$ at $k=0.95$.

A useful negative finding survives the review: six selected targets have locally certified low-level dips in $N$. Unrestricted unimodality at all real levels is therefore false. These dips occur below one and do not settle the positive-integer-level conjecture. Several historical binary64 finite-difference signs were wrong in precisely these shallow regions; direct derivatives and higher precision were needed to distinguish them.

For incidence counts, the remaining tasks include controlling the width of the bisector slab and the double-flip tube, and treating targets outside the certified box. The interactive figures illustrate individual targets and geodesics.

## The three articles

<div class="se2-articles">
<section class="se2-article"><small>Article A · manuscript candidate · 30-page manuscript</small><h3><a href="/articles/se2-conjugate-times/">All Conjugate Times of Rotating Geodesics</a></h3><p>The bracket mechanism, the critical exception, the Floquet form and the formal proof of the splitting. Includes the full manuscript PDF.</p></section>
<section class="se2-article"><small>Article B · research draft · 31-page snapshot</small><h3><a href="/articles/se2-conjugate-locus/">The Conjugate Locus: Folds, Cusps and Incidence</a></h3><p>The image of the singular set, geometric recognition and the exact scope of the count certificate. Includes the full manuscript PDF.</p></section>
<section class="se2-article"><small>Article C · manuscript candidate · 75-page snapshot</small><h3><a href="/articles/se2-geodesic-counts/">Inverting the Exponential Map and Counting Geodesics</a></h3><p>The scalar inverse, winding classes, exact ray counts and the stated asymptotic regimes. Includes the full manuscript PDF.</p></section>
</div>

All three belong to this single SE(2) program. The model is the standard left-invariant metric with $\theta$ modulo $2\pi$; extensions to other groups, metrics or quotients need their own hypotheses.

## Sources and reproducibility

The project’s source catalogue tracks reading coverage and edition gaps. The October web snapshot used its original 53 records. The expanded catalogue has 775 entries, including three withdrawal notices. Inclusion records a source and its status, without implying that every theorem has been checked.

The downloadable manuscript snapshots and browser figures correspond to research revision `5c304fd` from 27 September 2026. The [source repository](https://github.com/moiseevigor/se2-conjugate-locus) contains the canonical manuscripts, living notebook, formal development and audit records. The [snapshot manifest](/public/research/se2/se2-provenance.json) binds the copied manuscript PDFs, their TeX sources and the browser math module. This publishing pass checks the figures and records current claims; it does not rerun the full interval computation.

[^maxwell]: I. Moiseev and Y. L. Sachkov, *Maxwell strata in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 16 (2010). [DOI](https://doi.org/10.1051/cocv/2009004). Establishes the underlying parametrization and Maxwell structure used here.
[^conjugate]: Y. L. Sachkov, *Conjugate and cut time in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 16 (2010). [DOI](https://doi.org/10.1051/cocv/2009031). The known first-time bounds and rotating-stratum conjugate results are inputs to the new manuscript.
[^cut]: Y. L. Sachkov, *Cut locus and optimal synthesis in the sub-Riemannian problem on the group of motions of a plane*, ESAIM: COCV 17 (2011). [DOI](https://doi.org/10.1051/cocv/2010005). The complete minimizing synthesis is an established source result, distinct from post-cut counts.

</div>
