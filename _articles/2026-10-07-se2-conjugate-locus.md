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
<script defer src="/public/js/se2/article-passages.js"></script>

<div class="l-body" markdown="1">

<div class="se2-review"><strong>Author manuscript · research draft; excluded-domain arguments open.</strong> This web companion states the principal results and explains their arguments. The complete hypotheses, detailed proofs, figures and bibliography are in the full manuscript linked below. This page is an editorial adaptation; it adds no theorem and does not claim journal peer review.</div>

<div class="se2-manuscript"><a href="/public/research/se2/first_caustic_se2.pdf">Read the full manuscript · 31 pages</a><a href="/public/research/se2/first_caustic_se2.tex">TeX snapshot</a> <a href="/public/research/se2/editions/e9065a352b303960117241373817571653b7a00011860aa3004d1e1c8b164405/first_caustic_se2.tex">TeX used in the proof reader</a><a href="/mathematics/2026/10/07/se2-geodesics-research-program/">The SE(2) program</a></div>


## The image of the singular sources

Use the standard metric of [Article A](/articles/se2-conjugate-times/) and rotating source coordinates $(\psi,k,t)$. A conjugate time is a zero of the differential's determinant. Its endpoint belongs to the conjugate locus.

The time equation tells us where to look, but the geometry of the image needs more information. A rank loss of one and a rank loss of two require different analyses. Even at corank one, the behavior along the kernel distinguishes an ordinary fold from a cusp.

The manuscript studies the first caustic, the later sheets and the target-incidence question. Its fold/cusp results and its global count criterion use separate certificates with separate domains.

<details markdown="1">
<summary>How the determinant gives the fold test</summary>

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

<span id="first-sheet-kernel-line"></span>**The kernel in physical coordinates.** In the order (time, initial phase, modulus), the full endpoint differential on the open first sheet has kernel generated by the nonzero vector $v=(0,\theta_k,-\theta_\psi)$. A stationary variation has zero time component by first variation. Its two remaining components annihilate the heading row. The signed derivative of the reduced Jacobian makes that row independent of the reduced Jacobian row. Since the endpoint determinant vanishes, a nonzero stationary variation exists and spans this line. Thus the endpoint differential has rank two, including at the critical modulus whenever the phase lies on the open sheet. [Transversality](/projects/proof-atlas/se2-articles/#fixed_time_transverse) · [Fixed-time kernel](/projects/proof-atlas/se2-articles/#paper_fixed_time_kernel_iff) · [Heading columns](/projects/proof-atlas/se2-articles/#paper_heading_columns) · [Kernel line](/projects/proof-atlas/se2-articles/#first_sheet_kernel_line) · [Rank](/projects/proof-atlas/se2-articles/#first_sheet_rank).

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

</details>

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

<span id="right-sheet-face"></span>On every open right sheet, the fold polynomial $Q$ is negative. The reason is that the scaled polynomial $-Q/g^2$ is a concave quadratic in $g^2$, so its two boundary signs control its interior. Below the critical modulus the sign stays negative at the endpoint $ab=1$. At the critical modulus that endpoint meets the period center, where $Q=0$. [Read the sign proof](/projects/proof-atlas/se2-articles/#right_sheet_sign_chart).

</div>

{% include se2-figure.html mode="caustic" kicker="The image of the rank loss" title="A slice through the conjugate locus" caption="The figure varies the modulus and chooses an ordinal conjugate point. It is a sampled plane projection, not a proof of embedding or a full three-dimensional singularity classifier. Paths can cross in projection while their endpoint headings differ." %}

<div class="l-body" markdown="1">

## Edges and the critical point

The manuscript distinguishes the open sheets from their seams:

- The Maxwell edge of the first caustic is a cusp edge.
- Its half-period edge is a cusp below the critical modulus.
- Above the critical modulus, the first-sheet edge at the zero of $\alpha_1$ is a fold.
- At $k=k_0$ the relevant seams meet in a corank-two point, classified through a generating-family calculation as $D_4^+$.

<details markdown="1">
<summary>The differential and the cubic at the critical point</summary>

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

</details>

The later-cell seam statements require their own labels and conditions; they are given in the PDF. The $D_4^+$ argument uses the intrinsic cubic sign **and** the parameter classes needed for versality. These are separate requirements. A quartic zero of the scalar determinant along one curve is not enough to infer that classification.

The reviewed source statements for Morin and generating-family recognition are explicitly located in the manuscript. The literature record still contains full-text and edition gaps; the existence of an Obsidian note is not a substitute for a checked source theorem.

<span id="every-sheet-signs"></span>In every cell the fold polynomial is positive on the left sheet and negative on the right. At the critical modulus the sheets meet at the period center, where the polynomial vanishes. The geometric classification at these seams has its own proof obligations. [Left-sheet proof](/projects/proof-atlas/se2-articles/#left_sheet_sign_chart) · [Every-sheet theorem and coverage](/projects/proof-atlas/se2-articles/#statement-first_caustic_se2-thm-every-sheet).

<span id="embedding-has-a-target-space-boundary"></span>

## How the strip meets its seams

<span id="closed-strip"></span>The eight patches of the first caustic meet along two kinds of seam. The lower seam has $V=0$ and the upper seam has $W=0$. Flipping the sign of the zero coordinate fixes the point. The other two signs distinguish four copies of each seam. [Closed-strip theorem and Lean coverage](/projects/proof-atlas/se2-articles/#statement-first_caustic_se2-thm-closed).

<details markdown="1">
<summary>How the endpoint identifies a point on a seam</summary>

<span id="closed-seam-coordinates"></span>On the lower seam the endpoint recovers the positive modulus $k$ from

$$k^2=\frac{W^2(1+U^2)}{U^2(1+W^2)}.$$

Since $U>0$ on the fundamental patch, taking the positive square root gives a continuous inverse. On the upper seam, the slope $V/U$ increases continuously with $k$, including at the critical modulus. It distinguishes points along that seam. [Lower-seam proof](/projects/proof-atlas/se2-articles/#lower_seam_embedding) · [Upper-seam proof](/projects/proof-atlas/se2-articles/#upper_seam_embedding).

Two reflected points on the same kind of seam coincide precisely when their moduli and both nonzero coordinate signs agree. A lower point and an upper point always differ, because only the lower one has $V=0$. [Lower reflections](/projects/proof-atlas/se2-articles/#lower_seam_incidence) · [Upper reflections](/projects/proof-atlas/se2-articles/#upper_seam_incidence) · [Separation of the two seams](/projects/proof-atlas/se2-articles/#opposite_seams_disjoint).

</details>

<details markdown="1">
<summary>Why slope orders the points in a patch</summary>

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

<span id="projection-restriction"></span>The [phase derivative is positive](/projects/proof-atlas/se2-articles/#physical_phase_partial) throughout the fundamental patch. Along the constraint surface both tangent directions have zero constraint derivative. Expanding the ambient determinant along that row gives the [signed determinant of the physical projection](/projects/proof-atlas/se2-articles/#physical_restriction). The minus sign comes from placing the eliminated phase in the middle column. Passing from $(U,V)$ to $(U^2,(V/U)^2)$ [multiplies oriented area by $4V/U$](/projects/proof-atlas/se2-articles/#ambient_to_squared_det), positive throughout this patch.

<span id="closed-strip-time"></span>The half-time increases with the midpoint coordinate. Tracking it at two nearby fixed coordinates bounds its variation as the modulus changes, giving [continuity up to both seams](/projects/proof-atlas/se2-articles/#closed_strip_time_continuous).

<span id="open-patch-determinant"></span>The [physical projection determinant](/projects/proof-atlas/se2-articles/#ambient_projection_certificate) contains the fold certificate times an explicit positive factor on the fundamental patch. In modulus and amplitude coordinates, [the determinant for $U^2$ and $H^2$](/projects/proof-atlas/se2-articles/#square_projection_certificate) gives the factorization below. Write $m=k^2$, $s=\sin A$ and $g=-\cos A$. Clearing denominators factors the determinant of the scaled derivatives as
$$
-2md^2 Q\big((b-a)(1-m)s^2+bg(g-a)\big).
$$
The bracket bounds give $b>g>a>0$, so both terms in parentheses are positive. Positivity of $Q$ gives a strict sign throughout the patch. Restoring the scale factors and changing back to $(k,p)$ gives $U_kV_p-U_pV_k>0$. [Inspect the factorization](/projects/proof-atlas/se2-articles/#projection_factorization) and [the determinant in physical coordinates](/projects/proof-atlas/se2-articles/#patch_projection_positive).

</details>

<span id="open-patch-embedding"></span>It follows that $U$ increases along each positive slope level. Two sources with the same projected coordinates would have the same slope and the same $U$, so they coincide. The nonzero determinant also gives a local inverse. Together these facts make the projection an open embedding. In $(z,k)$ the [fundamental determinant is negative](/projects/proof-atlas/se2-articles/#fundamental_atlas_orientation). Reflections preserve nonvanishing, so adjoining the third coordinate gives an embedding on each signed patch. [Inspect global injectivity](/projects/proof-atlas/se2-articles/#fundamental_patch_injective) and [the signed embedding](/projects/proof-atlas/se2-articles/#signed_atlas_embedding).

<span id="strip-escape"></span>Why does the whole strip escape as $k$ approaches one? By half a period, every path has advanced $2(K-E)$ along its longitudinal axis. That displacement increases with time, and every point of the first strip occurs later. The spatial radius is therefore at least $2(K-E)$, which tends to infinity independently of phase. [Lean proof of uniform escape](/projects/proof-atlas/se2-articles/#first_strip_escapes).

<span id="strip-collapse"></span><span id="strip-limit"></span>As $k$ approaches zero, [the whole strip approaches the identity](/projects/proof-atlas/se2-articles/#first_strip_collapses). The identity is the [only missing limit point](/projects/proof-atlas/se2-articles/#closed_strip_image_closure). Adding it to a convergent sequence of endpoints gives a compact target, but the corresponding moduli approach zero outside the strip. This is [why properness fails in the full pose space](/projects/proof-atlas/se2-articles/#fundamental_strip_not_proper).

<span id="strip-confinement"></span><span id="strip-properness"></span>A compact set of poses that excludes the identity can only be reached from [a closed interval of moduli inside $(0,1)$](/projects/proof-atlas/se2-articles/#first_strip_compact_pose). The midpoint coordinate also lies in a closed interval. Continuity of the endpoint makes the inverse image closed in this compact rectangle, so the [strip map is proper](/projects/proof-atlas/se2-articles/#closed_strip_pose_proper). <span id="strip-embedding"></span>The interior and the two seams have distinct coordinate signs. Each piece is injective, so properness gives an [embedding of the whole strip](/projects/proof-atlas/se2-articles/#fundamental_strip_embedding).

<details markdown="1">
<summary>Later sheets and their scalar roots</summary>

<span id="late-fold-expansion"></span>**Why the late cells have opposite signs.** Fix the modulus and write $p=2nK+\sigma$. The two denominators in the Riccati variables are $q=2n(K-E)+\sigma-\mathcal E(\sigma)$ and $e=2nE+\mathcal E(\sigma)$. On the whole interval $[-K,K]$ the residuals have magnitudes at most $K-E$ and $E$, respectively. Both denominators therefore grow at least linearly with the cell index.

The exact polynomial in the two signed corrections has twelve monomials. Only one is linear. Writing $s=\operatorname{sn}p$, $c=\operatorname{cn}p$, $d=\operatorname{dn}p$ and $m=k^2$, its contribution gives

$$
A(p)=\frac{2s^3d(-c)(1-m+mc^2)}{K-E}.
$$

After extracting $1/n^2$ from the remaining error, the resulting function is continuous on a compact box of scaled variables. Thus one constant $C(k)$ bounds $\lvert Q(p)-A(p)/n\rvert$ by $C(k)/n^2$ for every $n\geq1$ and every offset in the closed interval. The simultaneous sign changes of $s$ and $c$ cancel, giving $A(p)=A(\sigma)$. On a compact set avoiding $-K,0,K$, the magnitude of this coefficient has a positive minimum. For all sufficiently large cells, $Q$ is therefore positive on the left and negative on the right, uniformly on that set. The remainder bound also holds at the three zeros of the leading term.

Lean proofs: [scaled polynomial](/projects/proof-atlas/se2-articles/#scaled_polynomial) · [cell drifts](/projects/proof-atlas/se2-articles/#cell_drifts) · [residual bounds](/projects/proof-atlas/se2-articles/#residual_bounds) · [physical reduction](/projects/proof-atlas/se2-articles/#physical_reduction) · [error continuous](/projects/proof-atlas/se2-articles/#error_continuous) · [error identity](/projects/proof-atlas/se2-articles/#error_identity) · [leading identity](/projects/proof-atlas/se2-articles/#leading_identity) · [uniform remainder](/projects/proof-atlas/se2-articles/#uniform_remainder) · [leading period](/projects/proof-atlas/se2-articles/#leading_period) · [leading sides](/projects/proof-atlas/se2-articles/#leading_sides) · [uniform sign](/projects/proof-atlas/se2-articles/#uniform_sign).

<span id="sheet-levels"></span>**Reading the sheet from a scalar root.** At an admissible trial slope the two canonical Jacobi phases determine a forward arc $0<\delta<4K$. If the recovered positive-sign source hits the target, its scalar level $N$ is its actual number of complete periods. Its scaled time $p=t/(2k)$ satisfies

$$
\frac{p}{2K}=N+\frac{\delta}{4K}.
$$

Thus the integer and fractional parts recover both open bracket labels. The left bracket of sheet $n$ has level $n-1$ and $2K<\delta<4K$. The right bracket has level $n$ and $0<\delta<2K$. Each test works in both directions. The midpoint $\delta=2K$ belongs to neither open half. The equivalence between a stationary scalar level and a singular endpoint differential is a separate clause.

**Two roots below an attained height.** On each admissible component, every positive superlevel is compact in both the slope and principal-angle coordinates. Suppose $N(x)>\ell>0$. Take the least and greatest points of that superlevel on the component. Each must have value exactly $\ell$: a larger value would, by continuity and openness of the component, put a neighboring point beyond the corresponding extremum. The point $x$ lies strictly between the two roots. At a positive integer level, the two distinct slopes give two distinct rotating sources at the same target, each with that period count. This lower bound uses no assertion about the number or type of critical points. The upper bound uses the minimum predicate as detailed below.

Lean proofs: [level source](/projects/proof-atlas/se2-articles/#level_source) · [arc mem](/projects/proof-atlas/se2-articles/#arc_mem) · [hit clock](/projects/proof-atlas/se2-articles/#hit_clock) · [half cells](/projects/proof-atlas/se2-articles/#half_cells) · [bracket levels](/projects/proof-atlas/se2-articles/#bracket_levels) · [sheet component superlevel](/projects/proof-atlas/se2-articles/#sheet_component_superlevel) · [compact angle superlevel](/projects/proof-atlas/se2-articles/#compact_angle_superlevel) · [attained maximum](/projects/proof-atlas/se2-articles/#attained_maximum) · [two boundary roots](/projects/proof-atlas/se2-articles/#two_boundary_roots) · [two rotating sources](/projects/proof-atlas/se2-articles/#two_rotating_sources).

<span id="conditional-root-count"></span>**Counting by the component maximum.** Let $M$ be the supremum of the scalar level $N$ on one admissible slope component. For every real $\ell\ge1$, the equation $N=\ell$ has two distinct solutions below the threshold ($\ell<M$), one at equality, and none above. The Lean proof uses the strict heading and off-seam conditions, the component bound $m(d)\le\max(m(a),m(b))$ for $a\le d\le b$, and the predicate $R<L(m(d))$ at each interior local minimum. The chart modulus proof below supplies the component bound. The inequality at local minima remains an explicit hypothesis.

If the endpoint levels are at least one, both endpoint drifts are smaller than the target radius $R$. Monotonicity of the drift and the modulus bound then rule out a local minimum anywhere in the intervening open interval. Minimizing $N$ on the closed interval gives a stronger conclusion: each interior value strictly exceeds the smaller endpoint value. Three equal roots are impossible. Compactness supplies the two roots below the maximum. At equality, two maximizers would force their midpoint to exceed the supremum.

Lean proofs: [drift increasing](/projects/proof-atlas/se2-articles/#drift_increasing) · [level drift cap](/projects/proof-atlas/se2-articles/#level_drift_cap) · [no min between](/projects/proof-atlas/se2-articles/#no_min_between) · [strict between](/projects/proof-atlas/se2-articles/#strict_between) · [interval superlevel](/projects/proof-atlas/se2-articles/#interval_superlevel) · [between component roots](/projects/proof-atlas/se2-articles/#between_component_roots) · [exact pair](/projects/proof-atlas/se2-articles/#exact_pair) · [threshold count](/projects/proof-atlas/se2-articles/#threshold_count).

<span id="chart-modulus"></span>**Why the modulus cannot peak between two slopes.** Write $m=k^2$ for the squared modulus and $c_0,c_1$ for the two transverse endpoint coordinates. The chart gives two circle equations $c_i^2+s_i^2=m$ and the difference $c_0-c_1=B_q$. Use twice the principal axis angle as parameter. For a fixed target it differs from the paper’s angle $\nu$ by a constant. At a stationary point, differentiating both circles twice and using $B_q^{\prime\prime}=-B_q/4$ eliminates the endpoint velocities:

$$
2c_0^2c_1^2 m^{\prime\prime}
=m(1-m)(c_0^2+c_0c_1+c_1^2).
$$

On an admissible component $0<m<1$ and $c_0-c_1\ne0$. The quadratic factor on the right is strictly positive, so the second derivative is positive. Each stationary point is a strict local minimum. The maximum on any closed segment therefore occurs at an endpoint. This proves the modulus bound used in the root count, including segments on which an individual transverse endpoint coordinate vanishes somewhere. The condition on local minima of the level function $N$ is still needed.

Lean proofs: [angle circles](/projects/proof-atlas/se2-articles/#angle_circles) · [transverse sum](/projects/proof-atlas/se2-articles/#transverse_sum) · [modulus closed form](/projects/proof-atlas/se2-articles/#modulus_closed_form) · [modulus unit factor](/projects/proof-atlas/se2-articles/#modulus_unit_factor) · [modulus admissible window](/projects/proof-atlas/se2-articles/#modulus_admissible_window) · [circle acceleration](/projects/proof-atlas/se2-articles/#circle_acceleration) · [stationary curvature identity](/projects/proof-atlas/se2-articles/#stationary_curvature_identity) · [stationary curvature positive](/projects/proof-atlas/se2-articles/#stationary_curvature_positive) · [transverse at slope](/projects/proof-atlas/se2-articles/#transverse_at_slope) · [curve at slope](/projects/proof-atlas/se2-articles/#curve_at_slope) · [curve stationary identity](/projects/proof-atlas/se2-articles/#curve_stationary_identity) · [curve stationary positive](/projects/proof-atlas/se2-articles/#curve_stationary_positive) · [curve first identity](/projects/proof-atlas/se2-articles/#curve_first_identity) · [curve strict minimum](/projects/proof-atlas/se2-articles/#curve_strict_minimum) · [curve excludes maximum](/projects/proof-atlas/se2-articles/#curve_excludes_maximum) · [component modulus bound](/projects/proof-atlas/se2-articles/#component_modulus_bound) · [chart threshold count](/projects/proof-atlas/se2-articles/#chart_threshold_count).

</details>

## The incidence bridge to the scalar inverse

<span id="sheet-octants"></span>Two open patches can meet only if their coordinate signs agree after reflection. On a fundamental patch, $U$ is positive, $V$ alternates sign from cell to cell, and $W$ changes sign between the two branches. [See how the endpoint formulas give these signs](/projects/proof-atlas/se2-articles/#physical_sheet_octant). Comparing those two signs leaves [one possible reflection](/projects/proof-atlas/se2-articles/#sheet_reflection_forced). Whether the patches actually meet is a separate question.

Article C reconstructs rotating sources from integer intersections of a target-dependent function $N$. A critical integer intersection is a singular source. <span id="maximum-incidence"></span>If a left sheet of index $n$ and a right sheet of index $j$ meet at component maxima, their [maximum levels](/projects/proof-atlas/se2-articles/#maximum_half_cells) are $n-1$ and $j$. Under the conjectured strict order $M_L<M_R$, these integers give [$j\ge n$](/projects/proof-atlas/se2-articles/#ordered_sheet_incidence). Two hits that maximize the same component and have the [same sheet type](/projects/proof-atlas/se2-articles/#same_type_sheet_index) have the same index.

<span id="critical-level-quadratic"></span>Fix the endpoint amplitudes and modulus. A [quadratic in the along-axis displacement](/projects/proof-atlas/se2-articles/#physical_critical_quadratic) detects a stationary point of the physical level. Its coefficients vary along the chart. <span id="short-arc-quadratic"></span>This formula divides by both endpoint cosines. When one vanishes, the [short-arc quadratic](/projects/proof-atlas/se2-articles/#short_arc_stationary) still detects stationary points wherever the sum of the two endpoint sine–cosine products is nonzero. At each such stationary point, a [cubic in the same variable gives the second derivative of the level](/projects/proof-atlas/se2-articles/#short_arc_root_curvature). Positive curvature gives a local minimum and negative curvature a local maximum. At strict heading, either cosine can vanish at [at most four off-seam slopes in total](/projects/proof-atlas/se2-articles/#at_most_four_flip_slopes). The [regular numerator](/projects/proof-atlas/se2-articles/#canonical_physical_derivative) $\Psi$ vanishes precisely at stationary points, even there. Writing $B_q$ for transverse displacement, the sign of $B_q\Psi^{\prime}$ equals the [sign of the second derivative at a stationary point](/projects/proof-atlas/se2-articles/#critical_curvature_sign).

<span id="small-modulus-limit"></span>At zero modulus the limiting level has [a single peak](/projects/proof-atlas/se2-articles/#limiting_peak_sign). It is the [only stationary target near its limiting scaled position](/projects/proof-atlas/se2-articles/#inner_manuscript_isolation). Its position varies [analytically with the modulus and both endpoint angles](/projects/proof-atlas/se2-articles/#joint_critical_targets). Fix any compact set of admissible angles. For all sufficiently small positive $m$, the peak is a [strict local maximum for every angle pair in that set](/projects/proof-atlas/se2-articles/#compact_inner_strict_maxima). Its [position](/projects/proof-atlas/se2-articles/#compact_inner_target_expansion), [height](/projects/proof-atlas/se2-articles/#compact_inner_height_expansion) and [scaled curvature](/projects/proof-atlas/se2-articles/#compact_inner_curvature_expansion) differ from their limiting values by at most a constant times $m$. The limiting height is $(\tan\eta-\eta)/\pi$.

<span id="finite-branch-root"></span>The bridge to positive modulus is the [normalized arc integral](/projects/proof-atlas/se2-articles/#normalized_arc_analytic). It stays analytic as the modulus and both endpoints vary through the limiting configuration. The [central slope is a quadratic](/projects/proof-atlas/se2-articles/#fixed_target_polynomial) in the scaled target. Opposite endpoint signs give [one crossing between zero and one](/projects/proof-atlas/se2-articles/#finite_branch_crossing). The interval certificate verifies the signs and negative curvature throughout the stated parameter box.

<details><summary id="outer-critical-peak">Why a second critical target persists</summary><div markdown="1">

When the endpoint cosines have opposite signs, the [second critical target approaches a nonzero limit](/projects/proof-atlas/se2-articles/#compact_outer_target_expansion). The stationarity equation is quadratic, so [these two separated targets exhaust its roots](/projects/proof-atlas/se2-articles/#outer_manuscript_isolation) for sufficiently small positive modulus. Its [scaled height $mN$](/projects/proof-atlas/se2-articles/#compact_outer_height_expansion) and [scaled curvature](/projects/proof-atlas/se2-articles/#compact_outer_curvature_expansion) have uniform linear error bounds on compact sets of admissible angles. The negative limiting curvature gives a [strict local maximum throughout each such set](/projects/proof-atlas/se2-articles/#compact_outer_strict_maxima) for sufficiently small positive $m$. The limiting peak has a geometric explanation. Take a [weighted average of the squared endpoint radii](/projects/proof-atlas/se2-articles/#outer_radius_balance). The linear terms cancel, so the squared radius increases by at least $w^2/4$ at displacement $w$. The limiting level is proportional to its reciprocal. For the 182 positive-modulus boxes in the manuscript, [the quadratic accounts for both target roots](/projects/proof-atlas/se2-articles/#two_scaled_targets), and interval arithmetic verifies their negative curvatures.

</div></details>

Primes below differentiate along the scalar inverse chart. The useful conditional predicate at an interior critical point is

$$N''<0\qquad\text{or}\qquad N<\tfrac12\ \text{ and }\ R<L(m),$$

Here $R=\sqrt{x^2+y^2}$ and $L(m)=4(K(m)-E(m))$. The implication requires a nonzero spatial target, a strict heading $0<\lvert\theta\rvert<\pi$, the off-seam condition $x\cos(\theta/2)+y\sin(\theta/2)\ne0$, and a **maximal** admissible component of the scalar inverse. Assume the predicate holds at every critical point with $N\ge1/2$ and at every interior local minimum; any critical points in the excluded regions need separate arguments. Under this assumption, [a local peak of height at least one strictly dominates its component](/projects/proof-atlas/se2-articles/#high_peak_dominates). A second high critical point would also be a local peak. Thus there is at most one. The [root count is at most two and is non-increasing at all real levels from one upward](/projects/proof-atlas/se2-articles/#conditional_two_maxima_counts). The level-zero and peak-ordering claims remain open.

<span id="far-peak-indices"></span>Far out on a generic ray, the [two local peak heights](/projects/proof-atlas/se2-articles/#signed_peak_height) grow at the same rate. Their difference stays bounded. A sheet index differs from its peak height by at most one, so [the indices of sheets hitting those two peaks stay a bounded distance apart](/projects/proof-atlas/se2-articles/#far_physical_cell_gap).

A locally certified low-level minimum is compatible with this statement. In fact, six selected targets have such dips below one, which rule out unrestricted all-real-level unimodality. They do not refute the positive-integer-level conjecture.

<span id="bisector-boundary"></span>At the bisector the endpoint angles are $-\eta$ and $\eta$. For $0<m<1$ and $0<\eta<\pi$, excluding $\eta=\pi/2$, the numerator has [two simple roots of opposite signs](/projects/proof-atlas/se2-articles/#bisector_boundary_roots). Move the midpoint through a small angle $\mu$. The [positive root remains unique](/projects/proof-atlas/se2-articles/#bisector_manuscript_continuation), and its shift is at most $C\mu^2$ on any compact set of admissible parameters. The reason is [reflection symmetry](/projects/proof-atlas/se2-articles/#bisector_positive_even). Reversing $\mu$ leaves the root unchanged. The [branch height](/projects/proof-atlas/se2-articles/#compact_bisector_height_expansion) also approaches its limit with a quadratic error.

## What the interval run establishes

For endpoint-amplitude lifts $\varphi_0,\varphi_1$, set $\mu=(\varphi_0+\varphi_1)/2$ and $\Delta\varphi=\varphi_1-\varphi_0$. Reflection and period symmetries reduce the midpoint to $\mu\in[0,\pi/2]$. The endpoint-coordinate box is

$$0.02\le m\le0.98,\qquad 0\le\mu\le\pi/2,
\qquad 0.02\le\Delta\varphi\le2\pi-0.02.$$

The original interval certificate was withdrawn after two enclosure defects were found: incomplete integrals at negative amplitudes and varying quadratic square roots incorrectly tightened as constants. The current calculation uses repaired primitives and source-bound, resumable proof records.

The initial replay validated 38,400 grid cells and retained 304 unresolved boxes in 32 cells. Six of those boxes lay outside the rounded exclusion quoted in the October PDF. The subsequent audit withdrew that volume estimate and used the exact union of grid cells.

Later interval certificates closed all 304 residual boxes. <span id="residual-box-tail"></span>Lean checks that the [6,029 recorded leaf regions cover the final 16 boxes](/projects/proof-atlas/se2-articles/#recorded_partition_cover). For each positive critical root the certificate verifies [negative curvature](/projects/proof-atlas/se2-articles/#short_arc_tail_curvature) or a level below one half. At a low level the [radius bound follows from the short arc geometry](/projects/proof-atlas/se2-articles/#recorded_low_level_reduction). There is a shorter way to assign the roots. On 3,720 leaves the two ranges overlap. On the other 2,309, [three polynomial signs exclude every root in the gap](/projects/proof-atlas/se2-articles/#bernstein_root_alternatives). Lean checks the integer tests on all leaves; the coefficient enclosures come from interval arithmetic. This establishes the predicate across the grid outside the bisector slab, two corner regions and the double-flip tube. 

<span id="residual-corner-bounds"></span>In the two residual corners, a [direct Lean proof](/projects/proof-atlas/se2-articles/#corner_physical_bounds) bounds every positive stationary root. On the short arc its level is below $1/210$. On the complementary arc the level is negative for $m\ge 1/10$.

<span id="complementary-corner-roots"></span>Why do the complementary endpoints give only one positive candidate? The quadratic in $A_q$ opens upward and [its value at zero is negative](/projects/proof-atlas/se2-articles/#corner_negative_constant). Its roots therefore have opposite signs throughout $0<m<1$. Only [the larger root can be stationary at positive displacement](/projects/proof-atlas/se2-articles/#corner_physical_branch). On $1/50\le m\le 1/10$ and $1/100\le\eta\le1/10$, the [741-box certificate](/projects/proof-atlas/se2-articles/#corner_recorded_cover) tests this root. Lean proves that its [curvature formula measures the second derivative at fixed target](/projects/proof-atlas/se2-articles/#corner_certificate_curvature). [Quartic bounds for the period length](/projects/proof-atlas/se2-articles/#corner_complete_drift_bounds) suffice here. The short-arc integrals and the inequalities on each box still use interval arithmetic.

<span id="double-flip-neighborhood"></span>**Can a positive critical root stay at bounded level near the double flip?** The [regular numerator at the limiting angles](/projects/proof-atlas/se2-articles/#neighborhood_critical_level) is $4m(1-m)$ for every drift. On a compact set of interior moduli it stays positive for all bounded positive drifts sufficiently near those angles. Thus the [level exceeds one throughout the neighborhood](/projects/proof-atlas/se2-articles/#neighborhood_level_clause), however the two angles approach the flip. The curvature sign throughout this neighborhood remains open in Lean.

<span id="double-flip-cone"></span>Near the double flip, the [physical critical quadratic converges uniformly](/projects/proof-atlas/se2-articles/#uniform_critical_coefficients). Every positive root has [level above one](/projects/proof-atlas/se2-articles/#critical_level_above_one) for sufficiently small angles. Differentiating the rescaled level profile twice gives the [limiting curvature cubic](/projects/proof-atlas/se2-articles/#level_profile_second). For a cubic, [four values control the sign at every critical root](/projects/proof-atlas/se2-articles/#four_sample_critical_sign), including roots escaping to infinity.

At fixed slope and transverse displacement, the [level varies linearly with longitudinal displacement](/projects/proof-atlas/se2-articles/#physical_level_longitudinal_difference). The [exact scaled curvature is cubic](/projects/proof-atlas/se2-articles/#physical_curvature_cubic) on each admissible principal slice. The [four sample drifts can be taken as 1, 2, 3 and 4](/projects/proof-atlas/se2-articles/#positive_sample_sign), all inside the physical chart.

For the modulus term, [the limit holds after two angular derivatives](/projects/proof-atlas/se2-articles/#moving_modulus_second_limit). The [endpoint angles](/projects/proof-atlas/se2-articles/#moving_angles_smooth) and the [elliptic arc in its modulus and endpoints](/projects/proof-atlas/se2-articles/#elliptic_arc_smooth) are jointly C³ in their respective variables. The [linear terms of both endpoint angles](/projects/proof-atlas/se2-articles/#moving_angle_rates) also hold at a cosine zero. The [elliptic residual starts at half the cell drift](/projects/proof-atlas/se2-articles/#moving_arc_first), with first scale derivative −ku(w)/√(1−k²). Together these terms give the [first-order level profile J(w)](/projects/proof-atlas/se2-articles/#moving_level_profile_limit) at each fixed angle of nonzero limiting width. The cubic remainders and the four full-curvature limits remain open. The resulting neighborhood has yet to reach the boundary of the full tube. The remaining slab and relevant regimes outside the grid also affect the global count.

## Status and reproducibility

This is a **research draft**. Exact local certificates, geometric recognition and selected independent differential checks support their scoped statements. The global incidence/count conjecture, excluded-domain arguments and publication checks remain open.

The [snapshot manifest](/public/research/se2/se2-provenance.json) records the October PDF, TeX and original audit totals. The November update above follows the subsequent certificate-domain and short-arc closure reviews. The full interval computation was last run by the research project.

Read the complete 31-page manuscript above for all charts, seam hypotheses and proof details. Continue to [Article C](/articles/se2-geodesic-counts/) for the exact inverse map and its count statements, or return to [the unified program](/mathematics/2026/10/07/se2-geodesics-research-program/).

[Inspect the Lean proof step and its manuscript passage in Proof Atlas](/projects/proof-atlas/se2-articles/#se2-conjugate-locus).

</div>
