---
layout: distill
title: "The Conjugate Locus of Rotating Geodesics on SE(2)"
subtitle: "From the kernel of the exponential map to folds, cusp seams, and a conditional global incidence criterion."
date: 2026-10-07 10:00:00 +0200
categories: [articles]
program: se2-geodesics
article_kind: "Manuscript companion"
tags: [SE2, sub-riemannian, geodesics, elliptic-functions]
permalink: /articles/se2-conjugate-locus/
published: true
comments: false
pdf: /public/research/se2/first_caustic_se2.pdf
manuscript_status: "research draft; excluded-domain arguments open"
---

{% include se2-assets.html %}

<div class="l-body" markdown="1">

<div class="se2-review"><strong>Author manuscript · research draft; excluded-domain arguments open.</strong> This web companion states the principal results and explains their arguments. The complete hypotheses, detailed proofs, figures and bibliography are in the full manuscript linked below. This page is an editorial adaptation; it adds no theorem and does not claim journal peer review.</div>

<div class="se2-manuscript"><a href="/public/research/se2/first_caustic_se2.pdf">Read the full manuscript · 31 pages</a><a href="/public/research/se2/first_caustic_se2.tex">TeX snapshot</a><a href="/mathematics/2026/10/07/se2-geodesics-research-program/">The SE(2) program</a></div>


## The image of the singular sources

Use the standard metric of [Article A](/articles/se2-conjugate-times/) and rotating source coordinates $(\psi,k,t)$. A conjugate time is a zero of the differential's determinant. Its endpoint belongs to the conjugate locus.

The time equation tells us where to look, but the geometry of the image needs more information. A rank loss of one and a rank loss of two require different analyses. Even at corank one, the behavior along the kernel distinguishes an ordinary fold from a cusp.

The manuscript studies the first caustic, the later sheets and the target-incidence question. Its fold/cusp results and its global count criterion use separate certificates with separate domains.

<span id="regular-determinant-sheet"></span>Along the interior of the first sheet, varying the midpoint phase gives a nonzero derivative of $J_2$. At either ordinary edge, fixing that phase and varying scaled time gives a simple zero. These two observations prove that the full differential is nonzero outside the critical corner. [Inspect the joint differential and its exceptional set](/projects/proof-atlas/se2-articles/#first_sheet_regular).

<span id="fold-kernel-cancellation"></span>**Why the midpoint gamma cancels.** Take the two columns of the derivative of $(\theta,J_2)$ with respect to initial phase and modulus, keeping flight time fixed. Write $P=(\theta_\psi,(J_2)_\psi)$ for the phase column. With $m=k^2$ and midpoint $\tau=\psi+t/(2k)$, Lean proves that the modulus column has the form

$$
 (\theta_k,(J_2)_k)=(H,B)-\frac{\gamma_\tau}{k(1-m)}P .
$$

Here $H$ and $B$ are explicit expressions in half-time and midpoint data. This clarifies the sign in the manuscript: the multiple of $P$ has the **same sign** in both entries. The subtraction in the kernel derivative gives the two contributions opposite signs:

$$
v(J_2)=\theta_k(J_2)_\psi-\theta_\psi(J_2)_k=H(J_2)_\psi-\theta_\psi B .
$$

This holds throughout the rotating chart, including before imposing $J_2=0$.

The proof differentiates both half-time coefficients along $p=t/(2k)$ and replaces the endpoint Jacobi triples by their signed addition formulas. The resulting expression uses only the modulus, half-time and Jacobi data at the half-time and midpoint. Its denominators stay regular at $\operatorname{cn}\tau=0$. The zero-sheet substitution and the scalar reduction below identify this derivative with the certified polynomial $Q$. [Half-time derivative](/projects/proof-atlas/se2-articles/#half_rate) · [Moving amplitude](/projects/proof-atlas/se2-articles/#amplitude_along) · [Physical reduced Jacobian](/projects/proof-atlas/se2-articles/#reduced_eq) · [Four half-time rates](/projects/proof-atlas/se2-articles/#half_jacobi_rates) · [Coefficient derivatives](/projects/proof-atlas/se2-articles/#coefficient_rates) · [Phase column](/projects/proof-atlas/se2-articles/#reduced_phase) · [Jacobian modulus column](/projects/proof-atlas/se2-articles/#jacobian_column) · [Endpoint gamma corrections](/projects/proof-atlas/se2-articles/#endpoint_corrections) · [Heading modulus column](/projects/proof-atlas/se2-articles/#heading_column) · [Cancellation](/projects/proof-atlas/se2-articles/#kernel_gamma_cancels) · [Signed endpoint triples](/projects/proof-atlas/se2-articles/#side_values) · [Physical rational form](/projects/proof-atlas/se2-articles/#kernel_normal_form).

<span id="physical-fold-identity"></span>**The signed physical fold identity.** Hold the flight time fixed and take a point in the interior of the first zero sheet. Write $m=k^2$, $p=t/(2k)$ and $\tau=\psi+p$. Lower-case Jacobi values are taken at $p$ and upper-case values at $\tau$. For the kernel direction determined by the heading, Lean proves

$$
v(J_2)=-\frac{2(1-m)q^4 e^4 S}{s d D\,\Delta_0(\alpha-\beta)^2}\,Q,
\qquad -S\,v(J_2)>0 .
$$

The affine phase formula removes the midpoint variables from the remaining polynomial comparison. Group both sides by powers of $e$ and $q$. In each coefficient the relations

$$
c^2=1-s^2,\qquad d^2=1-ms^2
$$

reduce the powers of $c$ and $d$ to at most one each. The two sides then have the same twelve coefficient polynomials. Lean checks the additions, products and square substitutions and identifies the cleared polynomial with the manuscript’s $Q$ after division by the nonzero factors $q^4 e^4$. On the open sheet the denominator is positive, $S$ is nonzero and $Q$ is positive. These facts give the strict sign above. The geometric passage from this transverse reduced determinant to a local fold normal form for the exponential map remains a separate formalization. [Scalar identity](/projects/proof-atlas/se2-articles/#residual_zero) · [Riccati denominators](/projects/proof-atlas/se2-articles/#homogeneous_eq) · [Half-time specialization](/projects/proof-atlas/se2-articles/#half_time_identity) · [Physical identity](/projects/proof-atlas/se2-articles/#physical_fold_identity) · [Strict sign](/projects/proof-atlas/se2-articles/#signed_first_sheet).

<span id="physical-coefficient-rates"></span>**Physical modulus derivatives of the two coefficients.** Hold the flight time $t$ fixed as $k$ varies. The half-time $p=t/(2k)$ moves, so differentiating the Jacobi functions at a fixed argument would omit one term. With $w=k(1-k^2)d$ and $q=p-e$, the chain rule gives the identities

$$
\begin{aligned}
 w\,\partial_k\alpha(t,k)&=A_{\mathrm{sc}}(s,c,d,k^2,e,q),\\
 w\,\partial_k\beta(t,k)&=B_{\mathrm{sc}}(s,c,d,k^2,e,q).
\end{aligned}
$$

Here the right sides are the two polynomials obtained by substituting the five scaled rates below into the coefficient product rules. Lean verifies the identities for every real flight time and every $0<k<1$. The physical derivative theorem supplies the two derivatives, and the scalar coefficient theorem evaluates them. [Compiled physical coefficient proof](/projects/proof-atlas/se2-articles/#physical_coefficient_rates).

<span id="fold-scaled-rates"></span>**Scaling the five half-time rates.** Write $p=t/(2k)$, $m=k^2$, and use $s,c,d,e$ for the Jacobi values at $p$. At fixed flight time the motion of the half-time contributes a term to the amplitude rate. Substitution of the definition of gamma cancels both terms containing $p$:

$$
k(1-m)\left(\frac{msc-[e-(1-m)p]d}{k(1-m)}-\frac{p}{k}d\right)=msc-ed.
$$

Put $u=msc-ed$ and $w=k(1-m)d$. With a dot denoting the modulus rate at fixed flight time, the five scaled expressions reduce to

$$
\begin{aligned}
w\dot s &= cdu, & w\dot c &=-sdu,\\
w\dot d &=-m[(1-m)s^2+scu], & w\dot e &=-(p-e)(1-m)d+d^2u,\\
w\dot p &=-p(1-m)d .
\end{aligned}
$$

The same factor can now be distributed through the two product rules for the coefficients of the Jacobian. Lean verifies these scalar substitutions and both resulting polynomial expressions under the three hypotheses that $k$, $1-m$ and $d$ are nonzero. These product rules feed into the signed physical fold identity above. [Amplitude cancellation](/projects/proof-atlas/se2-articles/#scaled_amplitude_algebra) · [Five scaled rates](/projects/proof-atlas/se2-articles/#scaled_rates) · [Two product rules](/projects/proof-atlas/se2-articles/#scaled_products) · [Combined coefficient formula](/projects/proof-atlas/se2-articles/#scaled_coefficient_pair).

<span id="fold-affine-phase"></span>**An affine formula for the fold derivative.** Put $r=S^2$, $A=\alpha$, $B=\beta$, and $h=A-B$. A dot denotes the modulus derivative at fixed flight time, including the motion of the half-time $p=t/(2k)$. Use lower-case $s,c,d,e$ for the Jacobi values at $p$ and upper-case $S,C,D$ at the midpoint. The cancellation above gives the following shorter form:

$$
v(J_2)=\frac{2SD}{\Delta_0}
\left[\frac{2(1-r)h(ec-sd)}{1-m}
      -ksd\bigl(\dot A r+\dot B(1-r)\bigr)\right].
$$

To see why the bracket is affine in $r$, combine the two endpoint addition formulas before expanding. The terms from motion of the half-time cancel. The remaining squared midpoint factors simplify by $D^2+mS^2=1$ and $C^2=1-S^2$. No division by $S$ or $C$ is needed.

Now impose $J_2=Ar+B(1-r)=0$. This gives $hr=-B$ and $h(1-r)=A$. Define

$$
N=2Ah(ec-sd)-ksd(1-m)(A\dot B-B\dot A).
$$

On the open first sheet $h$ is nonzero, and the derivative is $2SDN/[\Delta_0 h(1-m)]$. Since $hD^2=A-(1-m)B$, the remaining comparison with the fold polynomial involves only half-time data:

$$
sd\,[A-(1-m)B]N=-(1-m)^2q^4e^4Q .
$$

Lean verifies the affine formula, its value on the sheet and the clearing of the prefactor. For the last displayed scalar equality, the bundled symbolic checker reads $Q$ from the Lean source, clears the denominators and reduces by the two half-time Jacobi square relations. Its rational polynomial remainder is exactly zero. The Lean coefficient proof above independently verifies the same equality. [Physical affine formula](/projects/proof-atlas/se2-articles/#physical_pencil) · [Zero-sheet substitution](/projects/proof-atlas/se2-articles/#sheet_evaluation) · [Open first-sheet value](/projects/proof-atlas/se2-articles/#physical_sheet_value) · [Cleared prefactor](/projects/proof-atlas/se2-articles/#cleared_sheet_kernel).

<span id="fold-modulus-derivatives"></span>**Differentiate the amplitude once.** Fix the Jacobi argument $u$, let $m=k^2$, and write $A$ for the amplitude, so that $F(k,A)=u$. Implicit differentiation gives $A_k=-d F_k$, where $d$ is the Jacobi function $\operatorname{dn}(u,k)$. With $s=\sin A$, $c=\cos A$ and $\gamma=\varepsilon(u)-(1-m)u$, this becomes

$$
 A_k=\frac{m s c-\gamma d}{k(1-m)}.
$$

The four modulus derivatives in the fold proof now follow by differentiating $s$, $c$, the positive square root $d$, and the second elliptic integral $E(k,A)$. The proof works at every real argument for $0<k<1$, including zeros of $s$ or $c$.

For the physical heading, write $R(k,u)=\arcsin(k s)$. At fixed $u$, its modulus derivative simplifies to $(sd-\gamma c)/(1-m)$. The heading is the initial rotation minus the terminal rotation. At fixed initial phase and flight time $t$, the terminal argument is $\psi+t/k$ and moves at rate $-t/k^2$. Since $R_u=kc$, this contributes $+(t/k)c_1$ to the heading derivative. This gives the full heading column used in the fold calculation. The physical fold calculation above completes the subsequent reduction to $Q$. [Jacobi functions in the source chart](/projects/proof-atlas/se2-articles/#jacobi_values) · [Implicit amplitude derivative](/projects/proof-atlas/se2-articles/#amp_rate) · [Jacobi sine](/projects/proof-atlas/se2-articles/#sn_rate) · [Jacobi cosine](/projects/proof-atlas/se2-articles/#cn_rate) · [Jacobi dn](/projects/proof-atlas/se2-articles/#dn_rate) · [Jacobi epsilon](/projects/proof-atlas/se2-articles/#epsilon_rate) · [Fixed-phase rotation](/projects/proof-atlas/se2-articles/#rotation_modulus) · [Moving-phase rotation](/projects/proof-atlas/se2-articles/#rotation_along) · [Physical heading](/projects/proof-atlas/se2-articles/#heading_eq) · [Initial-phase derivative](/projects/proof-atlas/se2-articles/#heading_phase_diff) · [Fixed-time heading derivative](/projects/proof-atlas/se2-articles/#heading_modulus).

<span id="fold-midpoint-identities"></span>**Midpoint calculation for the fold identity.** At fixed time and modulus, varying the initial phase moves the two endpoint phases $\tau-p$ and $\tau+p$ at the same rate. Subtracting their rotation rates and using the Jacobi addition formula gives $\theta_\psi=2ksSdD/\Delta_0$. Differentiating the reduced Jacobian at fixed $p$ gives $\partial_\tau J_2=2SCD(\alpha-\beta)$. Both statements are checked for the functions used in the endpoint calculation.

There is also a short way to remove the midpoint phase from one denominator. On $J_2=0$, the unit-circle identity gives $(\alpha-\beta)S^2=-\beta$. Multiply by $ms^2$ and use $d^2=1-ms^2$ to obtain $\Delta_0(\alpha-\beta)=\alpha-d^2\beta$, without dividing by the coefficient difference. Lean also verifies the two endpoint identities for $\gamma(u)=\varepsilon(u)-(1-m)u$. The external symbolic calculation reduces the numerator from 240 terms to 155, cancels the midpoint gamma and leaves an exact zero residual in the final polynomial identity. The six finite-difference checks gave a largest relative discrepancy of $2.87\times 10^{-20}$. The independent Lean proof above verifies the kernel derivative identity analytically and by exact polynomial reduction. [Jacobian phase derivative](/projects/proof-atlas/se2-articles/#phase_J2) · [Zero-sheet denominator](/projects/proof-atlas/se2-articles/#sheet_delta) · [Endpoint gamma difference](/projects/proof-atlas/se2-articles/#gamma_increment) · [Initial gamma](/projects/proof-atlas/se2-articles/#gamma_initial) · [Midpoint heading derivative](/projects/proof-atlas/se2-articles/#midpoint_heading_rate) · [Physical initial-phase derivative](/projects/proof-atlas/se2-articles/#physical_heading_phase).

<span id="fold-polynomial-certificate"></span>The nineteen-term polynomial $Q$ is strictly positive on the open first sheet and at its supercritical upper edge. Lean checks the original 216 positive rational coefficients by grouping the polynomial identity by powers of $L=(1-m)/m$. The Jacobi identities and the first-bracket bounds place the actual source inside the certificate domain. Its last margin can vanish when $ab=1$ because the first sum stays strictly positive there. This verifies the polynomial-sign clause of the fold theorem. The identity relating $Q$ to the derivative in the kernel direction is a separate step in the fold classification. [Inspect the polynomial identity](/projects/proof-atlas/se2-articles/#certificate_identity), [the change of variables](/projects/proof-atlas/se2-articles/#Q_scale) and [positivity at the physical source](/projects/proof-atlas/se2-articles/#open_and_edge_Q_positive).

## First variation isolates the kernel

On Hamiltonian energy $H=1/2$, the first variation pairs the terminal covector with the two parameter variations to zero, while its pairing with the time velocity is one. Hence a null vector of the full differential has zero time component.

Lean verifies the full first-variation lemma for both rotation signs. In the physical coordinates of this paper, the terminal covector evaluates every endpoint variation to its time component. This gives both zero angular pairings, the unit velocity pairing and the rank formula in one calculation. [Inspect the compiled proof and manuscript passage](/projects/proof-atlas/se2-articles/#paper_first_variation).

On the open first sheet the heading derivative $\theta_\psi$ is nonzero. Therefore the map has corank one there, and a kernel generator is

$$v=(\theta_k,-\theta_\psi,0).$$

This also explains why differentiating at fixed scaled time $p$ requires care: the geometric kernel holds physical time $t$ fixed. Since $t=2kp$, changing $k$ changes $p$ along that kernel.

## The polynomial that recognizes a fold

The manuscript expresses the derivative of the determinant along $v$ as an explicit nonzero factor times a polynomial $Q$ in the Riccati variables of Article A. On an open sheet, a nonzero kernel derivative establishes the fold condition.

The first-sheet positivity proof changes variables to a positive parameter and three variables in the open unit cube. After an explicit positive scaling, it gives the exact identity

$$P=S_0+\mathsf B S_B+\mathsf Z S_Z,$$

with $\mathsf B>0$, $\mathsf Z\ge0$ and each $S$ a sum of positive Bernstein-basis products. The table contains **216 strictly positive rational coefficients**. Its identity and scaling are checked with exact fractions. Thus the positivity argument is algebraic, rather than an extrapolation from a color plot or a floating-point sample.

Later right-sheet sign statements have their own domain and rational certificates. Neither this positivity identity nor a local fold test establishes the global incidence-count conjecture.

</div>

{% include se2-figure.html mode="caustic" kicker="The image of the rank loss" title="A slice through the conjugate locus" caption="The figure varies the modulus and chooses an ordinal conjugate point. It is a sampled plane projection, not a proof of embedding or a full three-dimensional singularity classifier. Paths can cross in projection while their endpoint headings differ." %}

<div class="l-body" markdown="1">

## Edges and the critical point

The manuscript distinguishes the open sheets from their seams:

- The Maxwell edge of the first caustic is a cusp edge.
- Its half-period edge is a cusp below the critical modulus.
- Above the critical modulus, the first-sheet edge at the zero of $\alpha_1$ is a fold.
- At $k=k_0$ the relevant seams meet in a corank-two point, classified through a generating-family calculation as $D_4^+$.

<span id="edge-differential"></span>At the Maxwell edge the two spatial phase derivatives are multiples of the same root function $f_1(p)$, and the heading phase derivative vanishes. Thus the initial-phase vector belongs to the kernel wherever $f_1(p)=0$ on this edge. [Phase derivatives](/projects/proof-atlas/se2-articles/#edge_phase_derivatives) · [Physical kernel vector](/projects/proof-atlas/se2-articles/#maxwell_phase_kernel).

At $(p,\tau)=(2K,K)$, put $A=4(2E-K)$ and $k^{\prime}=\sqrt{1-k^2}$. For rotation sign $\sigma$, in the source coordinates $(t,\psi,k)$ the full differential sends a variation to
$$
 (\delta x,\delta y,\delta\theta)=
 \left(-\sigma\,\delta t+\sigma A\,\delta k,
       -\frac{\sigma k A}{k^{\prime}}\,\delta k,0\right).
$$
One way to obtain the modulus column is to differentiate the endpoint along the curve with return time $t=4kK$ and initial phase $\psi=-K$. The phase column vanishes there. Subtracting the time variation gives the derivative at fixed time. For $A\ne0$ the kernel is the phase line. At $A=0$ it is the entire plane $\delta t=0$. [Return endpoint](/projects/proof-atlas/se2-articles/#period_edge_endpoint) · [Complete differential](/projects/proof-atlas/se2-articles/#period_edge_differential) · [Kernel dimension](/projects/proof-atlas/se2-articles/#period_edge_kernel_dimension) · [Uniqueness of the critical modulus](/projects/proof-atlas/se2-articles/#unique_corank_two_period_edge).

<span id="critical-image-axis"></span>At the critical modulus, in the article’s half-angle coordinates the same variation gives $\delta U=\delta W=0$ and $\delta V=\sigma\,\delta t/2$. Consequently the image is the full $V$-axis and $U,W$ supply the two transverse target coordinates used in the umbilic calculation. The higher derivatives and versality condition are further steps in that classification. [Target chart](/projects/proof-atlas/se2-articles/#edge_half_coordinates_eq) · [Critical differential](/projects/proof-atlas/se2-articles/#critical_half_differential) · [Exact image](/projects/proof-atlas/se2-articles/#critical_half_range).

<span id="critical-cubic-algebra"></span>The algebraic part of the manuscript starts from the generating cubic $F(x,y)=a x^2y+(b/3)y^3$ at the critical modulus. Here $a,b>0$, so $F=y(a x^2+(b/3)y^2)$ has precisely one real projective zero. Setting $x=1$ gives the cubic $(b/3)y^3+ay$ with discriminant $-4a^3b/3<0$. [Pairing constraints](/projects/proof-atlas/se2-articles/#pairing_constraints) · [Real zero set](/projects/proof-atlas/se2-articles/#cubic_real_zero_iff) · [Discriminant](/projects/proof-atlas/se2-articles/#critical_discriminant).

The Jacobi algebra is the quotient of the polynomial ring by the two partial derivatives of $F$. In that quotient $xy=0$ and $y^2=-(a/b)x^2$. Multiplying these relations eliminates every monomial of degree at least three. Comparing the constant, linear and pure quadratic coefficients proves that each class has exactly one representative $r+s x+t y+u x^2$. The regular parameter contributes a positive multiple of $x^2$, which supplies the direction missing from the two linear classes. [Gradient ideal](/projects/proof-atlas/se2-articles/#cubic_gradient_ideal) · [Unique representatives](/projects/proof-atlas/se2-articles/#critical_jacobi_coordinates) · [Parameter class](/projects/proof-atlas/se2-articles/#parameter_class_independent).

For the rescaled cubic $x^2y+y^3$, Lean also checks that the five quartic multiples of its partial derivatives listed in the paper form a basis. These results verify the polynomial calculations for the printed jet. The physical coordinate derivatives are checked below. The smooth equivalence of germs remains an open formalization step. [Quartic basis](/projects/proof-atlas/se2-articles/#quartic_jet_basis).

<span id="physical-critical-jet"></span>The five quadratic coefficients can also be recovered from the physical endpoint. Write $e=K(k)=2E(k)$ and $h=\sqrt{1-k^2}$ at the critical modulus. At the critical source $(A,B)=(\pi,\pi/2)$ the three diagonal second derivatives of $U$, in the order $A,B,k$, are
$$
 e k^2h,\qquad e k^2/h,\qquad -e/h^3 .
$$
The three mixed terms vanish. For example, on the full slice $A=\pi$ the first amplitude derivative is zero for every admissible $k$ and every $B$. Differentiating that identity supplies two of the mixed terms. [Physical amplitude chart](/projects/proof-atlas/se2-articles/#geometric_target_components) · [Coordinate derivatives](/projects/proof-atlas/se2-articles/#critical_U_partials).

Let $z$ denote the regular variation and $x,y$ the two kernel variations. In the manuscript’s frame the amplitudes vary by $\delta A=z/k-ey$ and $\delta B=x$, and the modulus varies by $\delta k=kh^2y$. The three first derivatives of $V$ give $\delta V=z$. Half the contraction of the $U$ second derivatives with this direction yields
$$
 \frac{eh}{2}z^2+a x^2+b y^2+c zy .
$$
This isolates the pure regular square removed in the manuscript. Along the same straight source line, $W$ is the square of the line parameter times a continuous factor whose value at zero is $ekxy-zx$. Thus the two coefficient calculations use the actual endpoint in the displayed frame. The source change to the regular coordinate is proved below. [Regular direction](/projects/proof-atlas/se2-articles/#critical_regular_coordinate) · [Spatial quadratic form](/projects/proof-atlas/se2-articles/#geometric_U_quadratic) · [Heading quadratic term](/projects/proof-atlas/se2-articles/#geometric_heading_jet).

<span id="critical-regular-chart"></span>At the critical source, one can take $\sigma=V-V_0$ as an exact coordinate. Keep $B$ and $k$ as the other two coordinates. Any vector in the kernel of this change must have zero $B$ and $k$ components. Its remaining component is multiplied by $\partial_A V=k$, which is positive. The derivative is therefore invertible. The inverse function theorem gives an open chart on which the inverse preserves $B,k$ and satisfies $V=V_0+\sigma$. Lean also proves smoothness of the inverse at the base image. Smoothness of the forward map follows from joint smoothness of the two incomplete elliptic integrals, whose first derivatives close on those same integrals and elementary functions. The heading calculation in these coordinates follows below. [Elliptic integrals](/projects/proof-atlas/se2-articles/#incomplete_integrals_smooth) · [Physical coordinate](/projects/proof-atlas/se2-articles/#physicalV_smooth) · [Forward map](/projects/proof-atlas/se2-articles/#regular_coordinates_smooth) · [Local inverse](/projects/proof-atlas/se2-articles/#critical_regular_chart).

<span id="straightened-heading"></span>Why does the heading quadratic survive the nonlinear coordinate change? At the critical phase both factors in $W=-k\sin A\cos B/h(A,k)$ vanish, where the denominator is the amplitude speed $\sqrt{1-k^2\sin^2 A}$. Along a differentiable curve through that point, each vanishing factor is the curve parameter $t$ times a function continuous at zero. Their product therefore contributes $-k A^{\prime}(0)B^{\prime}(0)$ to the coefficient of $t^2$. A straight line in the exact regular chart lifts to a curve with $A^{\prime}(0)=z/k-Ky$ and $B^{\prime}(0)=x$, so its heading coefficient is $Kkxy-zx$. Here $z$ is the rate of change of $\sigma$. The target change subtracting $c(V-V_0)^2$ from $U$ is also smooth and invertible for every $c$. The spatial calculation follows below. [Heading along curves](/projects/proof-atlas/se2-articles/#heading_along_curve) · [Target change](/projects/proof-atlas/se2-articles/#regular_square_shear) · [Frame derivative](/projects/proof-atlas/se2-articles/#regular_frame) · [Heading in the exact chart](/projects/proof-atlas/se2-articles/#straightened_heading).

<span id="straightened-spatial-quadratic"></span>For the spatial coordinate $U$, all three first partial derivatives vanish at the critical source. The second derivative along a smooth lifted line is therefore the Hessian on its tangent twice. The term containing the acceleration is multiplied by $dU=0$. Symmetry of the Hessian lets the six coordinate derivatives determine this contraction. In the exact regular chart a line satisfies $V-V_0=tz$, so subtracting $Kk^{\prime}(V-V_0)^2/2$ from $U$ cancels precisely its pure regular square. Half the second derivative of the resulting spatial coordinate is $a x^2+b y^2+c zy$. The same lifted line gives $Kkxy-zx$ for the heading. These two formulas recover the singular quadratic part. Constructing the generating family and proving the smooth classification remain open in Lean. [Chain rule at a stationary point](/projects/proof-atlas/se2-articles/#stationary_curve_second) · [Spatial smoothness](/projects/proof-atlas/se2-articles/#physicalU_smooth) · [Vanishing differential](/projects/proof-atlas/se2-articles/#physicalU_stationary) · [Hessian in the frame](/projects/proof-atlas/se2-articles/#physicalU_hessian_frame) · [Both singular quadratics](/projects/proof-atlas/se2-articles/#straightened_singular_quadratics).

The later-cell seam statements require their own labels and conditions; they are given in the PDF. The $D_4^+$ argument uses the intrinsic cubic sign **and** the parameter classes needed for versality. These are separate requirements. A quartic zero of the scalar determinant along one curve is not enough to infer that classification.

The reviewed source statements for Morin and generating-family recognition are explicitly located in the manuscript. The literature record still contains full-text and edition gaps; the existence of an Obsidian note is not a substitute for a checked source theorem.

## Embedding has a target-space boundary

An explicit half-angle chart parametrizes the first caustic in eight patches. Within each open patch, a slope argument establishes injectivity of the spatial chart, and hence of the full endpoint chart.

<span id="slope-between-seams"></span>At fixed modulus the slope $H=V/U$ increases from zero at the Maxwell seam to $H_1(k)$ at the upper seam. On the fundamental patch, $H=(k/k^{\prime})a\sqrt{ab}$, where $k^{\prime}=\sqrt{1-k^2}$. The logarithmic derivative is positive because both $a$ and $ab$ have positive derivatives. Inverting the atlas coordinate preserves this sign. [Inspect the slope identity](/projects/proof-atlas/se2-articles/#patch_slope_ratio), [the derivative in the atlas coordinate](/projects/proof-atlas/se2-articles/#patch_atlas_slope) and [the range including both seams](/projects/proof-atlas/se2-articles/#patch_slope_range).

There is a short bound for the upper slope. At the upper seam $ab=1$. Write $s=\operatorname{sn}p$, $c=\operatorname{cn}p$, $d=\operatorname{dn}p$ and $e=\varepsilon(p)$. Then $b=-c+(d/e)s$ is the scalar product of the unit vector $(-c,s)$ with $(1,d/e)$. Here $0<d/e<1$, since $d\le1$ and $e>E(k)\ge1$. Cauchy's inequality gives $b\le\sqrt2$. Together with the upper estimate this proves

$$\frac{k}{\sqrt2\,k^{\prime}}\le H_1(k)\le\frac{k}{k^{\prime}}.$$

The upper equality holds precisely for $k\le k_0$. The bounds give both limits, at zero and at one, directly. Lean also verifies strict increase through $k_0$. The supercritical monotonicity proof is given below. [Inspect the lower estimate](/projects/proof-atlas/se2-articles/#upper_slope_lower), [the equality condition](/projects/proof-atlas/se2-articles/#upper_slope_regime) and [the limit at one](/projects/proof-atlas/se2-articles/#upper_slope_infty).

<span id="supercritical-energy"></span>The appendix needs the strict energy bound $e>3/2$ at the supercritical endpoint. It follows directly from the endpoint equation. Put $s=\operatorname{sn}p$, $g=-\operatorname{cn}p$, $d=\operatorname{dn}p$, and $\delta=1-k^2$ at $p=p_\alpha$. On the first quarter period the speed $w=\sqrt{1-k^2\sin^2\theta}$ satisfies $(w-\cos\theta)(w+\cos\theta)=\delta\sin^2\theta$ and $w+\cos\theta\le2$. Integration gives $E\ge1+\pi\delta/8$. The derivative of $\varepsilon+\operatorname{sn}$ is $d(d+\operatorname{cn})\ge0$, so $e+s\ge E+1>2+\delta/4$. The edge equation gives $es<gd$. Since $2gd\le g^2+d^2=2(1-s^2)+\delta s^2$, combining this with $e>2-s$ gives $s<1/2+\delta/4$. Subtracting yields $e>3/2$. [Inspect the complete-integral estimate](/projects/proof-atlas/se2-articles/#complete_second_margin) and [the endpoint argument](/projects/proof-atlas/se2-articles/#supercritical_energy_bound).

Lean also proves the other two appendix estimates on the actual endpoint. Together they give $-F_-G>0$ in the derivative calculation, and the amplitude derivative of the constraint $X=0$ is strictly negative. The derivative along the moving endpoint is computed below. [Inspect all three bounds](/projects/proof-atlas/se2-articles/#appendix_edge_bounds), [the sign factors](/projects/proof-atlas/se2-articles/#upper_edge_sign) and [the transverse derivative](/projects/proof-atlas/se2-articles/#upper_edge_transverse).

<span id="moving-upper-slope"></span>Why does implicit differentiation select the actual upper endpoint? Its time is the maximum of the first conjugate time over a fixed circle of normalized phases. Compactness makes that maximum continuous in the modulus, and the inverse amplitude chart gives a continuous endpoint $A(k)$. At a supercritical modulus the constraint $X(k,A(k))=0$ has $X_A<0$. Local uniqueness therefore identifies the actual endpoint with the differentiable implicit branch. For the upper slope $H_1(k)=H(k,A(k))$, eliminating the amplitude derivative gives
$$
\frac{dH_1}{dk}=\frac{H_k X_A-H_A X_k}{X_A}.
$$
Lean proves this formula on the supercritical branch and continuity of the upper slope through the critical modulus. The sign calculation below proves strict increase. [Inspect the maximum argument](/projects/proof-atlas/se2-articles/#continuous_upper_time), [the implicit branch](/projects/proof-atlas/se2-articles/#moving_edge_differentiable), [the derivative](/projects/proof-atlas/se2-articles/#moving_upper_derivative) and [continuity](/projects/proof-atlas/se2-articles/#upper_slope_continuous).

<span id="upper-slope-monotonicity"></span>There is a shorter way to organize the sign calculation. Write the upper slope as $H_1=(k/k^{\prime})a$. On the upper endpoint the two factors satisfy $ab=1$. Differentiating this identity along the endpoint eliminates the velocity of its amplitude. In the resulting numerator, all four partial derivatives of $a$ and $b$ are taken at fixed modulus or fixed amplitude. On substituting the endpoint ratios, the numerator has the sign of $-F_-G$, which is strictly positive by the appendix bounds. This proves strict increase above the critical modulus. Continuity at the critical modulus and the explicit formula below it give strict increase on the whole interval $(0,1)$. [Inspect the constraint identity](/projects/proof-atlas/se2-articles/#edge_factor_constraint), [the four endpoint derivatives](/projects/proof-atlas/se2-articles/#actual_edge_factor_rates), [the rational identity](/projects/proof-atlas/se2-articles/#normalized_edge_determinant) and [the full-interval theorem](/projects/proof-atlas/se2-articles/#upper_slope_strictMono).

<span id="slope-levels"></span>Fix a positive slope $h$. The endpoint limits, continuity and strict increase give a unique threshold modulus $\kappa(h)$ with $H_1(\kappa(h))=h$. At fixed modulus the slope increases strictly from zero to $H_1(k)$ as the scaled time runs between the seams. Consequently the level has one interior source time for each $\kappa(h)<k<1$ and none elsewhere. This proves the first step of the open-patch embedding argument. Rolle’s theorem reduces injectivity to nonvanishing of the projection determinant, as explained below. [Inspect the inverse threshold](/projects/proof-atlas/se2-articles/#unique_slope_threshold), [the unique source time](/projects/proof-atlas/se2-articles/#open_slope_fiber) and [the exact modulus interval](/projects/proof-atlas/se2-articles/#slope_level_moduli).

<span id="projection-level-derivative"></span>The sign needed for orientation is stronger than what injectivity requires. Use scaled time $p$ on the fundamental patch. Along a fixed slope $H=V/U=h$, implicit differentiation gives
$$
\frac{dU}{dk}=\frac{U_k V_p-U_p V_k}{U H_p}.
$$
Both factors in the denominator are positive. If two moduli on the same level gave the same $U$, Rolle’s theorem would force the numerator to vanish between them. Lean proves this implication for the actual parametric coordinates and identifies the implicit branch with the unique first-sheet source. [Inspect the coordinate identification](/projects/proof-atlas/se2-articles/#patchUV_eq), [the derivative formula](/projects/proof-atlas/se2-articles/#levelU_projection_derivative) and [the conditional injectivity theorem](/projects/proof-atlas/se2-articles/#patch_injective_of_det_ne).

<span id="physical-half-angle-endpoint"></span>Why do the signed formulas describe the physical endpoint? Set $p=t/(2k)$ and let $\tau$ be the midpoint phase. The endpoint angle is the difference of two rotation angles. Dividing the difference of their sines by the sum of their cosines gives $W=\tan(\theta/2)=-k\,\mathrm{sn}(p)\,\mathrm{cn}(\tau)/\mathrm{dn}(p)$. The denominator in the half-angle identity is positive because both cosines are values of $\mathrm{dn}$. Substituting into the two spatial coordinates gives the stated $U,V$ for every phase and time. On the first sheet the signs of $\mathrm{sn}(\tau)$ and $\mathrm{cn}(\tau)$ select the signed patch. [Inspect the endpoint identity](/projects/proof-atlas/se2-articles/#half_angle_atlas) and [the phase-to-patch identification](/projects/proof-atlas/se2-articles/#signed_endpoint_eq).

<span id="open-patch-determinant"></span>The polynomial $Q$ used in the fold proof also controls injectivity. Differentiate $U^2$ and $H^2$ using modulus and amplitude as coordinates. Write $m=k^2$, $s=\sin A$ and $g=-\cos A$. Clearing denominators factors the determinant of the scaled derivatives as
$$
-2md^2 Q\big((b-a)(1-m)s^2+bg(g-a)\big).
$$
The bracket bounds give $b>g>a>0$, so both terms in parentheses are positive. Positivity of $Q$ gives a strict sign throughout the patch. Restoring the scale factors and changing back to $(k,p)$ gives $U_kV_p-U_pV_k>0$. [Inspect the factorization](/projects/proof-atlas/se2-articles/#projection_factorization) and [the determinant in physical coordinates](/projects/proof-atlas/se2-articles/#patch_projection_positive).

<span id="open-patch-embedding"></span>It follows that $U$ increases along each positive slope level. Two sources with the same projected coordinates would have the same slope and the same $U$, so they coincide. The nonzero determinant also gives a local inverse. Together these facts make the projection an open embedding. Passing to $(z,k)$, reflecting the coordinates, and adjoining the continuous third coordinate gives a topological embedding for each signed parametric patch. [Inspect global injectivity](/projects/proof-atlas/se2-articles/#fundamental_patch_injective) and [the signed embedding](/projects/proof-atlas/se2-articles/#signed_atlas_embedding).

The small-modulus limit tends to the identity, while the separatrix limit leaves compact sets. Properness must therefore be stated into **SE(2) with the identity removed**. Into the whole group, a sequence approaching the omitted small-modulus endpoint disproves that properness claim. The corrected statement and seam identifications are in the manuscript; the plane projection above does not prove them.

## The incidence bridge to the scalar inverse

Article C reconstructs rotating sources from integer intersections of a target-dependent function $N$. A critical integer intersection is a singular source. This turns questions about incidences of conjugate sheets into questions about critical points and integer levels of $N$.

Primes below differentiate along the scalar inverse chart. The useful conditional predicate at an interior critical point is

$$N''<0\qquad\text{or}\qquad N<\tfrac12\ \text{ and }\ R<L(m),$$

Here $R=\sqrt{x^2+y^2}$ and $L(m)=4(K(m)-E(m))$. The implication requires a nonzero spatial target, a strict heading $0<\lvert\theta\rvert<\pi$, the off-seam condition $x\cos(\theta/2)+y\sin(\theta/2)\ne0$, and a **maximal** admissible component of the scalar inverse. Assume the predicate holds at every critical point with $N\ge1/2$ and at every interior local minimum; any critical points in the excluded regions need separate arguments. Then there is at most one critical point at levels $\ge1$, and at most two solutions at each positive integer level. The uniqueness threshold is **one**, not one half.

A locally certified low-level minimum is compatible with this statement. In fact, six selected targets have such dips below one, which rule out unrestricted all-real-level unimodality. They do not refute the positive-integer-level conjecture.

## What the interval run establishes

For endpoint-amplitude lifts $\varphi_0,\varphi_1$, set $\mu=(\varphi_0+\varphi_1)/2$ and $\Delta\varphi=\varphi_1-\varphi_0$. Reflection and period symmetries reduce the midpoint to $\mu\in[0,\pi/2]$. The endpoint-coordinate box is

$$0.02\le m\le0.98,\qquad 0\le\mu\le\pi/2,
\qquad 0.02\le\Delta\varphi\le2\pi-0.02.$$

The original interval certificate was withdrawn after two enclosure defects were found: incomplete integrals at negative amplitudes and varying quadratic square roots incorrectly tightened as constants. The current calculation uses repaired primitives and source-bound, resumable proof records.

The initial replay validated 38,400 grid cells and retained 304 unresolved boxes in 32 cells. Six of those boxes lay outside the rounded exclusion quoted in the October PDF. The subsequent audit withdrew that volume estimate and used the exact union of grid cells.

Later interval certificates closed all 304 residual boxes. The last 16 closed with 6,029 new interval leaves. This establishes the predicate across the grid outside the bisector slab, two corner regions and the double-flip tube. Separate arguments cover the two corners and, on compact modulus sets, a neighborhood of the double flip. Its proved width has yet to reach the boundary of the full tube. The remaining slab and relevant regimes outside the grid also affect the global count.

## Status and reproducibility

This is a **research draft**. Exact local certificates, geometric recognition and selected independent differential checks support their scoped statements. The global incidence/count conjecture, excluded-domain arguments and publication checks remain open.

The [snapshot manifest](/public/research/se2/se2-provenance.json) records the October PDF, TeX and original audit totals. The November update above follows the subsequent certificate-domain and short-arc closure reviews. The full interval computation was last run by the research project.

Read the complete 31-page manuscript above for all charts, seam hypotheses and proof details. Continue to [Article C](/articles/se2-geodesic-counts/) for the exact inverse map and its count statements, or return to [the unified program](/mathematics/2026/10/07/se2-geodesics-research-program/).

[Inspect the Lean proof step and its manuscript passage in Proof Atlas](/projects/proof-atlas/se2-articles/#se2-conjugate-locus).

</div>
