---
layout: distill
title: "Inverting the Exponential Map and Counting Geodesics on SE(2)"
subtitle: "An exact scalar inverse, finite rotating fibers, infinite winding families, and count formulas with explicit domains."
date: 2026-10-07 10:00:00 +0200
categories: [articles]
program: se2-geodesics
article_kind: "Manuscript companion"
tags: [SE2, sub-riemannian, geodesics, elliptic-functions]
permalink: /articles/se2-geodesic-counts/
published: true
comments: false
pdf: /public/research/se2/inversion_counts_se2.pdf
manuscript_status: "manuscript candidate; final proof and novelty review open"
---

{% include se2-assets.html %}
<script defer src="/public/js/se2/article-passages.js"></script>

<div class="l-body" markdown="1">

<div class="se2-review"><strong>Author manuscript · manuscript candidate; final proof and novelty review open.</strong> This web companion states the principal results and explains their arguments. The complete hypotheses, detailed proofs, figures and bibliography are in the full manuscript linked below. This page is an editorial adaptation; it adds no theorem and does not claim journal peer review.</div>

<div class="se2-manuscript"><a href="/public/research/se2/inversion_counts_se2.pdf">Read the full manuscript · 75 pages</a><a href="/public/research/se2/inversion_counts_se2.tex">TeX snapshot</a><a href="/mathematics/2026/10/07/se2-geodesics-research-program/">The SE(2) program</a></div>


## What counts as a geodesic?

A source is an initial normal covector of Hamiltonian energy $1/2$ and a positive travel time. We count distinct sources, retaining reflections and continuing trajectories beyond their cut time.

For a strict heading $0<\lvert\theta\rvert<\pi$, distinguish the finite **rotating fiber** from the **full normal fiber**, which can be countably infinite because it also contains nonzero heading-winding classes. Neither is the count of minimizing paths. The latter uses the known optimal synthesis.

<span id="nine-source-arcs"></span>At the nine-source target, the rotating calculation reduces to [two signed intervals](/projects/proof-atlas/se2-articles/#nine_admissible_arcs). Squaring a spatial equation loses the sign of a cosine. [Restoring that sign](/projects/proof-atlas/se2-articles/#nine_signed_midpoint) recovers the original equation. The [source coordinates have positive determinant](/projects/proof-atlas/se2-articles/#nine_source_coordinate_det) on both arcs. In these coordinates a [simple scalar root gives a nonsingular spatial Jacobian](/projects/proof-atlas/se2-articles/#nine_spatial_rank_iff).

<details markdown="1">
<summary>How the separatrix determines a source</summary>

<span id="separatrix-source"></span>On the separatrix, one positive scalar root determines the travel time. The target coordinates then fix both signs and the initial phase. This gives exactly one solution of the endpoint equations for each target on the graph. [See how the source is recovered](/projects/proof-atlas/se2-articles/#graph_iff_unique_source). At fixed $w>0$, the graph begins with a horizontal tangent and its slope stays below $w$ for $V\ge0$. [Proof of the slope bound](/projects/proof-atlas/se2-articles/#height_slope_bound). For the rays covered by the [radius bound](/projects/proof-atlas/se2-articles/#ray_radius_excludes), equality already excludes a separatrix solution.

<span id="rotating-barrier-deficit"></span><span id="rotating-barrier-comparison"></span><span id="physical-rotating-barrier"></span>**Can a rotating path reach the separatrix?** For a nonzero half-angle heading, every positive-time rotating endpoint lies [strictly above the graph in absolute $U$](/projects/proof-atlas/se2-articles/#physical_rotating_barrier). The gap persists through every turn: the [longitudinal bound](/projects/proof-atlas/se2-articles/#all_period_barrier_deficit) leaves a positive margin even when the transverse phase vanishes.

<span id="rotating-target-regions"></span>The signs of $U$ and $W$ divide the region above the graph into [four connected pieces](/projects/proof-atlas/se2-articles/#strict_region_partition). At each fixed nonzero heading there are [two open convex components in the physical plane](/projects/proof-atlas/se2-articles/#plane_sheet_components). Within each piece, a target is specified by $V$, the magnitude of $W$, and the positive gap above the graph. Taking logarithms of the last two gives [three unrestricted real coordinates](/projects/proof-atlas/se2-articles/#signed_region_coordinates). <span id="regular-ray-base"></span>Each piece contains a [target with exactly one regular rotating source](/projects/proof-atlas/se2-articles/#four_regular_ray_bases). <span id="ray-collar"></span>On each signed ray, [the count changes from zero to one](/projects/proof-atlas/se2-articles/#signed_collar_count) as the radius magnitude passes the separatrix value. Until the first join, this path has completed [no full period](/projects/proof-atlas/se2-articles/#signed_collar_period_zero). A [single radial width](/projects/proof-atlas/se2-articles/#compact_ray_collar) works across any compact set of admissible headings.

<span id="exterior-radial-crossing"></span>**How far out must a ray go to cross the separatrix?** If $v=0$, the ray enters the strict region precisely [beyond the radius $\mathcal F(0,w)/u$](/projects/proof-atlas/se2-articles/#physical_axial_ray). For the other directions write $V=Rv$ with $v>0$ and let $b=u/v$. For $b\ge w$, the gap between the ray $bV$ and the boundary height starts negative and [increases strictly](/projects/proof-atlas/se2-articles/#exterior_gap_rate). Already at $V=2+w^2$ the [height is below $wV$](/projects/proof-atlas/se2-articles/#height_lt_asymptotic_line), even when the ray is parallel to the asymptote. Thus there is [exactly one transverse crossing](/projects/proof-atlas/se2-articles/#exterior_radial_crossing). The gap is positive beyond it. <span id="boundary-asymptote"></span>At large $V$, the boundary approaches $w(V-1)$ and its tangent slope approaches $w$. [Both errors are of order $V e^{-2V}$](/projects/proof-atlas/se2-articles/#height_slope_asymptote).

<span id="minimum-radial-slope"></span>**Which rays reach the boundary?** Let $\sigma$ be the least slope of a line from the origin to the separatrix graph. A [finite interval contains every point of sufficiently low slope](/projects/proof-atlas/se2-articles/#ray_slope_trap), so this minimum is attained. Below it every ray lies strictly below the graph. At the minimum the [tangent line passes through the origin](/projects/proof-atlas/se2-articles/#unique_radial_tangent) at [one contact radius](/projects/proof-atlas/se2-articles/#radial_contact_exact), with [one separatrix source per target](/projects/proof-atlas/se2-articles/#ray_threshold_contact). For $\sigma<b<w$, there are [exactly two transverse crossings](/projects/proof-atlas/se2-articles/#radial_intermediate_exact). The ray lies above the graph precisely between them. The [contact radius and minimum slope vary real-analytically with heading magnitude](/projects/proof-atlas/se2-articles/#radial_tangency_analytic): the tangent intercept has derivative $-V\mathcal F_{VV}<0$ at contact.

<span id="separatrix-curvature-sign"></span>**A shorter proof of the curvature sign.** In the fixed-heading convexity lemma, the sign of the second derivative of the radial coordinate uses the inequality

$$
G(x)=x\cosh x+2x-3\sinh x>0\qquad(x>0).
$$

It follows from three differentiations. The function and its first two derivatives vanish at zero, and

$$
G'(x)=x\sinh x-2\cosh x+2,\qquad
G''(x)=x\cosh x-\sinh x,\qquad
G^{(3)}(x)=x\sinh x>0.
$$

Strict increase from zero gives positivity of the second derivative, then the first derivative, then the function itself. Set $x=2P$ and $H=P\coth P-1$. The double-angle formulas give

$$
\sinh^2 P\,(H'-2H\coth P)=-\tfrac12G(2P)<0.
$$

This proves the interior bracket sign used in the curvature calculation. It makes the boundary slope strictly increasing for positive radii. Evenness then gives [strict convexity on the full signed axis](/projects/proof-atlas/se2-articles/#signed_height_strict_convex). The [slope from the origin](/projects/proof-atlas/se2-articles/#ray_slope_branches) decreases to its unique minimum and increases after it. [Hyperbolic inequality](/projects/proof-atlas/se2-articles/#hyperbolic_deficit_pos) · [Radial bracket sign](/projects/proof-atlas/se2-articles/#radial_bracket_neg).

</details>

<details markdown="1">
<summary>Why a return to the same point forces rotation</summary>

<span id="pure-orientation-return"></span>**Why a return to the same spatial point forces pure rotation.** Let $a,b$ be the conserved spatial momenta and $u=a\cos\theta+b\sin\theta$ the translational control. The Hamilton equations give

$$
\frac{d}{dt}(ax+by)=u^2 .
$$

The projection is nondecreasing. When the spatial endpoints coincide, its endpoint values agree, so it is constant throughout the interval. Its derivative gives $u=0$ in the interior, and continuity includes both endpoints. Unit energy gives nonzero angular speed. Differentiating the zero control at one interior time gives a second linear equation for $a,b$. The two rows form a rotation matrix, hence $a=b=0$. Angular momentum is then constant, with value $+1$ or $-1$. For any nonzero lifted displacement $\Theta=\theta+2\pi\ell$, the time is $\lvert\Theta\rvert$ and the paper’s rotation sign is $-\operatorname{sgn}\Theta$. Lean also checks that the stated determinant expression is positive for every positive time. The pendulum-chart proof below derives the full determinant under its stated family hypotheses. [Momentum projection](/projects/proof-atlas/se2-articles/#projection_rate) · [Vanishing control](/projects/proof-atlas/se2-articles/#return_control_zero) · [Spatial momenta](/projects/proof-atlas/se2-articles/#return_spatial_momenta_zero) · [Lifted heading](/projects/proof-atlas/se2-articles/#return_rotation_lift) · [Flight time and sign](/projects/proof-atlas/se2-articles/#lift_time_sign) · [Determinant positivity](/projects/proof-atlas/se2-articles/#rotation_determinant_positive).

<span id="pure-orientation-minimizers"></span>**Which rotations minimize?** For any horizontal path returning to the same spatial point, write $u$ for translation and $\omega$ for angular velocity. Its length satisfies

$$
L=\int_0^T\sqrt{u^2+\omega^2}\,dt
\;\ge\;\int_0^T\lvert\omega\rvert\,dt
\;\ge\;\left\lvert\int_0^T\omega\,dt\right\rvert .
$$

At fixed lifted heading, a constant angular control with zero translation attains the bound. Comparing the lifts of the principal heading gives winding zero as a shortest lift. At $\theta=\pi$, winding $-1$ ties it; these are the only two minimizing sources there. At the identity the minimum length is zero, so every positive-time unit-speed source has larger length. [Length bound](/projects/proof-atlas/se2-articles/#lift_length_bound) · [Shortest lifts](/projects/proof-atlas/se2-articles/#shortest_heading_lifts) · [Fixed-lift minimum](/projects/proof-atlas/se2-articles/#least_return_length) · [Minimum over all lifts](/projects/proof-atlas/se2-articles/#minimizing_return_windings) · [Minimizing sources](/projects/proof-atlas/se2-articles/#rotation_source_minimizes_iff) · [Identity](/projects/proof-atlas/se2-articles/#identity_no_positive_minimum).

<span id="rotation-spatial-variation"></span>**The spatial part of the rotation determinant.** Fix the flight time $T$ and vary the two conserved spatial momenta. Assume the lifted heading depends jointly continuously on momentum and time, and equals $\sigma t$ at zero momentum, with $\sigma=\pm1$. In the spatial velocity each trigonometric coefficient is multiplied by a momentum component. At zero momentum the derivative therefore uses only the value of that coefficient. Writing $v(t)=(\cos t,\sigma\sin t)$, the spatial derivative is the Gram matrix

$$
G(T)=\int_0^T v(t)v(t)^{\mathsf T}\,dt,
\qquad \det G(T)=\frac{T^2-\sin^2 T}{4}.
$$

It is positive for every positive flight time. The unit-energy equation also bounds the change in angular speed by the square of the sum of the absolute spatial momenta; integrating gives the same bound times elapsed time for the change in heading. These results concern Cartesian spatial momenta at fixed time. The full determinant stated in the paper uses the pendulum coordinates and a variable flight time. [Product at zero momentum](/projects/proof-atlas/se2-articles/#linear_times_continuous) · [Spatial derivative](/projects/proof-atlas/se2-articles/#spatial_projection_derivative) · [Gram determinant](/projects/proof-atlas/se2-articles/#spatial_momentum_determinant) · [Positive determinant](/projects/proof-atlas/se2-articles/#spatial_momentum_regular) · [Speed estimate](/projects/proof-atlas/se2-articles/#angular_speed_quadratic) · [Heading estimate](/projects/proof-atlas/se2-articles/#heading_quadratic_remainder).

<span id="rotation-chart-determinant"></span>**The determinant in pendulum coordinates.** At initial heading zero, the conserved spatial momenta are $p_x=\sin(\gamma/2)$ and $p_y=-c/2$. At a pure rotation the signed angular speed is $-\cos(\gamma/2)$ and its square is one. The spatial change of variables contributes $-\cos(\gamma/2)/4$; the flight-time column has zero spatial part and angular component $-\cos(\gamma/2)$. Multiplying these factors by the spatial Gram determinant gives

$$
\det D_{(\gamma,c,T)}(x,y,\theta)=\frac{T^2-\sin^2 T}{16}>0
\qquad (T>0).
$$

The Lean theorem assumes a jointly continuous heading family, the base pure rotation, the prescribed initial heading and angular velocity, and the local unit-energy heading equations with continuous angular velocity. It derives differentiability at the pure rotation. Small spatial momentum keeps angular velocity away from zero, and the quadratic heading estimate controls its variation when flight time also varies. The elapsed-time construction below supplies these inputs and proves uniqueness of the local flow. [Spatial rows](/projects/proof-atlas/se2-articles/#chart_spatial_differentiable) · [Signed change of variables](/projects/proof-atlas/se2-articles/#rotation_chart_determinant) · [Angular row](/projects/proof-atlas/se2-articles/#chart_heading_differentiable) · [Energy estimate](/projects/proof-atlas/se2-articles/#unit_energy_chart_det) · [Sign along the flight](/projects/proof-atlas/se2-articles/#rotation_speed_sign) · [Full determinant](/projects/proof-atlas/se2-articles/#hamiltonian_family_chart_det).

<span id="pure-rotation-flow"></span>**Constructing the flow from elapsed time.** Fix the conserved spatial momenta $a,b$ near zero and write $u(h)=a\cos h+b\sin h$. In this neighborhood the unsigned angular speed is positive. Elapsed time in the positive direction is

$$
W(h)=\int_0^h\frac{ds}{\sqrt{1-u(s)^2}} .
$$

Since the integrand is at least one, $W$ expands angle differences, is strictly increasing, and takes every real value. Its inverse is jointly continuous in momentum and time. Writing the sign of the angular velocity as $\sigma=\pm1$, the heading is $W^{-1}(\sigma t)$. Differentiating gives the angular velocity and its Hamilton equation. Integrating the two spatial velocities gives the position. Conversely, along any unit-energy solution with the same momenta and initial sign, the derivative of elapsed time with respect to flight time is $\sigma$. This recovers the same heading and position. Lean uses a positive extension of the square root outside the small-momentum neighborhood. Inside it the integrand above is exact. The determinant theorem now applies to this constructed endpoint for either pure rotation and every positive flight time. [Clock derivative](/projects/proof-atlas/se2-articles/#clock_derivative) · [Expansion](/projects/proof-atlas/se2-articles/#clock_expands) · [Bijection](/projects/proof-atlas/se2-articles/#clock_bijective) · [Joint continuity](/projects/proof-atlas/se2-articles/#inverse_joint_continuous) · [Inverse derivative](/projects/proof-atlas/se2-articles/#inverse_rate) · [Heading equation](/projects/proof-atlas/se2-articles/#flow_heading_rate) · [Unit energy](/projects/proof-atlas/se2-articles/#flow_energy) · [Angular acceleration](/projects/proof-atlas/se2-articles/#flow_angular_acceleration) · [Spatial equations](/projects/proof-atlas/se2-articles/#flow_spatial_rate) · [Heading uniqueness](/projects/proof-atlas/se2-articles/#flow_heading_unique) · [Spatial uniqueness](/projects/proof-atlas/se2-articles/#flow_spatial_unique) · [Endpoint regularity](/projects/proof-atlas/se2-articles/#pure_rotation_endpoint_det).

</details>

<details markdown="1">
<summary>Travel times at half turns and full windings</summary>

<span id="half-turn-time-spectrum"></span>**A secant proof for half-turn travel times.** For a positive radius $R$ and pair parameter $a=2n+1$, the equation $R=2aH(k_a)$ selects exactly one modulus. Here $H=(K-E)/k$, with the complete elliptic integrals written as functions of the modulus. The integral formula gives $H^{\prime}>0$, and the endpoint limits of $H$ are zero and infinity.

The identity $E^{\prime}=-H$ makes $E$ strictly concave. The tangent line at $k_a$ has value $T_a/(2a)$ at zero, since $T_a=Rk_a+2aE(k_a)$. For $b>a$, evaluate the two tangent lines at the opposite points of contact. The strict tangent inequalities give

$$
2(b-a)E(k_a)<T_b-T_a<2(b-a)E(k_b).
$$

For $b=a+2$, the bounds $1<E<\pi/2$ put the gap strictly between $4$ and $2\pi$. The upper bound for one gap and the lower bound for the next are both $4E(k_{a+2})$, proving strict increase. This argument also orders the pair times once the scalar parametrization is given. Phase classification and minimization are separate clauses of the catalogue.

Lean proofs: [modulus rates](/projects/proof-atlas/se2-articles/#modulus_rates) · [slope pos](/projects/proof-atlas/se2-articles/#slope_pos) · [radius strictMono](/projects/proof-atlas/se2-articles/#radius_strictMono) · [energy strictAnti](/projects/proof-atlas/se2-articles/#energy_strictAnti) · [energy bounds](/projects/proof-atlas/se2-articles/#energy_bounds) · [time identity](/projects/proof-atlas/se2-articles/#time_identity) · [energy secant](/projects/proof-atlas/se2-articles/#energy_secant) · [pair gap sandwich](/projects/proof-atlas/se2-articles/#pair_gap_sandwich) · [consecutive gap bounds](/projects/proof-atlas/se2-articles/#consecutive_gap_bounds) · [consecutive gaps increase](/projects/proof-atlas/se2-articles/#consecutive_gaps_increase) · [radius integral](/projects/proof-atlas/se2-articles/#radius_integral) · [radius at zero](/projects/proof-atlas/se2-articles/#radius_at_zero) · [radius at one](/projects/proof-atlas/se2-articles/#radius_at_one) · [radius bijection](/projects/proof-atlas/se2-articles/#radius_bijection) · [unique modulus](/projects/proof-atlas/se2-articles/#unique_modulus).

<span id="half-turn-radial-gaps"></span>**Travel time above the radius.** The same tangent line also gives the bounds on the time offset. Its value at modulus one is $(T_a-R)/(2a)$. Strict concavity puts this above $E(1)=1$. Its value there is below $E(k_a)<\pi/2$ because the slope is negative and $k_a<1$. Thus $R+2a<T_a<R+a\pi$.

At fixed $a$, differentiating the radius and time equations gives $dT_a/dR=k_a$. At the same positive radius, $b>a$ implies $k_b<k_a$, so the derivative of $T_b-T_a$ is negative. The secant bounds above also give both limiting gaps. As $R$ grows, the two selected moduli tend to one and both bounds tend to $4E(1)=4$. As $a$ grows at fixed $R$, the moduli tend to zero and both bounds tend to $4E(0)=2\pi$. The large-index expansion with its fifth-order remainder remains open in Lean.

Lean proofs: [energy at one](/projects/proof-atlas/se2-articles/#energy_at_one) · [energy tangent at one](/projects/proof-atlas/se2-articles/#energy_tangent_at_one) · [time offset bounds](/projects/proof-atlas/se2-articles/#time_offset_bounds) · [modulus spec](/projects/proof-atlas/se2-articles/#modulus_spec) · [modulus rate](/projects/proof-atlas/se2-articles/#modulus_rate) · [pairTime radial rate](/projects/proof-atlas/se2-articles/#pairTime_radial_rate) · [gap strictAnti radius](/projects/proof-atlas/se2-articles/#gap_strictAnti_radius) · [modulus at infinity](/projects/proof-atlas/se2-articles/#modulus_at_infinity) · [modulus at origin](/projects/proof-atlas/se2-articles/#modulus_at_origin) · [gap limit radius](/projects/proof-atlas/se2-articles/#gap_limit_radius) · [gap limit index](/projects/proof-atlas/se2-articles/#gap_limit_index).

<span id="winding-reconstruction"></span>**Reconstructing a full winding.** Take a nonzero planar target $(x,y)$ at heading zero. Write $R=\sqrt{x^2+y^2}$ and fix a winding magnitude $n\geq1$ and sign $\sigma=\pm1$. An increase of $2n\pi$ in the real Jacobi amplitude forces the flight time $T=4nK$. In the oscillating endpoint chart the half-time is $2nK$. Both midpoint signs cancel, leaving

$$
(x,y)=4nH(k)\bigl(\sigma\operatorname{sn}\psi,-\operatorname{cn}\psi\bigr).
$$

Taking the Euclidean norm gives $R=4nH(k)$, which has exactly one solution. The two normalized coordinates then determine one phase in $[0,4K)$, including when either target coordinate vanishes. Conversely these parameters give the required lifted heading and both spatial coordinates. The signed lifted heading forces $\sigma=-\operatorname{sgn}(\ell)$ and $n=\lvert\ell\rvert$, so each nonzero integer winding has exactly one such source in the displayed chart. At heading $\pi$ the same normalized-coordinate argument recovers the phase from the odd-index radius equation.

The separatrix has a different obstruction. The angle $\arcsin(\tanh u)$ increases strictly and lies in $(-\pi/2,\pi/2)$. At positive flight time the signed difference of two such angles is nonzero and has magnitude below $\pi$, excluding every multiple of $2\pi$. The regularity, cut-time and zero-winding axis clauses of the catalogue remain separate.

Lean proofs: [integral half shift](/projects/proof-atlas/se2-articles/#integral_half_shift) · [amplitude half turns](/projects/proof-atlas/se2-articles/#amplitude_half_turns) · [lifted time iff](/projects/proof-atlas/se2-articles/#lifted_time_iff) · [canonical parameters](/projects/proof-atlas/se2-articles/#canonical_parameters) · [nonzero winding parameters](/projects/proof-atlas/se2-articles/#nonzero_winding_parameters) · [half turn parameters](/projects/proof-atlas/se2-articles/#half_turn_parameters) · [separatrix angle strictMono](/projects/proof-atlas/se2-articles/#separatrix_angle_strictMono) · [separatrix heading range](/projects/proof-atlas/se2-articles/#separatrix_heading_range) · [separatrix excludes full turn](/projects/proof-atlas/se2-articles/#separatrix_excludes_full_turn) · [zero heading chart](/projects/proof-atlas/se2-articles/#zero_heading_chart) · [chart target iff](/projects/proof-atlas/se2-articles/#chart_target_iff) · [windingSource iff](/projects/proof-atlas/se2-articles/#windingSource_iff) · [unique winding source](/projects/proof-atlas/se2-articles/#unique_winding_source) · [signed source iff](/projects/proof-atlas/se2-articles/#signed_source_iff) · [unique integer winding source](/projects/proof-atlas/se2-articles/#unique_integer_winding_source).

</details>

## A three-variable inverse becomes a scalar equation

Fix a target position and heading. Away from the seam, a trial slope determines two endpoint angles and a real number $N$. A slope gives a geodesic exactly when it is admissible and $N$ is a nonnegative integer. The integer counts complete periods.

<details markdown="1">
<summary>The inverse formula and its domain</summary>

Fix $X=(x,y)\ne0$ and a strict heading. For spatial sign $\varepsilon=1$, let $z=\tan a$ and put

$$\begin{aligned}
 H&=1+z^2,& C&=x+yz,& D&=z\cos\theta-\sin\theta,\\
 d&=D^2-z^2,& U&=C^2+d,& A&=\frac{xz-y}{\sqrt H},\\
 f&=\frac{U}{2C\sqrt H},& g&=\frac{d-C^2}{2C\sqrt H},&
 m&=\frac{z^2+(U/(2C))^2}{H}.
\end{aligned}$$

**Manuscript Proposition 2.1, off the seam.** The admissible domain is exactly

$$C\ne0,\qquad\cos\theta+z\sin\theta>0,
\qquad xz-y>0,\qquad0<m<1.$$

Define the transverse coordinate $B=C/\sqrt H$. The two displayed pairs have squared norm $m$, so the endpoint amplitudes are specified by the **normalized** sine–cosine pairs

$$\begin{aligned}
 (\sin\phi_0,\cos\phi_0)&=\frac1{\sqrt m}\left(\frac z{\sqrt H},f\right),\\
 (\sin\phi_1,\cos\phi_1)&=\frac1{\sqrt m}\left(\frac D{\sqrt H},g\right).
\end{aligned}$$

Here $F(\phi\mid m)$ and $E(\phi\mid m)$ are the real incomplete elliptic integrals

$$F(\phi\mid m)=\int_0^\phi\frac{du}{\sqrt{1-m\sin^2u}},\qquad E(\phi\mid m)=\int_0^\phi\sqrt{1-m\sin^2u}\,du.$$

Their complete values are $K(m)=F(\pi/2\mid m)$ and $E(m)=E(\pi/2\mid m)$; throughout, $m=k^2$ is the parameter, not the modulus.

Equivalently, use $\phi_0=\operatorname{atan2}(z/\sqrt H,f)$ and $\phi_1=\operatorname{atan2}(D/\sqrt H,g)$, with the sine coordinate first. Choose representatives in $[0,2\pi)$, form $\psi=F(\phi_0\mid m)$ and $v_0=F(\phi_1\mid m)$, and set

$$\begin{aligned}
 w&=\mathbf1_{v_0<\psi},& \delta&=v_0-\psi+4K(m)w,\\
 Q_0&=\delta-E(\phi_1\mid m)+E(\phi_0\mid m)-4E(m)w,\\
 L(m)&=4(K(m)-E(m)),& N(z)&=\frac{A-Q_0}{L(m)}.
\end{aligned}$$

Every intersection $N(z)=n\in\mathbb Z_{\ge0}$ reconstructs the source

$$\left(\psi,\sqrt m,\sqrt m\,\delta+4n\sqrt m K(m),1\right).$$

The source phase is taken modulo $4K$; phases separated by $2K$ generally represent different covectors. Equal travel time and modulus therefore do not identify two sources. These exhaust the sources of that sign with nonzero transverse seam coordinate. Apply the same construction to $-X$ for $\varepsilon=-1$. The zero-transverse seam requires separate formulas; omitting it would lose actual sources, especially on symmetric rays.

</details>

### Why the inverse recovers the source

In the notation of the inverse formula, the endpoint equations give $f-g=B$ and $f^2-g^2=d/H$. Both pairs satisfy $f^2+z^2/H=g^2+D^2/H=m$. Solving them yields the algebraic data above. The admissibility inequalities choose the correct principal angle, positive longitudinal coordinate and real modulus. The remaining longitudinal displacement separates into a residual piece $Q_0$ and an integer number of full-period drifts $nL$.

Lean verifies the scalar inverse in both directions away from the seam. For each trial slope and integer cell, an intersection reconstructs exactly one rotating source. Conversely, each such source recovers its modulus, phase and actual period count. The proof includes phases where either cosine vanishes. [Inspect the equivalence and its hypotheses](/projects/proof-atlas/se2-articles/#intersection_iff_unique).

<details markdown="1">
<summary>How the inverse works at a seam</summary>

<span id="seam-phase-count"></span>On the zero-transverse seam, fix the positive heading, modulus and actual period cell. Lean identifies the two possible initial phases and their travel times. At the smallest admissible modulus the phases coincide, giving one source at half a period of drift beyond the cell’s lower drift. [Inspect the phase classification](/projects/proof-atlas/se2-articles/#source_cases) and [the shared radius](/projects/proof-atlas/se2-articles/#collision_radius).

<span id="short-integral-radii"></span>The two seam radii have a simple dependence on the short integral. For fixed positive half-heading sine, increasing the squared modulus increases the square root in the denominator of its integrand. The integral therefore strictly decreases. Each long radius adds an increasing period drift and subtracts twice this decreasing integral, so it increases strictly in every cell. Lean verifies the [two radius formulas](/projects/proof-atlas/se2-articles/#radii_via_integral), the [exact modulus derivative](/projects/proof-atlas/se2-articles/#short_modulus_derivative) and the [long-branch argument](/projects/proof-atlas/se2-articles/#long_increasing).

<span id="short-branch-convexity"></span>Why can a short branch reach the same radius at most twice? Its slope increases strictly with the squared modulus. If three increasing moduli gave the same radius, the two successive secant slopes would both be zero, contradicting strict convexity. This argument also gives uniqueness of any interior minimizer. For positive cell index the slope tends to positive infinity at the upper endpoint. [Read the convexity proof](/projects/proof-atlas/se2-articles/#shortRadius_strictConvex) and [the root-count argument](/projects/proof-atlas/se2-articles/#no_three_roots).

<span id="short-branch-minimum"></span>Every positive-index short branch attains its minimum at one interior modulus. Near the join, even the last segment of the short integral forces the radius slope to tend to negative infinity. At the other end the slope tends to positive infinity. By Darboux’s theorem a derivative takes every intermediate value, so the slope vanishes somewhere. Its strict increase gives exactly one such modulus. The radius decreases before it and increases after it. Both branches approach the same radius at the join, strictly above the minimum. [Inspect the minimum proof](/projects/proof-atlas/se2-articles/#exists_unique_minimum), [the two monotone intervals](/projects/proof-atlas/se2-articles/#minimum_branches) and [the bound at the join](/projects/proof-atlas/se2-articles/#minimum_below_join). Near the minimizing source there are [no physical sources just below the minimum radius, one at the minimum and two just above it](/projects/proof-atlas/se2-articles/#short_fold_neighborhood_count). Both approach the same initial phase and travel time.

<span id="seam-branch-ranges"></span>In a positive cell, write $S_n$ for the minimum and $H_n$ for the join radius. As the squared modulus increases toward the minimum, the open short branch covers $(S_n,H_n)$ once. Beyond the minimum it covers $(S_n,\infty)$ once. The open long branch covers $(H_n,\infty)$ once. In cell zero the short branch instead covers $(2Q,H_0)$ once, where $Q=\operatorname{artanh}(s)-s$. Lean also verifies that only finitely many positive cells can reach a fixed target radius. [Inspect the positive-cell bijections](/projects/proof-atlas/se2-articles/#positive_short_ranges), [the cell-zero range](/projects/proof-atlas/se2-articles/#zero_short_range) and [the finiteness bound](/projects/proof-atlas/se2-articles/#finite_cells). At the join, the [endpoint Jacobian in initial-covector coordinates is $m^2>0$](/projects/proof-atlas/se2-articles/#seam_join_physical_local), so each sufficiently close target has exactly one nearby source.

<span id="physical-seam-fiber"></span>Counting initial covectors and travel times now gives the complete zero-transverse fiber on the positive half-heading ray. Cell zero contributes one source precisely when $R>2Q$. Each positive cell contributes zero below its minimum $S_n$, one at equality and two above. At the join $H_n$, one source has the shared phase and the other lies on the increasing short branch. Summing over cells gives a finite count whose difference from $2R/L_*$ has absolute value at most four for every nonnegative radius. [Inspect the physical-source bijection](/projects/proof-atlas/se2-articles/#parameter_source_bijection), [the exact count](/projects/proof-atlas/se2-articles/#seam_count) and [the error bound](/projects/proof-atlas/se2-articles/#count_error_bound).

<span id="period-cell-bounds"></span>For targets of radius greater than two, the endpoint bounds the possible periods before the inverse equation is solved. The longitudinal displacement lies between the drifts for consecutive whole periods, and its transverse component is at most twice the modulus. Lean verifies the resulting radial band, angular and modulus bounds, and integer period cutoff for both rotation signs. [Inspect the exact cell bounds and their hypotheses](/projects/proof-atlas/se2-articles/#radial_cell_estimate).

No division by the endpoint cosines is required. Their zeros therefore do not disappear from the inverse chart. Local phase lifts handle the apparent jumps caused by the chosen amplitude representatives.

</details>

</div>

{% include se2-figure.html mode="inverse" kicker="Reconstruct and check forward" title="Explore a rotating fiber" caption="The nine-source example is recovered by the scalar chart and forward-checked at every render. The numerical search includes a separate seam chart, a travel-time bound and a finite sampling strategy. Agreement for this example is evidence for the implementation, rather than a certificate for every possible target." %}

<div class="l-body" markdown="1">

## Where a scalar intersection becomes a fold

<span id="scalar-chart-regularity"></span>At an integer intersection off the seam, the full exponential map is regular if $N_z\ne0$. When $N_z=0$, it has corank one and is a fold exactly when $N_{zz}\ne0$ under the proposition's local coordinate hypotheses. Lean checks the [first-derivative criterion](/projects/proof-atlas/se2-articles/#regular_iff_slope) and the [signed stationary determinant rate](/projects/proof-atlas/se2-articles/#stationary_chart_rate) given the local reconstruction and differentiability hypotheses. On a fixed analytic slice, a nonzero second derivative gives a [double root and a signed square coordinate](/projects/proof-atlas/se2-articles/#stationary_scalar_square), giving [zero, one or two nearby roots](/projects/proof-atlas/se2-articles/#stationary_local_counts). The fold normal form for the full endpoint map remains open in Lean.

This identifies the mechanism for a pair of sources to meet and disappear: the horizontal integer level reaches a nondegenerate extremum. It also links the inverse problem to [Article B](/articles/se2-conjugate-locus/). Classifying a singularity still needs the full coordinate and rank conditions; a low-resolution crossing detector alone cannot supply them.

## An exact count on a half-heading ray

Fix $0<\alpha<\pi/2$, write $s=\sin\alpha$, and consider

$$q_R=(R(\sin\alpha,-\cos\alpha),2\alpha),\qquad R>0.$$

Let $Q=\operatorname{artanh}(s)-s$. The manuscript defines attained short-branch thresholds $S_n$ and increasing long-branch cusp thresholds $R_n^{\rm cusp}$. **Its all-radius ray theorem states**

$$\begin{aligned}
 N_{\rm rot}(R,\alpha)={}&\mathbf1_{R>2Q}
 +2\#\{n\ge1:S_n<R\}+\#\{n\ge1:S_n=R\}\\
 &+2\#\{n\ge0:R_n^{\rm cusp}<R\}.
\end{aligned}$$

The sums are finite. The equality term at $S_n$ is essential: exactly at that threshold, the seam contributes one source. The strict inequalities at the other thresholds also belong to the statement. Their defining equations and the proof that all families are exhausted are in the full manuscript.

</div>

{% include se2-figure.html mode="ray" kicker="A theorem with boundary cases" title="Count changes along the half-heading ray" caption="This display substitutes tabulated thresholds at α = 0.35 into the count formula. Vertical connectors show neighboring values only. Exact equality values are supplied by the formula above, not by a tolerance around rounded data." %}

<div class="l-body" markdown="1">

<details markdown="1">
<summary>Which periods contribute to the ray count?</summary>

<span id="maxwell-period-root"></span>The ray-count proof first needs to know which Maxwell time belongs to each period. On the half-cell $((2n+1)K,(2n+2)K)$, the quotient $f_1/c$ decreases strictly and changes sign. At its unique zero $P_n$, the product rule gives $f_1^{\prime}(P_n)=-d(P_n)^2/c(P_n)\ne0$. Lean also checks the complementary half-period and the endpoints. Thus every positive zero is $P_n$ for its actual period $n=\lfloor p/(2K)\rfloor$. The heading determines the phase count below. [Shared quotient identity](/projects/proof-atlas/se2-articles/#hasDerivAt_f1_div_c) · [Simple root](/projects/proof-atlas/se2-articles/#simple_maxwell_root) · [Exact period](/projects/proof-atlas/se2-articles/#maxwell_period_iff).

<span id="maxwell-heading-phases"></span>At a fixed Maxwell time $p=P_n$, how many phases give heading $2\alpha$? The half-angle identity fixes one cosine level,
$$
 \mathrm{cn}(\tau)=-\frac{\mathrm{dn}(p)\tan\alpha}{k\,\mathrm{sn}(p)}.
$$
Over one full period a line of constant cosine meets the unit phase circle twice, once at tangency, or never. Writing $w=k^2\mathrm{sn}^2(p)$ gives two phases for $w>\sin^2\alpha$, one for equality and none for $w<\sin^2\alpha$. Lean counts representatives in the half-open interval $[0,4K)$, so an endpoint phase occurs only once. The radius constraint still has to be imposed to count sources at a specified target. [Physical heading equation](/projects/proof-atlas/se2-articles/#heading_cosine_iff) · [Count on the phase circle](/projects/proof-atlas/se2-articles/#cosine_phase_count) · [Exact phase count](/projects/proof-atlas/se2-articles/#ray_heading_phase_count).

<span id="maxwell-common-radius"></span>The two phases at a fixed Maxwell root have the same radius. Put $q=p-\epsilon(p)$ and $w=k^2\mathrm{sn}^2(p)$. Squaring the Maxwell equation gives $q^2\mathrm{cn}^2(p)=(1-w)\mathrm{sn}^2(p)$. This cancels the phase-dependent term in the squared spatial endpoint, leaving
$$
 R^2=4\bigl(q^2+\sin^2\alpha-w\bigr)>4\sin^2\alpha.
$$
The strict inequality follows from $(q^2-w)\mathrm{cn}^2(p)=(1-k^2)\mathrm{sn}^2(p)>0$ at a positive Maxwell root. This leaves a scalar radius equation in the modulus for each period. [Root identity](/projects/proof-atlas/se2-articles/#maxwell_root_square) · [Common radius](/projects/proof-atlas/se2-articles/#maxwell_radius_identity) · [Strict bound](/projects/proof-atlas/se2-articles/#maxwell_radius_strict).

<span id="moving-maxwell-root"></span>The modulus count has a direct proof. Write $A=\operatorname{am}(P_n)$, $p=F(A,k)$, $e=E(A,k)$ and $d=\sqrt{1-k^2\sin^2 A}$. The root equation is $G=p-e+d\tan A=0$. At the root its partial derivatives simplify to
$$
 G_A=\frac{d}{\cos^2 A},\qquad G_k=\frac{kp}{1-k^2}.
$$
The local solution stays inside the same open half-cell, where the Maxwell root is unique. Implicit differentiation therefore tracks the actual root of period $n$. Introduce the positive quantity $\lambda=-\sqrt{1-k^2}\tan A$. Substituting $A^{\prime}=-G_k/G_A$ gives
$$
 \frac{d\lambda}{dk}=\frac{k e}{\sqrt{1-k^2}\,d}>0,\qquad R=2\sqrt{\sin^2\alpha+\lambda^2}.
$$
Thus the radius increases strictly. The heading weight $w=k^2/(1+(1-k^2)/\lambda^2)$ also increases strictly, from zero to one. There is a unique $\kappa$ with $w(\kappa)=\sin^2\alpha$. As $k$ approaches one, the drift $q$ is bounded below by $K-E$, which diverges. Since $\lambda^2=q^2-w$, the radius tends to infinity. Every $R>R(\kappa)$ therefore selects exactly one modulus above $\kappa$. [Root derivative](/projects/proof-atlas/se2-articles/#maxwell_amplitude_derivative) · [Positive scale derivative](/projects/proof-atlas/se2-articles/#maxwell_branch_scale_rate) · [Physical radius](/projects/proof-atlas/se2-articles/#maxwell_physical_radius) · [Heading threshold](/projects/proof-atlas/se2-articles/#maxwell_weight_threshold) · [Exact range](/projects/proof-atlas/se2-articles/#maxwell_radius_range).

<span id="nonzero-ray-regularity"></span>Which Maxwell phases are regular? On the positive ray, the spatial component perpendicular to the ray vanishes. For a nonzero transverse source component $B$, the midpoint sine is nonzero, so the perpendicular equation forces $f_1(p)=0$. The parallel equation fixes the positive rotation sign. At such a source the reduced Jacobian is
$$
 J_2=(1-k^2)q_p\epsilon_p\,\mathrm{sn}^2(\tau)>0 .
$$
The verified relation between this Jacobian and the differential of the physical endpoint gives regularity. [Target equations](/projects/proof-atlas/se2-articles/#ray_target_iff) · [Reduced Jacobian](/projects/proof-atlas/se2-articles/#maxwell_J2_positive) · [Physical regularity theorem](/projects/proof-atlas/se2-articles/#ray_source_regular).

<span id="nonzero-ray-count"></span>For each period, let $\kappa$ be the unique modulus at which $w=\sin^2\alpha$. The transition radius is
$$
 C_n=\frac{2\sin\alpha\cos\alpha}{\sqrt{\kappa^2-\sin^2\alpha}} .
$$
For $R>C_n$ the radius selects one modulus, with exactly two midpoint phases in a full period. Both have $B\ne0$. At equality the single phase has $B=0$ and belongs to the seam count. Below the threshold there are no nonzero-transverse sources. Lean proves this for every period, every positive radius and every half-heading strictly between zero and $\pi/2$. [Exhaustion of ray sources](/projects/proof-atlas/se2-articles/#ray_source_exhaustion) · [Threshold radius](/projects/proof-atlas/se2-articles/#maxwell_threshold_radius) · [Exact count](/projects/proof-atlas/se2-articles/#maxwell_ray_count_all_radii).

<span id="long-branch-threshold"></span>At the transition, reflection of the Maxwell time gives the long seam time. Writing $s=\sin\alpha$, the squared modulus $m$ solves
$$
R_n^{\rm long}(m)=\frac{2s\cos\alpha}{\sqrt{m-s^2}} .
$$
The left side increases and the right side decreases on $(s^2,1)$. Their intersection therefore identifies the transition uniquely. A neighborhood of the long seam source contains [one source just below the cusp radius, one at the cusp and three just above it](/projects/proof-atlas/se2-articles/#cusp_physical_local_count). Both new sources [converge to the long seam source](/projects/proof-atlas/se2-articles/#cusp_physical_source_limit) in modulus, initial phase and travel time. At the transition Lean derives all three chart derivatives and verifies the [negative cubic coefficient and positive unfolding ratio](/projects/proof-atlas/se2-articles/#long_transition_chart_criterion). The [chart gives the exact physical endpoint](/projects/proof-atlas/se2-articles/#long_chart_physical_endpoint), and its signed angle is the initial rotation minus half the heading. Along the seam the [angular slope increases to first order with the longitudinal coordinate](/projects/proof-atlas/se2-articles/#long_seam_radius_unfolding) at the cusp. The smooth coordinate change off the seam and the final classification remain open in Lean. [Threshold identity](/projects/proof-atlas/se2-articles/#maxwell_threshold_long) · [Unique intersection](/projects/proof-atlas/se2-articles/#maxwell_long_equation).

<span id="full-ray-count"></span>For $0<\alpha<\pi/2$ and $R>0$, set $Q=\operatorname{artanh}(s)-s$. Let $S_n$ be the short-branch minimum for $n\ge1$ and $C_n$ the long-branch transition radius. The number of rotating sources is
$$
\mathbf{1}_{R>2Q}+2\#\{n\ge1:S_n<R\}+\#\{n\ge1:S_n=R\}+2\#\{n\ge0:C_n<R\}.
$$
The first three terms count seam sources. The final term counts the two sources away from the seam in each eligible period. At $R=C_n$ the meeting phase lies on the seam and contributes nothing to the final term. The proof counts initial phases in one full period and uses positive physical time. The spatial projection forces the positive rotation sign for this ray. [Partition](/projects/proof-atlas/se2-articles/#physical_ray_partition) · [Finite period count](/projects/proof-atlas/se2-articles/#finite_maxwell_periods) · [Rotation sign](/projects/proof-atlas/se2-articles/#ray_rotation_sign) · [Full count](/projects/proof-atlas/se2-articles/#signed_ray_count).

<span id="ray-long-crossing"></span>How many rotating sources arrive by the first Maxwell time? None for $R\le 2Q$, [one on the seam](/projects/proof-atlas/se2-articles/#ray_seam_first_count) for $2Q<R\le C_0$, and two off the seam for $R>C_0$. At the cusp itself the single seam source arrives exactly at the first Maxwell time. [Lean verifies this count for both rotation signs](/projects/proof-atlas/se2-articles/#ray_first_maxwell_count). The minimizing interpretation uses the published cut-time theorem.

<details><summary>Proof of the time comparison</summary>

[Order of the thresholds](/projects/proof-atlas/se2-articles/#ray_first_threshold_order) · [Short branch and later periods](/projects/proof-atlas/se2-articles/#ray_short_and_later_times) · [Long-branch travel time](/projects/proof-atlas/se2-articles/#ray_long_time_order) · [Scalar sign](/projects/proof-atlas/se2-articles/#ray_long_crossing) · [The off-seam pair](/projects/proof-atlas/se2-articles/#ray_off_first_window).

</details>

<span id="ordered-ray-thresholds"></span>Increasing the period by one raises the long-branch radius by the positive drift $L(m)$ at every fixed $m$. Its intersection with the decreasing critical-radius curve therefore moves to a smaller squared modulus. The critical radius there is larger. Thus $\mu_{n+1}<\mu_n$ and $C_{n+1}>C_n$. [Modulus ordering](/projects/proof-atlas/se2-articles/#transition_modulus_strictAnti) · [Radius ordering](/projects/proof-atlas/se2-articles/#transition_radius_strictMono).

<span id="ray-center-level"></span>For $R>2s$, the same comparison counts periods directly. Set $h=2s\cos\alpha/R$, $m_c=s^2+h^2$, and $q_c=F(\arctan(s/h)\mid m_c)-E(\arctan(s/h)\mid m_c)$. Then
$$
M_0=\frac{R+2q_c}{L(m_c)}-1,\qquad C_n<R\quad\Longleftrightarrow\quad n<M_0 .
$$
Each eligible nonnegative integer contributes two sources away from the seam. Their count is $2\max(0,\lceil M_0\rceil)$. When $M_0$ is an integer, the strict inequality excludes that period. [Elliptic expression](/projects/proof-atlas/se2-articles/#ray_center_integral) · [Integer criterion](/projects/proof-atlas/se2-articles/#ray_eligible_iff_level) · [Ceiling count](/projects/proof-atlas/se2-articles/#ray_ceiling_count).

<span id="signed-seam-finiteness"></span>On the target seam write the spatial point as $R(\sin\alpha,-\cos\alpha)$ and the heading as $2\alpha$. The canonical phase interval is $[0,4K)$. Interchanging its two halves sends $(x,y,\theta)$ to $(-x,y,-\theta)$, since the Jacobi sine and cosine change sign and the Jacobi function $\operatorname{dn}$ has period $2K$. Flipping the rotation sign negates both spatial coordinates. Each operation is an involution on sources. Thus all four sign choices have the same count, and the positive-ray formula proves finiteness whenever $R\ne0$ and $0<\lvert\alpha\rvert<\pi/2$. [Phase involution](/projects/proof-atlas/se2-articles/#halfTurn_phase) · [Reflected endpoint](/projects/proof-atlas/se2-articles/#halfTurn_endpoint) · [Heading reflection](/projects/proof-atlas/se2-articles/#ray_reflection_image) · [Spatial negation](/projects/proof-atlas/se2-articles/#ray_negation_image) · [Cardinality](/projects/proof-atlas/se2-articles/#ray_card_symmetries) · [Positive ray](/projects/proof-atlas/se2-articles/#positive_ray_finite) · [Both signs](/projects/proof-atlas/se2-articles/#signed_seam_finite).

</details>

<details markdown="1">
<summary>Error bounds and the small-heading limit</summary>

<span id="ray-count-error"></span>The ray count admits a bound at finite radius. Take $0<\alpha<\pi/2$, $s=\sin\alpha$, $Q=\operatorname{artanh}(s)-s$, and $R>\max(2s,2Q)$. In the paper’s squared-modulus convention let $m_c=s^2+4s^2\cos^2(\alpha)/R^2$ and $L_*=L(s^2)$. Then
$$
-4<N_{\mathrm{rot}}-2R/L_*-2R/L(m_c)<2.
$$
The two contributions each have error strictly between $-2$ and $1$. For the zero-transverse contribution, the endpoints of each fold bracket bound how many thresholds lie below the radius. A threshold equal to the radius contributes one source. For the other contribution, the incomplete longitudinal integral lies strictly between zero and one quarter of the complete drift. Rounding the resulting center level up gives the second bound, including when the count is zero. The complete-drift estimate below gives the small-heading coefficient. [Fold brackets](/projects/proof-atlas/se2-articles/#sharp_seam_error) · [Integral bound](/projects/proof-atlas/se2-articles/#ray_quarter_gap) · [Ceiling bound](/projects/proof-atlas/se2-articles/#sharp_off_seam_error) · [Full count](/projects/proof-atlas/se2-articles/#ray_bounded_count_error).

<span id="uniform-heading-asymptotic"></span>For each fixed $R>0$, the number of rotating sources grows as the inverse square of the physical heading $\theta$. The precise estimate is
$$
N_{\mathrm{rot}}(R,\theta/2)=\frac{16R(R^2+2)}{\pi(R^2+4)\theta^2}+O_R(1).
$$
A direct integral comparison makes the remainder explicit. In the paper’s parameter $m=k^2$, the complete drift is four times the integral of $m\sin^2 v/\sqrt{1-m\sin^2 v}$ over the first quadrant. The denominator lies between $1-m$ and $1$. Since the integral of $\sin^2 v$ over that quadrant is $\pi/4$, one obtains
$$
0\leq \frac{1}{\pi m}-\frac{1}{L(m)}\leq\frac{1}{\pi}.
$$
Applying this bound to both drift terms and estimating the sine of the half-heading gives an absolute count error at most $4+10R/\pi$ whenever $0<\theta/2\leq1$ and the two radius thresholds above hold. For $R$ in any interval $[r,M]$ with $r>0$, one sufficiently small heading neighborhood works for every radius, with common error bound $4+10M/\pi$. [Reciprocal drift](/projects/proof-atlas/se2-articles/#reciprocal_drift) · [Explicit error](/projects/proof-atlas/se2-articles/#small_heading_remainder) · [Uniform estimate](/projects/proof-atlas/se2-articles/#small_heading_uniform) · [Asymptotic law](/projects/proof-atlas/se2-articles/#ray_small_heading_asymptotic).

</details>

<details markdown="1">
<summary>Where the scalar equation is defined</summary>

<span id="polynomial-domain-cuts"></span>Fix a target and vary the trial slope $z$. The three linear boundary tests and the two factors $U-2C$ and $U+2C$ give one polynomial of degree at most seven. Its value is nonzero at every admissible slope. If there is any admissible slope, the polynomial therefore has at most seven distinct real roots, including when a leading coefficient vanishes. On each complementary interval the factors retain their signs, so testing one slope decides admissibility throughout that interval. Counting sources within it still requires solving $N(z)=n$. [Modulus factorization](/projects/proof-atlas/se2-articles/#modulus_factor) · [Admissibility signs](/projects/proof-atlas/se2-articles/#admissible_factor_signs) · [Degree bound](/projects/proof-atlas/se2-articles/#cut_degree) · [Nonvanishing](/projects/proof-atlas/se2-articles/#admissible_not_cut) · [Distinct cut roots](/projects/proof-atlas/se2-articles/#finite_domain_cuts) · [Interval sign test](/projects/proof-atlas/se2-articles/#admissible_on_cut_interval).

<span id="canonical-real-level"></span>At an admissible slope, take the unique canonical initial and terminal phases and follow the forward arc between them. Its time lies strictly between zero and one physical period. Longitudinal displacement increases strictly with time, so the residual displacement satisfies $0<Q_0<L(m)$. This defines $N=(A-Q_0)/L(m)$ for every admissible slope. For each nonnegative integer $n$, Lean proves that $N=n$ is equivalent to the canonical-phase intersection equation used for source reconstruction. [Strict residual range](/projects/proof-atlas/se2-articles/#residual_range) · [Integer intersection equivalence](/projects/proof-atlas/se2-articles/#intersection_iff_level).

<span id="unwrapped-forward-arc"></span>Choose amplitudes $u,v$ for the signed initial and terminal coordinates so that $0<v-u<2\pi$. The terminal amplitude can exceed $2\pi$ when the arc wraps. If a second choice represents the same endpoints, its oriented span is congruent to $v-u$ modulo $2\pi$ and lies in the same open interval. The spans therefore agree. Both amplitudes have moved by the same integer number of turns. [Full turn of the first primitive](/projects/proof-atlas/se2-articles/#first_full_shift) · [Physical forward lifts](/projects/proof-atlas/se2-articles/#residual_lifts) · [Independence of representatives](/projects/proof-atlas/se2-articles/#residual_of_lifts).

<span id="eight-slope-tests"></span>The quadratic factors can be split without solving a quadratic equation. Write $C=x+yz$, $D=z\cos\theta-\sin\theta$ and $H_1=\cos\theta+z\sin\theta$. Rotation preserves length, so $D^2+H_1^2=1+z^2$. Substituting this identity in $U=C^2+D^2-z^2$ gives
$$
U\pm2C=(C\pm1)^2-H_1^2.
$$
The seven potential cuts are consequently the zeros of $C$, $H_1$, $xz-y$, and the four affine functions $C\pm1\pm H_1$ with independent signs. If a factor vanishes identically, the admissible domain is empty. Otherwise each nonconstant factor $a+bz$ contributes the candidate $-a/b$. Discard constant factors and merge equal candidates. Test one midpoint between each pair of successive candidates and one point on each exterior interval. If there are no candidates, test zero. At most eight slope tests suffice for the entire admissible domain. For example, the target $(x,y,\theta)=(1/2,0,\pi/2)$ has $C=1/2$, $H_1=z$, and $xz-y=z/2$. The sign tests give exactly $1/2<z<3/2$. Both endpoints are excluded. The number of integer intersections of the elliptic level function within an admissible interval requires a separate argument. [Affine factorization](/projects/proof-atlas/se2-articles/#affine_cut_product) · [Empty domain](/projects/proof-atlas/se2-articles/#degenerate_cut_empty) · [Exact cut set](/projects/proof-atlas/se2-articles/#affine_cut_roots) · [Sign intervals](/projects/proof-atlas/se2-articles/#admissible_between_affine_cuts) · [Eight-test bound](/projects/proof-atlas/se2-articles/#test_count) · [Test construction](/projects/proof-atlas/se2-articles/#finite_sign_tests) · [Worked example](/projects/proof-atlas/se2-articles/#right_angle_domain) · [Admissibility criterion](/projects/proof-atlas/se2-articles/#admissible_test_iff).

<span id="compact-slope-enclosure"></span>Why can a bounded-modulus sequence of slopes approach a zero of $C$ only on the seam? Put $H_1=\cos\theta+z\sin\theta$. Clearing the denominator in $m\le M$ gives
$$
4C^2z^2+(C^2+D^2-z^2)^2\le 4C^2M(1+z^2).
$$
At $C=0$ this forces $D^2=z^2$. The rotation identity gives $H_1^2=1$, and the closed forward half-plane selects $H_1=1$. For $\sin\theta\ne0$, the half-angle formula now gives $z\cos(\theta/2)=\sin(\theta/2)$. Thus $C=0$ would put the target on the excluded seam.

The two circle equations give $z^2,D^2\le M(1+z^2)$. In particular $M<1$ bounds the slope and keeps the terminal heading inside its forward half-plane. These inequalities, the cleared modulus inequality, $H_1\ge0$, and a positive floor on longitudinal displacement define a compact set of admissible slopes. Any continuous inverse level whose superlevel satisfies the displacement and modulus estimates therefore has a compact superlevel at this fixed target. The oriented amplitude formula below proves this continuity for the physical level. [Seam collision](/projects/proof-atlas/se2-articles/#collision_on_seam) · [Circle bounds](/projects/proof-atlas/se2-articles/#boundedSlope_of_admissible) · [Admissibility at limits](/projects/proof-atlas/se2-articles/#admissible_of_boundedSlope) · [Compact enclosure](/projects/proof-atlas/se2-articles/#compact_boundedSlopes) · [Superlevel criterion](/projects/proof-atlas/se2-articles/#compact_slope_superlevel).

<span id="physical-superlevel-bounds"></span>Fix $\ell>0$. At an admissible slope with $N\ge\ell$ and target radius $R$, the residual bound gives
$$
\ell L(m)\le A-Q_0<A\le R.
$$
The final inequality follows by projecting the target displacement onto a unit vector. Since $L(m)$ tends to infinity as $m$ tends to one, a common bound on $R$ gives one cap $M<1$ with $m<M$ at every such slope. For a fixed nonzero strict heading, the canonical arc realizes $\theta$, so $\sin^2(\theta/2)\le m$. Monotonicity of the drift gives the positive displacement floor $A>\ell L(\sin^2(\theta/2))$. These bounds and continuity across the phase cuts put every positive physical superlevel in the compact enclosure. [Projection bound](/projects/proof-atlas/se2-articles/#physical_level_bounds) · [Heading bound](/projects/proof-atlas/se2-articles/#physical_half_heading) · [Displacement floor](/projects/proof-atlas/se2-articles/#physical_displacement_floor) · [Uniform modulus cap](/projects/proof-atlas/se2-articles/#physical_modulus_cap) · [Fixed-target compactness](/projects/proof-atlas/se2-articles/#compact_physical_superlevel).

<span id="continuity-across-phase-cuts"></span>Write $q_k(u)=F(k,u)-E(k,u)$ for the difference of the incomplete elliptic integrals. The physical residual is
$$
Q_0=q_k(v)-q_k(u)=\int_u^v\frac{k^2\sin^2 w}{\sqrt{1-k^2\sin^2 w}}\,dw.
$$
The integrand is periodic, so simultaneous full turns of both endpoints preserve the integral. Near a given unit circle pair, rotate the coordinates until that pair is $(1,0)$. The rotated cosine stays positive nearby and the inverse sine of the rotated sine gives a continuous angle there. Apply this construction at both endpoints. Their span stays strictly between zero and one turn on a neighborhood, so these local formulas compute the physical residual even across a cut of the canonical representatives.

Lean consequently proves continuity of the physical level for any continuous family of admissible targets and slopes. For a fixed strict off-seam target, each positive superlevel is compact. It remains compact on each admissible component, since that component is closed relative to the admissible domain. In fact, for every positive threshold each component contains a slope below it. Otherwise the entire nonempty open component would be compact. Joint analyticity of the physical level is proved below. [Residual integral](/projects/proof-atlas/se2-articles/#arc_density) · [Full-turn invariance](/projects/proof-atlas/se2-articles/#arc_shift) · [Smooth primitive](/projects/proof-atlas/se2-articles/#arc_smooth) · [Local angle chart](/projects/proof-atlas/se2-articles/#localLift_spec) · [Continuity for families](/projects/proof-atlas/se2-articles/#continuous_physical_family) · [Slope continuity](/projects/proof-atlas/se2-articles/#continuous_slopeLevel) · [Compact superlevel](/projects/proof-atlas/se2-articles/#physical_superlevel_compact) · [Open domain](/projects/proof-atlas/se2-articles/#slopeDomain_open) · [Component compactness](/projects/proof-atlas/se2-articles/#physical_component_compact) · [Small levels on each component](/projects/proof-atlas/se2-articles/#component_not_constant_positive) · [Conditional finite level set](/projects/proof-atlas/se2-articles/#finite_component_of_analytic).

</details>

<details markdown="1">
<summary>Why positive-period counts stay finite</summary>

<span id="uniform-positive-period-fibers"></span>**Uniform finiteness of positive-period sources.** Fix a compact family of off-seam targets with strict nonzero heading. A single natural number bounds the number of canonical rotating sources reaching any one target in the family, across both rotation signs and all positive periods.

The analytic step has a short fixed-interval proof. Substitute $t=au$ in the incomplete elliptic integrals, where $a$ is the signed amplitude. The path $u\mapsto-k^2\sin^2(au)$ has uniform norm at most $k^2<1$ on $[0,1]$. The binomial series therefore defines an analytic function of this path for either exponent $-1/2$ or $1/2$. The sine path itself depends analytically on $a$, by the exponential series. Integration is a continuous linear functional. Multiplying its value by $a$ recovers the oriented integral, including at zero and negative amplitudes. Both primitives are thus jointly analytic in modulus and amplitude. Local angle lifts carry this regularity across the apparent phase cuts to the physical period level.

At a root of positive integer level $n$, some finite slope derivative of $N-n$ must be nonzero. Otherwise the identity theorem would make the level constant on its component, contrary to compactness of its positive superlevel. That derivative stays nonzero on a product neighborhood. Repeated Rolle bounds each nearby target fiber there by the derivative order. Finitely many such neighborhoods cover the compact marked root graph. Finally, the rotation sign and initial-angle slope distinguish physical sources in each fiber. This gives an existential bound. The proof covers positive actual periods on the stated off-seam domain. [Regularity through phase cuts](/projects/proof-atlas/se2-articles/#level_chart_regularity) · [First nonzero derivative](/projects/proof-atlas/se2-articles/#finite_root_order) · [Smooth physical level](/projects/proof-atlas/se2-articles/#coordinate_level_smooth) · [Analyticity transfer](/projects/proof-atlas/se2-articles/#coordinate_level_analytic) · [Smooth slope derivatives](/projects/proof-atlas/se2-articles/#partial_jet_smooth) · [Open family domain](/projects/proof-atlas/se2-articles/#family_domain_open) · [Continuous slope derivatives](/projects/proof-atlas/se2-articles/#continuous_physical_jet) · [Uniform Rolle bound](/projects/proof-atlas/se2-articles/#uniform_cells_of_slice_analytic) · [Reduction to elliptic primitives](/projects/proof-atlas/se2-articles/#signed_uniform_of_primitives) · [Analytic sine path](/projects/proof-atlas/se2-articles/#sinePath_analytic) · [Binomial radius](/projects/proof-atlas/se2-articles/#path_binomial_radius) · [Analytic path power](/projects/proof-atlas/se2-articles/#path_power_analytic) · [Pointwise power identity](/projects/proof-atlas/se2-articles/#path_power_apply) · [Uniform norm bound](/projects/proof-atlas/se2-articles/#argument_small) · [Linear averaging](/projects/proof-atlas/se2-articles/#average_apply) · [Analytic rescaled integral](/projects/proof-atlas/se2-articles/#rescaled_power_analytic) · [Oriented integral identity](/projects/proof-atlas/se2-articles/#rescaled_power_eq) · [Both elliptic integrals](/projects/proof-atlas/se2-articles/#incomplete_analytic) · [Analytic physical level](/projects/proof-atlas/se2-articles/#physical_level_analytic) · [Signed slope bound](/projects/proof-atlas/se2-articles/#signed_positive_slope_count) · [Physical source correspondence](/projects/proof-atlas/se2-articles/#physical_source_hits) · [Injection of sources](/projects/proof-atlas/se2-articles/#signed_source_injection) · [Uniform physical source bound](/projects/proof-atlas/se2-articles/#uniform_positive_sources).

<span id="compact-family-root-graph"></span>Let the target vary continuously over a compact parameter space of strict nonzero headings off the seam. The displacement floor $\ell L(\sin^2(\theta/2))$ varies continuously and stays positive. The radius is bounded above, so a single modulus cap $M<1$ works across the family. The slope bound $z^2\le M/(1-M)$ puts every superlevel trial in a common compact interval. The closed enclosure in the product of that interval with the parameter space lies inside the admissible domain. Joint continuity now gives compactness of the positive superlevel in slope and target together.

Take the graph of $N$ on the superlevel $N\ge1$. Restrict its last coordinate to the positive integers. Since the integers are closed and discrete, the resulting root graph is compact with its actual period labels retained, and only finitely many labels occur. Adjoining the two choices of rotation sign and mapping $z$ to $\arctan z$ gives the marked graph in the angle coordinates of the paper. For a nonempty family the proof also recovers the strict period cutoff from its maximum radius and minimum absolute half-heading sine.

Suppose that around each marked root there is a slope interval and a target neighborhood where some slope derivative of order $j$ stays nonzero and the lower derivatives are continuous. Repeated Rolle bounds the number of roots in that interval by $j$. A finite cover gives one bound for all targets and period labels. Summation over the finite set of attained labels then bounds the total number of positive-index slopes. The finite-order argument supplies these neighborhoods for the physical level. [Strict headings](/projects/proof-atlas/se2-articles/#half_mem) · [Physical level](/projects/proof-atlas/se2-articles/#level_eq) · [Joint continuity](/projects/proof-atlas/se2-articles/#continuous_level) · [Compact enclosure](/projects/proof-atlas/se2-articles/#compact_enclosure) · [Joint superlevels](/projects/proof-atlas/se2-articles/#compact_superlevel) · [Marked roots](/projects/proof-atlas/se2-articles/#compact_roots) · [Extremal bounds](/projects/proof-atlas/se2-articles/#uniform_physical_bounds) · [Finite period labels](/projects/proof-atlas/se2-articles/#finite_period_labels) · [Uniform cover](/projects/proof-atlas/se2-articles/#uniform_roots_of_local_bounds) · [Rolle charts](/projects/proof-atlas/se2-articles/#uniform_cell_bound_of_rolle) · [Sum over periods](/projects/proof-atlas/se2-articles/#uniform_total_from_cells) · [Source correspondence](/projects/proof-atlas/se2-articles/#root_iff_source) · [Sum over signs](/projects/proof-atlas/se2-articles/#signed_total_from_cells) · [Both signs and angle coordinates](/projects/proof-atlas/se2-articles/#signed_angle_roots_compact).

<span id="positive-period-cutoff"></span>Let $R$ be the spatial radius and $n$ the actual period index. The endpoint heading $\theta$ is the difference of two angles in $[-\arcsin k,\arcsin k]$, so $s=\lvert\sin(\theta/2)\rvert\leq k$. Each complete period contributes longitudinal drift $L(k^2)$. A nonzero heading forces a strictly positive residual contribution, and the longitudinal displacement is at most $R$. Since the drift increases with the modulus, this gives $n<R/L(s^2)$ for either rotation sign, including at small radius. In particular, $R\leq L(s^2)$ excludes every positive index.

For a fixed index, a compact superlevel of a real analytic function on an open connected interval has a finite level set at that level. Otherwise the identity theorem would make the function constant there, making the entire open interval compact. For families, repeated Rolle gives at most $j$ distinct roots on an interval where the derivative of order $j$ stays nonzero and the lower derivatives are continuous. A finite cover then sums local bounds over a compact joint root set. Lean checks these arguments under the stated hypotheses. Fixed-target component compactness is verified. The compact root graph for target families is also verified below. The uniform positive-period fiber proof supplies the local derivative bounds. [Heading bound](/projects/proof-atlas/se2-articles/#half_heading_modulus) · [Strict cutoff](/projects/proof-atlas/se2-articles/#actual_period_strict) · [Excluded indices](/projects/proof-atlas/se2-articles/#no_positive_period_below_drift) · [Analytic level set](/projects/proof-atlas/se2-articles/#finite_analytic_level) · [Repeated Rolle](/projects/proof-atlas/se2-articles/#rolle_root_bound) · [Uniform finite cover](/projects/proof-atlas/se2-articles/#uniform_fiber_of_local_bounds).

<span id="period-zero-bounds"></span>Every rotating source of actual index zero satisfies $R\leq t<R+2\pi$. For the lower bound, project the trajectory onto its final displacement and apply the mean value theorem. For the upper bound, the residual phase advances by less than one period, so the increment of the Jacobi epsilon function is less than $4E\leq2\pi$. The initial vertical momentum also satisfies $\lvert c\rvert\leq2/\lvert\sin(\theta/2)\rvert$ for nonzero strict heading. Controlling accumulation at the energy-one boundary is a further step in the off-seam finiteness proof. [Displacement](/projects/proof-atlas/se2-articles/#rotating_radius_le_time) · [Travel time](/projects/proof-atlas/se2-articles/#zero_period_time_bounds) · [Initial momentum](/projects/proof-atlas/se2-articles/#initial_vertical_bound).

<span id="seam-uniform-bound"></span>**A uniform bound along the target seam.** Let $R>0$ be the spatial radius, let $s=\sin(\lvert\theta\rvert/2)$ and write $L_{\ast}=L(s^2)>0$ for the drift in the manuscript’s squared-modulus convention. The exact ray count implies the elementary bound

$$
N_{\mathrm{rot}}\le 2\left\lceil\frac{2R}{L_{\ast}}\right\rceil-1.
$$

To see this, set aside the zero-transverse contribution of period zero, which is at most one. For each positive period $n$, label its zero-transverse contribution by $j=2n$. Even at equality with the minimum radius, a contribution requires $nL_{\ast}<R$ and has size at most two. Label the nonzero-transverse pair of period $n\ge0$ by $j=2n+1$. Its transition radius exceeds $(n+1/2)L_{\ast}$, so it too requires $j<2R/L_{\ast}$. The labels are distinct positive integers. There are exactly $\lceil2R/L_{\ast}\rceil-1$ possible labels, including when $2R/L_{\ast}$ is an integer. Each contributes at most two sources. Spatial negation and reflection preserve the count.

On any compact family contained in the target seam with nonzero radius and strict nonzero heading, take the maximum radius and the positive minimum drift to obtain a single bound. Lean checks the signed count, the two threshold inequalities and the uniform positive-period bound on compact families off the seam. Lean now proves the [disjoint label count](/projects/proof-atlas/se2-articles/#period_label_capacity) and the [weighted bound](/projects/proof-atlas/se2-articles/#weighted_seam_bound) for a positive integer cutoff. The [finite period sets](/projects/proof-atlas/se2-articles/#period_set_bound) and [real thresholds](/projects/proof-atlas/se2-articles/#threshold_seam_ceiling) give the ceiling for the [actual rotating fiber](/projects/proof-atlas/se2-articles/#physical_seam_ceiling). The proof covers [both signs](/projects/proof-atlas/se2-articles/#signed_seam_ceiling) and [compact families contained in the seam](/projects/proof-atlas/se2-articles/#compact_seam_ceiling). Uniform control of the full fiber on families crossing the seam remains open in Lean. [Uniform-finiteness statement and proof records](/projects/proof-atlas/se2-articles/#statement-inversion_counts_se2-prop-uniform-finite)

</details>

## Large distance, fixed angles

The far-field theorem fixes $a_0,b_0\in(-\pi/2,\pi/2)$ with $\theta=a_0-b_0\ne0$. Put

$$q_R=(R(\sin a_0,-\cos a_0),\theta),\qquad
m_*=\max(\sin^2a_0,\sin^2b_0),\quad L_*=4(K(m_*)-E(m_*)).$$

For sufficiently large $R$, the manuscript states

$$\nu_2(q_R)=\frac{4R}{L_*}+O(1).$$

<span id="symmetric-far-field"></span>On the symmetric ray with fixed positive half-heading, the count eventually differs from $4R/L_*$ by less than six. To see why, put $x=1/R$. The selected squared modulus changes by a constant times $x^2$, so the reciprocal drift has derivative zero at $x=0$. Multiplying its change by $R$ therefore gives an error tending to zero. [Read the count proof](/projects/proof-atlas/se2-articles/#symmetric_far_field_count).

The constants depend on the fixed angles. The onset radius is not given effectively, and no uniform estimate toward the angle boundaries is asserted. The generic off-symmetric case has an eventual floor formula in the two component maxima; the symmetric half-heading ray must include its seam fiber separately.

At a fixed strict heading, the manuscript gives three large-radius laws for the zero-winding count. It grows linearly in interior directions, grows like $R/\log R$ on the boundary, and equals one in exterior directions. <span id="exterior-gap-threshold"></span>In exterior directions the gap $g=|Wv|-|u|$ is positive. At and above $R=|W|/g$, the ray lies strictly below the separatrix height. This [excludes separatrix sources](/projects/proof-atlas/se2-articles/#exterior_target_no_separatrix) and [rotating sources](/projects/proof-atlas/se2-articles/#exterior_target_source_exclusions), whose endpoints lie strictly above that height. The straight line and pure turn [also miss the target](/projects/proof-atlas/se2-articles/#exterior_target_no_equilibrium). Each [nonzero winding on the exterior ray](/projects/proof-atlas/se2-articles/#exterior_regular_nonzero_windings) has one regular oscillating source at every positive radius. On the symmetric interior line, [Lean verifies the rotating-source count](/projects/proof-atlas/se2-articles/#statement-inversion_counts_se2-thm-directions).

<span id="exterior-period-bound"></span>How many full periods can a rotating geodesic complete before it reaches an exterior target? Let $q$ be the accumulated drift, $b=\lvert U\rvert/\lvert V\rvert$ and $w=\lvert W\rvert$. The endpoint equations give $wq\le\lvert U\rvert=b\lvert V\rvert<b(q+1)$. Thus $q<b/(w-b)$ whenever $0<b<w$. Each full period adds a positive minimum drift fixed by the heading, giving a [strict upper bound on the period index](/projects/proof-atlas/se2-articles/#exterior_period_bound). The endpoint inequalities also [restrict arrival to the first half of that period](/projects/proof-atlas/se2-articles/#exterior_first_half).

<span id="exterior-sector"></span>At $|W|=3/4$ and $|U|\le |V|/2$, a rotating geodesic reaches the target [before its first quarter period](/projects/proof-atlas/se2-articles/#exterior_sector_first_quarter). A completed period would already consume more drift than the endpoint allows. In this sector the [rotating endpoint is regular](/projects/proof-atlas/se2-articles/#exterior_sector_regular) for both spatial signs. The manuscript also gives a unique zero-winding minimizer using the optimal synthesis.

<span id="boundary-level-count"></span>On the boundary rays, [separatrix sources are excluded](/projects/proof-atlas/se2-articles/#boundary_heading_no_separatrix) once $R\ge 4+2W^2$. The [two equilibrium classes](/projects/proof-atlas/se2-articles/#boundary_heading_no_equilibria) are excluded for every positive radius. For $R>2$, [one real coordinate covers all admissible boundary slopes](/projects/proof-atlas/se2-articles/#boundary_real_chart). Each [nonnegative integer intersection](/projects/proof-atlas/se2-articles/#boundary_source_bijection) represents a geodesic with that period index. The level [tends to $-1/2$ on the left and zero on the right](/projects/proof-atlas/se2-articles/#boundary_endpoint_limits). At large radius it approaches both limits from above and reaches a positive maximum. If that maximum is the only stationary point, [the exact count follows](/projects/proof-atlas/se2-articles/#boundary_count_from_stationarity). Uniqueness remains open in Lean.

<details markdown="1">
<summary>The limiting roots at large distance</summary>

<span id="ray-profile"></span>**A quadratic for the limiting roots.** Write $u=\sin^2 a_0$, $v=\sin^2 b_0$, $d=\lvert v-u\rvert$ and $m_{\ast}=\max(u,v)$. On a generic ray $d>0$. At a nonzero transverse coordinate $B$, the limiting modulus has the exact deficit

$$
m_0(B)-m_{\ast} = \frac{(B^2-d)^2}{4B^2}.
$$

Thus the reciprocal-drift profile reaches its maximum at exactly two points, $B=\pm\sqrt d$. At either point the modulus has second derivative $2$, and the profile has curvature $-2L^{\prime}(m_{\ast})/L(m_{\ast})^2$. The full level equation has a short algebraic solution. At excess $e=m_0(B)-m_{\ast}\ge0$, the possible absolute coordinates are $\sqrt{d+e}-\sqrt e$ and $\sqrt{d+e}+\sqrt e$. They coincide at $e=0$. For $0<e<1-m_{\ast}$ the two radii yield four distinct signed coordinates in the limiting domain.

At finite radius the signed boundary equation retains the cosine signs at both endpoints. Its four solutions eventually delimit two nonempty open intervals, one on either side of zero. For the actual normalized level, the forward residual satisfies $0<Q_0<L(m_R)$. This gives the uniform error estimate

$$
0<\frac{\sqrt{1-(B/R)^2}}{L(m_R(B))}-\frac{N_R(B)}{R}<\frac1R.
$$

Lean proves that the normalized physical levels converge uniformly in value to $1/L(m_0)$ on every compact subset of the regular limiting domain. The smooth extension below gives the same uniform convergence for every fixed order of transverse derivative.

Lean proofs: [level quadratic](/projects/proof-atlas/se2-articles/#ray_level_quadratic) · [square deficit](/projects/proof-atlas/se2-articles/#ray_square_deficit) · [floor](/projects/proof-atlas/se2-articles/#ray_floor) · [radii](/projects/proof-atlas/se2-articles/#ray_radii) · [first derivative](/projects/proof-atlas/se2-articles/#ray_first_derivative) · [second derivative](/projects/proof-atlas/se2-articles/#ray_second_derivative) · [peak derivatives](/projects/proof-atlas/se2-articles/#ray_peak_derivatives) · [height maximum](/projects/proof-atlas/se2-articles/#ray_height_maximum) · [profile curvature](/projects/proof-atlas/se2-articles/#ray_profile_curvature) · [boundary equation](/projects/proof-atlas/se2-articles/#ray_boundary_equation) · [boundary unique](/projects/proof-atlas/se2-articles/#ray_boundary_unique) · [unit factor](/projects/proof-atlas/se2-articles/#ray_unit_factor) · [limiting intervals](/projects/proof-atlas/se2-articles/#ray_limiting_intervals) · [signed endpoint](/projects/proof-atlas/se2-articles/#ray_signed_endpoint) · [moving unit roots](/projects/proof-atlas/se2-articles/#ray_moving_unit_roots) · [endpoint sides](/projects/proof-atlas/se2-articles/#ray_endpoint_sides) · [two interval test](/projects/proof-atlas/se2-articles/#ray_two_interval_test) · [endpoint limit](/projects/proof-atlas/se2-articles/#ray_endpoint_limit) · [cut order](/projects/proof-atlas/se2-articles/#ray_cut_order) · [eventual domain](/projects/proof-atlas/se2-articles/#ray_eventual_domain) · [trial coordinates](/projects/proof-atlas/se2-articles/#ray_trial_coordinates) · [residual error](/projects/proof-atlas/se2-articles/#ray_residual_error) · [normalized limit](/projects/proof-atlas/se2-articles/#ray_normalized_limit) · [compact profile](/projects/proof-atlas/se2-articles/#ray_compact_profile) · [peak pair](/projects/proof-atlas/se2-articles/#ray_peak_pair).

</details>

<details markdown="1">
<summary>How the two peaks vary with radius</summary>

<span id="ray-derivatives"></span>**A smooth extension at infinite radius.** Fix the transverse coordinate $B$, heading and trial slope. Changing the longitudinal coordinate $A$ preserves the two recovered endpoint phases and their residual displacement $Q_0$. Let $P_1,P_2$ be the physical levels of two auxiliary trials with longitudinal coordinates one and two. Then $P_2-P_1=1/L(m)$. Set $s=1/R$ and evaluate the auxiliary trials at the moving angle $a_0-\arcsin(Bs)$. The function

$$
F(B,s)=sP_1+\bigl(\sqrt{1-B^2s^2}-s\bigr)(P_2-P_1)
$$

agrees with $N_R(B)/R$ for positive $s$ near zero and with the limiting profile at $s=0$. Both auxiliary trials stay in the regular chart at every interior limiting point, so $F$ is jointly smooth there. Its transverse derivatives are continuous across $s=0$. Compactness then gives uniform convergence for each fixed derivative order, including both derivatives in the paper.

At either limiting peak the transverse second derivative is strictly negative. Applying the implicit function theorem to the first derivative of $F$ continues that peak uniquely in a fixed neighborhood. The normalized height along this branch is differentiable at zero. Its [unnormalized height](/projects/proof-atlas/se2-articles/#signed_peak_height) therefore differs from $R/L(m_{\ast})$ by a bounded amount. Every fixed compact interior set avoiding the two limiting peaks is eventually free of stationary points.

**Endpoint control.** The four moving endpoints have neighborhoods of fixed width on which the endpoint sines stay below one in absolute value and the absolute transverse derivative of the squared modulus stays bounded away from zero. The drift estimate needed there also has a direct proof. Bounding the first elliptic integrand by $1/\sqrt{1-m}$ and using $E\ge1$ gives

$$
0<\frac{L(m)}{L^{\prime}(m)}\le\pi\sqrt{1-m}.
$$

The endpoint proof below applies this estimate to the physical numerator.

Lean proofs: [longitudinal difference](/projects/proof-atlas/se2-articles/#longitudinal_difference) · [bounded coordinates](/projects/proof-atlas/se2-articles/#bounded_coordinates) · [bounded modulus](/projects/proof-atlas/se2-articles/#bounded_modulus) · [bounded admissible](/projects/proof-atlas/se2-articles/#bounded_admissible) · [extension smooth](/projects/proof-atlas/se2-articles/#ray_extension_smooth) · [bounded unit increment](/projects/proof-atlas/se2-articles/#bounded_unit_increment) · [extension zero](/projects/proof-atlas/se2-articles/#ray_extension_zero) · [extension slice](/projects/proof-atlas/se2-articles/#ray_extension_slice) · [jet continuous](/projects/proof-atlas/se2-articles/#ray_jet_continuous) · [derivative limit](/projects/proof-atlas/se2-articles/#ray_derivative_limit) · [compact derivatives](/projects/proof-atlas/se2-articles/#ray_compact_derivatives) · [stationary test](/projects/proof-atlas/se2-articles/#ray_stationary_test) · [interior exclusion](/projects/proof-atlas/se2-articles/#ray_interior_exclusion) · [peak branch](/projects/proof-atlas/se2-articles/#ray_peak_branch) · [finite peak](/projects/proof-atlas/se2-articles/#ray_finite_peak) · [drift ratio bound](/projects/proof-atlas/se2-articles/#ray_drift_ratio_bound) · [drift ratio limit](/projects/proof-atlas/se2-articles/#ray_drift_ratio_limit) · [tail slope](/projects/proof-atlas/se2-articles/#ray_tail_slope) · [tail neighborhood](/projects/proof-atlas/se2-articles/#ray_tail_neighborhood) · [four tail neighborhoods](/projects/proof-atlas/se2-articles/#ray_four_tail_neighborhoods).

</details>

<span id="endpoint-cosine-signs"></span>**How do we recover the endpoint signs?** At a nonzero cut the geometry gives the squares of the two cosine coordinates and their difference. Call the coordinates $f,g$ and their difference $x$. Then $f+g=(f^2-g^2)/x$. Knowing the sum and the difference determines both coordinates, including their signs. This identifies the signs used in the endpoint calculation. [See the precise hypotheses and Lean proof](/projects/proof-atlas/se2-articles/#ray_cut_signed_cosines).

<details markdown="1">
<summary>Why the level is monotone near each endpoint</summary>

<span id="tail-monotonicity"></span>**Why the physical level is monotone near each endpoint.** Use the squared modulus $m$ as a local coordinate. The four endpoint neighborhoods have $\lvert dm/dB\rvert\ge\gamma>0$, so $\lvert dB/dm\rvert\le1/\gamma$. The claim reduces to showing that the numerator grows with $R$ while its derivative with respect to $m$ stays bounded.

Write $s=\sin a$, $t=\sin b$, $b=a-\theta$, and let $q$ denote the signed short integral

$$
q(v,m)=\int_0^v\frac{u^2\,du}{\sqrt{1-u^2}\sqrt{m-u^2}}.
$$

The cosine signs $\sigma_0,\sigma_1$ are fixed on each sufficiently small tail. A positive cosine selects the amplitude $u=\arcsin(v/\sqrt m)$, and a negative cosine selects $\pi-u$. Reflection gives the respective drift primitives $q(v,m)$ and $L/2-q(v,m)$, since the drift density is even and $\pi$-periodic. Add $L$ when the terminal lift precedes the initial lift. Opposite signs give $c=1/2$ in either order. For equal signs, the positive branch preserves the order of the principal angles and the negative branch reverses it. Hence $c=1$ precisely when $\sigma_0\theta>0$ in this case, and $c=0$ otherwise. Subtracting the two primitives gives

$$
N_R=P/L-c,\qquad P=A+\sigma_0q(s,m)-\sigma_1q(t,m),\qquad A=\sqrt{R^2-B^2}.
$$

Choose $S<1$ and $m_c>S^2$ so that both sines have absolute value at most $S$ and $m\ge m_c$ on the tail. On the compact integration strip through $m=1$, the density and its modulus derivative are bounded because both denominators stay positive. Thus $q,q_v,q_m$ are uniformly bounded, including for negative upper limits. Here $P=R+O(1)$ uniformly, since $\lvert B\rvert<2$. The angle derivatives with respect to $B$ are both $-1/A$, and $dA/dB=-B/A$. The bound on $dB/dm$ and the chain rule therefore give $\lvert dP/dm\rvert\le C$ independently of large $R$.

Differentiating in the modulus coordinate gives

$$
\frac{dN_R}{dm}=\frac{L^{\prime}(m)}{L(m)^2}
\left(\frac{L(m)}{L^{\prime}(m)}\frac{dP}{dm}-P\right).
$$

The prefactor is positive. The drift ratio is bounded by $\pi$, so the quantity in parentheses is negative once $P>\pi C$. Returning to $B$ gives $\operatorname{sgn}(dN_R/dB)=-\operatorname{sgn}(dm/dB)$ on all four tails for sufficiently large $R$. At fixed such $R$, the numerator stays positive and bounded while $L(m)\to\infty$ as $m\uparrow1$. Consequently $N_R$ tends to $-c$ from above.

<span id="fixed-cell-scale"></span>Along a generic ray with principal endpoint angles, cell zero eventually contains **three rotating sources**, and each fixed positive cell contains **four**. The radius threshold may depend on the cell. [Read the Lean count](/projects/proof-atlas/se2-articles/#fixed_cell_source_count).

Why three or four? The [roots approach four signed endpoints](/projects/proof-atlas/se2-articles/#ray_fixed_cell_confinement). Their wrap coefficients are $0,1/2,1,1/2$. For a fixed cell $n$, each endpoint with $n+c>0$ has [exactly one nearby root](/projects/proof-atlas/se2-articles/#signed_arm_occupancy). The [zero-wrap endpoint is empty in cell zero](/projects/proof-atlas/se2-articles/#signed_arm_zero_empty). The roots [correspond one-to-one to physical sources](/projects/proof-atlas/se2-articles/#ray_source_root_bijection), and the [opposite spatial sign is excluded](/projects/proof-atlas/se2-articles/#ray_negative_source_excluded) once $R\cos a>2$.

Along such a root, the scaled drift differs from the radius by an [angle-dependent correction](/projects/proof-atlas/se2-articles/#fixed_cell_physical_drift). The [modulus deficit](/projects/proof-atlas/se2-articles/#fixed_cell_physical_scale) equals $8e^{-2}\exp(-(R+C_\sigma)/(2(n+c)))$ with relative error $O(1/R)$. [Landen duplication](/projects/proof-atlas/se2-articles/#landen_complete_first) gives the [exact drift constant](/projects/proof-atlas/se2-articles/#drift_endpoint_exact), and the [elliptic remainder bound](/projects/proof-atlas/se2-articles/#drift_endpoint_log_error) controls the error.

For a generic ray, Lean verifies the limit from above at all four endpoints with a common radius threshold. The uniform derivative sign in the adjacent neighborhoods still has a manuscript proof awaiting formal verification. [Read the endpoint result](/projects/proof-atlas/se2-articles/#ray_four_cut_level_limits) · [Inspect the lemma and its supporting proofs](/projects/proof-atlas/se2-articles/#statement-inversion_counts_se2-lem-tails).

</details>

## Winding explains the infinite full fiber

Lift the heading continuously from zero and define $\ell\in\mathbb Z$ by

$$\widetilde\theta(t)=\theta+2\pi\ell.$$

<span id="reversing-a-trip"></span>Reversing a trip preserves its length and negates its lifted heading. At a strict principal heading this [pairs each winding number with its negative](/projects/proof-atlas/se2-articles/#reverse_winding). For a horizontal target, the reversed trip ends on the terminal-body boundary. This [pairs the zero-winding sources at every radius](/projects/proof-atlas/se2-articles/#horizontal_time_pairing) and preserves each travel time.

<span id="principal-heading-clock"></span>At zero winding, an oscillating geodesic reaches a prescribed nonzero principal heading [exactly once for each compatible initial momentum](/projects/proof-atlas/se2-articles/#oscillating_principal_time_unique), before the first half-period ends. Matching the two spatial coordinates is a separate step.

For the strict-heading targets in the stated theorem, every nonzero winding class has exactly one oscillating source, at every positive radius. <span id="full-fiber-by-winding"></span>The manuscript proves finiteness at winding zero. Lean verifies the [split of the full fiber](/projects/proof-atlas/se2-articles/#full_winding_cardinal) into those sources and one source for each nonzero integer. For the fixed-angle rays of the preceding far-field theorem, its eventual count equals the rotating count $4R/L_*+O(1)$; the other direction regimes retain their separate hypotheses. Thus a finite rotating count and a countably infinite full fiber coexist.

Headings zero and $\pi$ have separate catalogues. They are not obtained by plugging those boundary headings into a strict-heading theorem. The nonzero vertical axis at heading zero is among the cases with an infinite rotating fiber.

At strict principal heading, the real separatrix heading stays between $-\pi$ and $\pi$ for either sign. Every nonzero winding lift lies outside that interval. This excludes the separatrix from those windings. 

<span id="oscillating-cell-bound"></span><span id="oscillating-u-seam"></span>Fix a point away from the origin and a principal heading $0<|\theta|<\pi$. For every nonzero integer $\ell$, [exactly one initial momentum and positive travel time](/projects/proof-atlas/se2-articles/#nonzero_winding_physical_count) reach that point with lifted heading $\theta+2\pi\ell$. The source is oscillating and [regular](/projects/proof-atlas/se2-articles/#physical_winding_regular). This includes the [physical sources on the $U=0$ seam](/projects/proof-atlas/se2-articles/#useam_regular_nonzero_windings) when $V$ and $W$ are nonzero. In cell zero, the [unique modulus](/projects/proof-atlas/se2-articles/#zero_seam_unique_modulus) fixes the half-time. Positive time fixes the orientation, giving [one normalized oscillating source](/projects/proof-atlas/se2-articles/#zero_seam_complete_chart_count) with a [nonsingular endpoint](/projects/proof-atlas/se2-articles/#zero_seam_endpoint_regular). A moving trajectory on the upper energy boundary misses the seam because its [signed transverse displacement](/projects/proof-atlas/se2-articles/#separatrix_projection_square) is proportional to the integral of a square, positive for every positive travel time. This gives [one regular physical source in every winding class](/projects/proof-atlas/se2-articles/#seam_all_windings_unique_regular). The sources with nonzero winding form a [countably infinite subset of the fiber](/projects/proof-atlas/se2-articles/#nonzero_winding_countably_infinite) at every positive radius.

<span id="oscillating-octants"></span>For every positive half-time in the finite-heading chart, the [Cartesian endpoint Jacobian](/projects/proof-atlas/se2-articles/#oscillating_cartesian_flow_endpoint) is positive in amplitude coordinates. In a cell numbered $n$, the orientation $s_1$ gives winding $-s_1n$. On a coordinate seam a strictly increasing scalar equation determines the source. Inside an octant, the [negative determinant](/projects/proof-atlas/se2-articles/#oscillating_jacobian_neg) gives a local inverse, and properness makes the inverse [unique throughout the octant](/projects/proof-atlas/se2-articles/#oscillating_octant_unique).

<details><summary>Why the modulus is unique on the $V=0$ seam</summary>

For oscillating sources, [a square derivative](/projects/proof-atlas/se2-articles/#oscillating_quotient_rate) keeps the [endpoint factor positive](/projects/proof-atlas/se2-articles/#oscillating_f2_positive). The two spatial coordinates then [bound the drift in each winding cell](/projects/proof-atlas/se2-articles/#oscillating_cell_drift_bound), giving [one modulus cutoff below one](/projects/proof-atlas/se2-articles/#oscillating_modulus_cap) for all positive cells at that target. [The endpoint fixes the angular offset](/projects/proof-atlas/se2-articles/#oscillating_vzero_recover). The [unique modulus](/projects/proof-atlas/se2-articles/#oscillating_seam_unique_modulus) then gives the [reconstructed source](/projects/proof-atlas/se2-articles/#oscillating_vzero_chart_exists). At fixed unwrapped amplitude, [the normalized drift increases from zero to infinity](/projects/proof-atlas/se2-articles/#oscillating_seam_drift_bijection).

</details>

## Other manuscript results and their scope

<span id="period-action"></span>How much does the clock change between two period labels on one connected branch with the same target? The [clock increment](/projects/proof-atlas/se2-articles/#period_fixed_target_gap) is the integral of the period action along that branch. The action [lies strictly between zero and four](/projects/proof-atlas/se2-articles/#periodAction_bounds), so increasing the label by one adds less than four units of time. The comparison requires the branch to stay in the open source chart throughout.

<span id="dilation-intercept"></span>What if both the target and the effective period label grow by a factor $s$? Along a regular scaling branch, [travel time divided by $s$](/projects/proof-atlas/se2-articles/#dilation_normalized_clock_rate) decreases on the positive arc and increases on the negative arc. The sign follows from the same [positive intercept](/projects/proof-atlas/se2-articles/#dilation_intercept_identity) on both arcs. This comparison applies for as long as the chosen branch continues. <span id="dilation-common-limit"></span>At large scales, [both arcs approach the same normalized time](/projects/proof-atlas/se2-articles/#dilation_uniform_limit). Whenever a source exists, its error is bounded by a constant divided by $s$, uniformly over the choice of source.

<span id="dilation-limiting-roots"></span>In the sector $U_0>wV_0$, the limiting equation is a [quadratic in the squared offset](/projects/proof-atlas/se2-articles/#dilation_quadratic). Above threshold it has two simple positive roots. At every sufficiently large finite scale, [each sign has exactly two sources](/projects/proof-atlas/se2-articles/#dilation_two_sources_both_signs), one near each root. Below threshold, or when $U_0\le wV_0$, [both families disappear](/projects/proof-atlas/se2-articles/#dilation_eventual_exclusion). Full endpoint regularity and travel-time ordering remain open in Lean.

<span id="dilation-obstruction"></span>Can sources present at one scale disappear at larger scales? For one exact target, interval arithmetic isolates at least two sources of each sign initially. A [uniform bound on the elliptic gap](/projects/proof-atlas/se2-articles/#dilation_obstruction_tail) excludes both families at every real scale $s\ge1024$. Lean checks the implication from a positive gap. The interval calculation verifies the gap for this target.

<span id="zero-heading-threshold"></span>At zero heading with $xy\ne0$, shifting the angle turns the endpoint equation into a sine equation. Its [two angle branches](/projects/proof-atlas/se2-articles/#complementary_angles) meet at the [least admissible modulus](/projects/proof-atlas/se2-articles/#exact_threshold). At the join, [the determinant factor is positive](/projects/proof-atlas/se2-articles/#zero_count_gluing_alpha). Each [integer cell solution](/projects/proof-atlas/se2-articles/#complementary_source_bijection) gives one geodesic with zero midpoint cosine, counting the common threshold angle once. The [limiting cell indices](/projects/proof-atlas/se2-articles/#complementary_index_limit) are $+1/2$ on the left and $-1/2$ on the right as the modulus tends to one.

<span id="real-cell-crossing"></span>Fix $v>0$. Each real cell $n\ge1$ has a [unique minimum](/projects/proof-atlas/se2-articles/#fixed_target_global_minimum) of $u$. A target below it has no solutions, the minimum has one, and a target above it has [exactly two](/projects/proof-atlas/se2-articles/#zero_count_positive_cell). Positive curvature produces the two nearby solutions. [Local inverses preserve their number](/projects/proof-atlas/se2-articles/#zero_count_regular_sheets) as $u$ increases.

For a fixed target, let $M$ be the supremum of its left inverse index. The cell minima [increase strictly](/projects/proof-atlas/se2-articles/#criticalValue_strictMono) and [tend to infinity](/projects/proof-atlas/se2-articles/#zero_count_threshold_diverges). [Inverting that ordering](/projects/proof-atlas/se2-articles/#inverse_maximum_comparison) gives a counting rule for [distinct geodesic sources](/projects/proof-atlas/se2-articles/#integer_cell_source_count). Each positive integer cell contributes [two sources below $M$, one at $M$, and none above it](/projects/proof-atlas/se2-articles/#inverse_maximum_source_count). Summing over the [disjoint positive cells](/projects/proof-atlas/se2-articles/#positive_cells_floor_count) gives $2\lfloor M\rfloor$, with one subtracted when $M$ is an integer.

<span id="central-period-count"></span>At a central period, the [target radius](/projects/proof-atlas/se2-articles/#central_target_radius) $r=\sqrt{x^2+y^2}/2$ fixes the modulus. Put $\nu=|x|/(2r)$ and $S=r/[2(K(\nu)-E(\nu))]$. The remaining endpoint equation fixes the sine of the midpoint phase. Period $n$ gives [two sources if $n<S$, one if $n=S$, and none if $n>S$](/projects/proof-atlas/se2-articles/#central_cell_source_count). The [total](/projects/proof-atlas/se2-articles/#central_sources_floor_count) is $2\lfloor S\rfloor$, with one subtracted when $S$ is an integer. The two families [share one source](/projects/proof-atlas/se2-articles/#central_overlap_count) precisely when $S$ is an integer.

<span id="cell-zero-source"></span>Why does cell zero contribute [exactly one source](/projects/proof-atlas/se2-articles/#zero_cell_singleton)? On the boundary $v=0$, the Maxwell scale fixes a unique modulus. As $v$ increases, [the Jacobian stays nonzero](/projects/proof-atlas/se2-articles/#zero_cell_regular) and [the solutions stay away from both modulus endpoints](/projects/proof-atlas/se2-articles/#zero_cell_modulus_bounds), so their number remains one. Adding this source and subtracting the shared one proves the [full rotating count](/projects/proof-atlas/se2-articles/#rotating_zero_count).

<span id="physical-zero-count"></span>Why does this count every zero-winding source? The lifted heading starts and ends at zero, so its derivative vanishes somewhere. At that instant the two momentum factors $h_3+h_2$ and $h_3-h_2$ agree. Each keeps its sign along the trajectory. If both vanish, the motion is a straight line. A target with $y\ne0$ therefore [forces rotation](/projects/proof-atlas/se2-articles/#zero_heading_forces_rotation). For $xy\ne0$, the same formula gives the [full Hamiltonian count](/projects/proof-atlas/se2-articles/#physical_zero_count).

**Why is the noncentral minimum a fold?** The [curvature integral](/projects/proof-atlas/se2-articles/#complementary_fold_factor) is positive and smooth. Its square root rescales the signed change in modulus into a [smooth coordinate with a smooth inverse](/projects/proof-atlas/se2-articles/#complementary_fold_normal_form). In that coordinate the oriented horizontal displacement from the critical level is exactly a square.

<details markdown="1">
<summary>How the endpoint coordinates are recovered</summary>

At a complementary minimum, the [fixed-$V$ fiber is an analytic graph](/projects/proof-atlas/se2-articles/#critical_level_analytic_graph). Its displacement above the minimum is [exactly a square](/projects/proof-atlas/se2-articles/#critical_fiber_square) in a [locally invertible coordinate](/projects/proof-atlas/se2-articles/#positive_square).

When the sine of the critical amplitude is nonzero, an [inverse sine recovers the midpoint angle](/projects/proof-atlas/se2-articles/#midpoint_heading_inverse). This [smooth inverse](/projects/proof-atlas/se2-articles/#midpoint_heading_smooth) leaves a [smooth horizontal endpoint](/projects/proof-atlas/se2-articles/#reduced_horizontal_smooth) with the [original zero-heading slice](/projects/proof-atlas/se2-articles/#reduced_heading_slice). Solving for the [nearby amplitude](/projects/proof-atlas/se2-articles/#fold_vertical_coordinates) puts the [full endpoint](/projects/proof-atlas/se2-articles/#fold_coordinate_realization) in the form $(U(k,V,W),V,W)$. Its [positive curvature in the oriented horizontal coordinate](/projects/proof-atlas/se2-articles/#reduced_critical_curvature) gives a [unique nearby minimum](/projects/proof-atlas/se2-articles/#moving_minimum) whose [modulus and level vary smoothly with $V,W$](/projects/proof-atlas/se2-articles/#moving_critical_modulus).

</details>


At a central source, the [full endpoint chart](/projects/proof-atlas/se2-articles/#full_cell_chart_endpoint) has [zero derivative in the midpoint angle](/projects/proof-atlas/se2-articles/#central_endpoint_columns). In every positive cell, the [full differential](/projects/proof-atlas/se2-articles/#central_endpoint_differential) has [rank two, dropping to one at $K=2E$](/projects/proof-atlas/se2-articles/#central_endpoint_rank). A [reflection of the full chart](/projects/proof-atlas/se2-articles/#cell_chart_reflection) gives the [same ranks for both signs and all midpoint quarter turns](/projects/proof-atlas/se2-articles/#reflected_central_endpoint_rank). At the critical modulus $K=2E$, [zero amplitude gives the complementary minimum](/projects/proof-atlas/se2-articles/#critical_target_minimum). Both thresholds then equal $n$, so the [common-threshold formula](/projects/proof-atlas/se2-articles/#critical_overlap_physical_count) gives [exactly $4n-2$ sources in the full winding-zero fiber](/projects/proof-atlas/se2-articles/#critical_target_physical_count).

<span id="central-cusp-reduction"></span>**What changes when the midpoint moves?** Away from $K=2E$, fix the horizontal target near the central source with midpoint $\pi/2$ and positive source sign. The [modulus and amplitude](/projects/proof-atlas/se2-articles/#central_horizontal_graph) then vary analytically with the midpoint offset $b$. Reversing $b$ preserves both and [reverses the reduced heading coordinate](/projects/proof-atlas/se2-articles/#central_reduced_parity). Its first derivative vanishes at the central source. At fixed $U$, the [midpoint slope changes with $V$ at rate $-1$](/projects/proof-atlas/se2-articles/#central_unfolding_rate). At the central target the [first nonzero term is cubic](/projects/proof-atlas/se2-articles/#central_cubic_expansion), with a remainder of order five. These [two derivative tests hold in the same chart](/projects/proof-atlas/se2-articles/#central_cusp_derivative_tests). The [critical set](/projects/proof-atlas/se2-articles/#central_critical_graph) is a graph $V=h(U,b)$. At fixed central $U$ its slope vanishes and its second derivative is six times the cubic coefficient.

<span id="zero-heading-ray-law"></span>Along an off-axis unit ray, the [zero-heading count](/projects/proof-atlas/se2-articles/#physical_zero_farfield) grows as $R/(K-E)$ with bounded error. The elliptic integrals are evaluated at modulus $|e_x|$. The maximum index lies between the [central index](/projects/proof-atlas/se2-articles/#inverse_maximum_central_le) and a [radius-dependent upper bound](/projects/proof-atlas/se2-articles/#inverse_maximum_radius_cap). The [inverse-square modulus error](/projects/proof-atlas/se2-articles/#threshold_direction_deficit) keeps the [period correction bounded](/projects/proof-atlas/se2-articles/#ray_reciprocal_drift_bound), and [rounding the indices](/projects/proof-atlas/se2-articles/#physical_zero_ray_count) costs only a bounded number of sources.

<span id="signed-pair-order"></span>At two roots on the same signed period arm, increasing the signed parameter raises the full endpoint angle and lowers the required drift. Since the elliptic drift increases weakly with both angle and modulus, the [second root has smaller modulus](/projects/proof-atlas/se2-articles/#signed_source_modulus_order). Its [larger momentum](/projects/proof-atlas/se2-articles/#signed_source_momentum_order) makes the clock gap grow along a regular pair.

<span id="fixed-segment-order"></span>On the fixed target segment, a clock gap can change by [less than 4/3 over half a unit](/projects/proof-atlas/se2-articles/#half_segment_clock_gap). After that allowance, the [32 comparisons between the recorded base clocks](/projects/proof-atlas/se2-articles/#old_clock_anchor_margins) still have positive margins.

<span id="weighted-drift-order"></span>At fixed cutoff, the [weighted drift increases](/projects/proof-atlas/se2-articles/#weighted_drift_strictMono). Its [modulus derivative](/projects/proof-atlas/se2-articles/#weighted_drift_rate) has a positive integrand in the interior. Both signed levels have simple modulus roots, as the [positive arc](/projects/proof-atlas/se2-articles/#acute_level_rate_positive) and [complementary arc](/projects/proof-atlas/se2-articles/#complementary_level_rate_positive) derivative formulas show. Each positive level selects one modulus on the [complementary arc in every period](/projects/proof-atlas/se2-articles/#complementary_modulus_unique) and on the [positive arc from period one onward](/projects/proof-atlas/se2-articles/#acute_modulus_unique). In period zero the positive arc has a [finite ceiling](/projects/proof-atlas/se2-articles/#acute_zero_range). At fixed signed parameter there is [one longitudinal root below the ceiling and none at or above it](/projects/proof-atlas/se2-articles/#target_zero_unique_iff).

At fixed signed parameter the [original residual crosses zero with positive derivative in the longitudinal coordinate](/projects/proof-atlas/se2-articles/#signed_target_rates). Its [unique admissible root](/projects/proof-atlas/se2-articles/#target_root_unique) traces [one analytic graph on each full-range arm](/projects/proof-atlas/se2-articles/#signed_line_graph). The count across the folds also uses an interval certificate.

<span id="critical-dilation-split"></span>Near a critical target, count roots on each selected family by looking at the maximum of its residual. With negative endpoints and strictly negative curvature, a [positive maximum gives two simple roots and a negative maximum gives none](/projects/proof-atlas/se2-articles/#concave_peak_counts). The [first](/projects/proof-atlas/se2-articles/#linear_split) and [second](/projects/proof-atlas/se2-articles/#quadratic_split) limiting quadratics give the leading displacements. At zero inverse scale the [elliptic residual has a quadratic zero](/projects/proof-atlas/se2-articles/#critical_residual_slice) at $t=\sqrt{wV_0/U_0}$. At sufficiently large scales, [every source of the two selected families lies near this offset](/projects/proof-atlas/se2-articles/#critical_source_confinement). The [maximum moves analytically](/projects/proof-atlas/se2-articles/#critical_moving_peak) with inverse scale. Its [initial height derivative](/projects/proof-atlas/se2-articles/#critical_height_rate) is the inverse-scale partial derivative of the residual. When the initial rate vanishes, the [quadratic height coefficient](/projects/proof-atlas/se2-articles/#critical_peak_coefficient) is $c_2+b^2/(4A)$. The extra term accounts for the motion of the maximum. At small positive inverse scale, the two [peak heights have opposite signs when the linear coefficient is nonzero](/projects/proof-atlas/se2-articles/#critical_signed_height_chart). When it vanishes, both heights have the sign of the nonzero quadratic coefficient. Each family has [two simple roots for a positive peak and none for a negative peak](/projects/proof-atlas/se2-articles/#critical_signed_window_counts). Every root reconstructs one source and all sources lie in the same interval. This gives the [complete physical counts for the two selected families](/projects/proof-atlas/se2-articles/#critical_physical_counts) at sufficiently large scales.

<span id="critical-dilation-examples"></span>At $w=0.3$, the critical scaling coefficient $L$ vanishes near $t=0.00976$, $0.74223$ and $0.87334$. A 384-bit interval calculation bounds the endpoint values and derivative. From those bounds and continuity, Lean proves one zero in each interval and, using the curvature enclosures, verifies the signs at the [first](/projects/proof-atlas/se2-articles/#low_critical_zero), [second](/projects/proof-atlas/se2-articles/#middle_critical_zero) and [third](/projects/proof-atlas/se2-articles/#high_critical_zero) zeros. The signs are negative, positive and negative, respectively. Additional zeros outside the brackets remain possible. Simultaneous degeneracies and general onset scales remain open.

## Status, verification and provenance

This manuscript is an author publication candidate with final proof, novelty and author review gates open. Its stored evidence includes symbolic identities, domain-specific interval certificates and independent Hamiltonian/variational oracles. Later bounded attacks tested the inverse and selected far-field predictions; absence of a found counterexample is supporting evidence, not a proof of completeness.

The web figures use a tested floating-point module derived from the research explorer. The inverse figure reports its time bound and forward residual. The ray diagram uses rounded data at one fixed angle. The [snapshot manifest](/public/research/se2/se2-provenance.json) records the copied source and PDF hashes; the complete 75-page manuscript is linked above.

Return to [the unified SE(2) program](/mathematics/2026/10/07/se2-geodesics-research-program/) for the question connecting times, caustics and counts. The published Maxwell and optimal-synthesis sources remain the basis for minimizing conclusions; this article's post-cut source counts use the broader declared object.

[Inspect the Lean proof step and its manuscript passage in Proof Atlas](/projects/proof-atlas/se2-articles/#se2-geodesic-counts).

The counting-window calculation also uses the terminal covector to differentiate travel time. [Follow its shared Lean proof in the caustic paper](/projects/proof-atlas/se2-articles/#counts-first-variation).

</div>
