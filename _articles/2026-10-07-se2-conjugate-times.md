---
layout: distill
title: "All Conjugate Times of the Rotating Geodesics on SE(2)"
subtitle: "The exact bracket mechanism, its critical exception, and what the Lean development formalizes."
date: 2026-10-07 10:00:00 +0200
categories: [articles]
program: se2-geodesics
article_kind: "Manuscript companion"
tags: [SE2, sub-riemannian, geodesics, elliptic-functions]
permalink: /articles/se2-conjugate-times/
published: true
comments: false
pdf: /public/research/se2/conjugate_times_se2.pdf
manuscript_status: "manuscript candidate; final review open"
---

{% include se2-assets.html %}
<script defer src="/public/js/se2/article-passages.js"></script>

<div class="l-body" markdown="1">

<div class="se2-review"><strong>Author manuscript · manuscript candidate; final review open.</strong> This web companion states the principal results and explains their arguments. The complete hypotheses, detailed proofs, figures and bibliography are in the full manuscript linked below. The November updates cover the fixed-cell splitting, the bracket endpoints, coefficient sign chart and exact Riccati slope deficit.</div>

<div class="se2-manuscript"><a href="/public/research/se2/conjugate-times-folded-phase.pdf">Read the proofread manuscript · 30 pages</a><a href="/public/research/se2/conjugate_times_se2.tex">October TeX snapshot</a> <a href="/public/research/se2/editions/69d016b9c5f96c98ac0fc534838f99af7d8c05095c53c8a3a1a5dfbd0b2f694d/conjugate_times_se2.tex">TeX used in the proof reader</a><a href="/mathematics/2026/10/07/se2-geodesics-research-program/">The SE(2) program</a></div>


## The problem and its normalization

The standard left-invariant sub-Riemannian metric makes

$$X_1=\cos\theta\,\partial_x+\sin\theta\,\partial_y,
\qquad X_2=\partial_\theta$$

orthonormal. A normal geodesic starts at $(0,0,0)$ with Hamiltonian energy $1/2$. On either fixed rotation-sign component of the rotating stratum $C_2$, use the modulus $0<k<1$, initial phase $\psi$ and scaled time $p=t/(2k)$. Put $m=k^2$, $K=K(m)$, $E=E(m)$ and $\tau=\psi+p$.

The exponential map sends $(\psi,k,t)$ to the endpoint $(x,y,\theta)$. A positive time is conjugate when this map loses rank. Sachkov's reduced Jacobian has the form

$$J_2(\tau,p)=\alpha(p)\operatorname{sn}^2\tau+
\beta(p)\operatorname{cn}^2\tau.$$

Its zeros are the conjugate times, since the full determinant differs by a nonvanishing factor on the rotating chart. This reduction concerns the zero set; it does not replace a geometric rank calculation when classifying the image singularity.

Write $s=\operatorname{sn}p$, $c=\operatorname{cn}p$, $d=\operatorname{dn}p$ and $e=\mathcal E(p)$, where $\mathcal E(p)=E(\operatorname{am}(p\mid m)\mid m)$ is the Jacobi epsilon function, so $\mathcal E^\prime(p)=\operatorname{dn}^2(p\mid m)$. The coefficients are

$$\begin{aligned}
f_1&=c(e-p)-ds, &\beta_1&=ce-ds,\\
\alpha_1&=cd(p-2e)+s\bigl(d^2+e(p-e)\bigr),\\
\alpha&=(1-m)s\alpha_1, &\beta&=f_1\beta_1.
\end{aligned}$$

## The first-time statement

Let $p_n^1$ be the positive zeros of $f_1$, with $(2n-1)K<p_n^1<2nK$. Write $p_0=p_1^1$. Let $p_1^{\alpha}$ be the first zero of $\alpha_1$ after $p_0$ and put

$$p_1=\min(2K,p_1^{\alpha}).$$

**Manuscript Theorem 3.4.** For every modulus and initial phase, the first conjugate time is the unique root in the closed bracket $[p_0,p_1]$, multiplied by $2k$ to recover physical time. There is no conjugate time before $2kp_0$.

The phase-uniform bounds and the cut-time result are attributed to Sachkov. The manuscript contribution is the exact unique crossing within the bracket, together with the corresponding all-cell count. It does not claim a new minimizing synthesis.

### How the first root varies

Dividing the scaled root by $K(k)$ puts it in the fixed interval $[1,2]$. On that interval the bracket is selected by the weak signs of the Maxwell function and the alpha coefficient. Together with the determinant equation, these signs persist under limits, including at a cubic tangency and at the critical modulus. Uniqueness forces every limit to be the first root for the limiting phase and modulus.

The lower endpoint occurs exactly at $\psi\equiv-p_0$ and the upper endpoint exactly at $\psi\equiv K-p_1$ modulo $2K$. Lean proves both equivalences and joint continuity. Using Sachkov’s published geometric cut-time formula as an explicit hypothesis, it also proves the cut-time comparison and its equality case. [Lean sources and axiom report](/public/research/se2/first-root-dependence.zip)

<span id="first-time-phase-fiber"></span>Inverting the two branches gives a count on the determinant phase circle. Each interior first time comes from two distinct phases modulo $2K$. At either endpoint those phases coincide, so the count drops to one. The formal proof also identifies $2kp_*$ as the least positive stationary endpoint time for either rotation sign. Its comparison with the cut time uses the published identity $t_{\rm cut}=2kp_0$. [Inspect the phase count](/projects/proof-atlas/se2-articles/#first_phase_count) and [the cut-time hypothesis](/projects/proof-atlas/se2-articles/#conditional_cut_comparison).

## Why the crossing is unique

On an admissible bracket, solve the Jacobian equation for the phase ratio:

$$\operatorname{sn}^2\tau=r(p),\qquad
r=-\frac{\beta}{\alpha-\beta}.$$

Let $u(p)\in[0,K]$ be the inverse phase with $\operatorname{sn}^2u=r$. The zero set lifts to $\tau\equiv\pm u(p)\pmod{2K}$; a geodesic is the line $\tau=\psi+p$.

Fold the phase into $[0,K]$ by taking its distance to the nearest multiple of $2K$. A root occurs when the folded phase equals $u(p)$. Moving from $p$ to $q$ changes the folded phase by at most $\lvert p-q\rvert$. The Riccati bound and analyticity give $\lvert u(p)-u(q)\rvert>\lvert p-q\rvert$ for distinct parameters. The difference is strictly monotone, and its values at the ends of the bracket straddle zero. This counts either corner once even though both signs represent it.

Equivalently, composing the fold with the inverse height gives a strictly distance-decreasing self-map of the bracket. Its unique fixed point is the conjugate-time parameter. The [proof comparison and statement review](/public/research/se2/conjugate-times-review.zip) explain the degree-one circle interpretation and why the determinant orders still require local analysis.

Lean now derives the unique determinant root directly from the folded-phase proof on both bracket orientations, including their endpoints. [Inspect the determinant equivalence and compiled counting proof](/projects/proof-atlas/se2-articles/#J2_zero_iff_fold).

The lift can have unit slope at a tangency. The concrete counting theorem handles these contacts and proves uniqueness for every admissible modulus and phase. Its statement requires no separate finiteness assumption on tangencies.

</div>

{% include se2-figure.html mode="brackets" kicker="The analytical mechanism" title="Read the zeros as phase intersections" caption="Shaded regions are the left and right brackets of a Maxwell cell. The critical preset exposes the touching case. Numerical detection supports the explanation; the manuscript's slope and endpoint arguments establish the count." %}

<div class="l-body" markdown="1">

<span id="three-quotient-derivatives"></span>Lemma 3.1(ii) controls the signs of the derivatives of three quotients. Where their denominators are nonzero, the derivatives of $f_1/c$, $\beta_1/c$ and $\alpha_1/d$ are respectively $-d^2/c^2$, $-(1-k^2)s^2/c^2$ and $-\epsilon f_1/d^2$. The first is strictly negative. The geodesic-count paper uses that same identity to locate one simple Maxwell root per period. [First quotient](/projects/proof-atlas/se2-articles/#hasDerivAt_f1_div_c) · [Second quotient](/projects/proof-atlas/se2-articles/#hasDerivAt_β1_div_c) · [Third quotient](/projects/proof-atlas/se2-articles/#hasDerivAt_α1_div_d).

<span id="riccati-deficit"></span>The excess of the absolute lifted slope over one is a positive weight times a square. Thus equality occurs exactly when the two square roots agree. [The deficit formula and its proofs](/projects/proof-atlas/se2-articles/#passage-conjugate_times_se2-eq-slope) · [Equality and simplicity](/projects/proof-atlas/se2-articles/#passage-conjugate_times_se2-riccati-equality-simplicity).

## Every Maxwell cell, including the exceptional case

Let $b_n$ be the zero of $\beta_1$ in $(2nK,(2n+1)K)$ and $p_n^\alpha$ the relevant zero of $\alpha_1$. The brackets are

$$\begin{aligned}
 B_n^-&=[p_n^1,\min(2nK,p_n^\alpha)],\\
 B_n^+&=[\max(2nK,p_n^\alpha),b_n].
\end{aligned}$$

**Manuscript Theorem 4.1.** Every half-open Maxwell cell $[p_n^1,p_{n+1}^1)$ has one conjugate root on each closed bracket and none elsewhere. The roots are distinct except at

$$K=2E,\qquad \psi\equiv K\pmod{2K},$$

when both are $p=2nK$. The unique critical modulus is $k_0\approx0.90890855755$.

<span id="distinct-cell-times"></span>Passing to the open cell deletes exactly one possible root, the left endpoint. It is a root precisely when $\psi\equiv-p_n^1\pmod{2K}$. The critical collision occurs strictly inside the cell. Thus the open cell contains one distinct time in either exceptional case and two otherwise. Multiplication by $2k$ carries these roots bijectively to the physical stationary times for either rotation sign. [Inspect the ratio test for the two brackets](/projects/proof-atlas/se2-articles/#cell_bracket_interior), [the open-cell count](/projects/proof-atlas/se2-articles/#open_cell_count) and [the physical-time count](/projects/proof-atlas/se2-articles/#physical_cell_counts).

The tangency test counts phases on each bracket individually. Below or at the critical modulus neither bracket has an interior tangent phase. Above it each bracket has exactly one such phase modulo $2K$, and the corresponding determinant zero is cubic. [Inspect the phase-class count](/projects/proof-atlas/se2-articles/#critical_contact_phases) and [the cubic contact](/projects/proof-atlas/se2-articles/#counted_contact).

At the critical collision the leading quartic coefficient is positive for every lift of the exceptional phase. [Inspect the coefficient limit](/projects/proof-atlas/se2-articles/#cell_quartic). The manuscript gives the expansion

$$J_2(K+2nK+\sigma,2nK+\sigma,k_0)
=\frac{1-k_0^2}{3}\sigma^4+O(\sigma^6).$$

This scalar order does not itself identify the singularity of the full exponential map. That belongs to the conjugate-locus article.

## How the two times separate

Fix a later cell $n\ge1$ and keep $\psi\equiv K(k)\pmod{2K(k)}$. Write $h=p-2nK(k)$ and $\delta=K-2E$. One root has $h=0$ for every modulus. Near the exceptional modulus the second root solves

$$I_k(h)=-2n\delta,\qquad I_k(h)=\int_0^h
\left(\frac{\operatorname{sn}v\,\operatorname{dn}v}{\operatorname{cn}v}\right)^2\,dv.$$

The integrand is positive on either side of zero close to the center. Thus $I_k$ is strictly increasing there, and the sign of the second displacement is opposite to that of $\delta$. Its leading term is $h^3/3$. More precisely, with $x=\sqrt[3]{-6n\delta}$ the signed real cube root,

$$h=x+\frac{4k^2-2}{15}x^3+O(\lvert x\rvert^5).$$

One can verify the correction by substituting $h=x+(4k^2-2)x^3/15$ into $3I_k(h)=x^3$. The terms of degree five cancel. Adding and subtracting a sufficiently large multiple of $\lvert x\rvert^5$ gives two trial offsets with opposite residuals. Continuity puts a root between them and strict increase identifies it uniquely. The derivative of $K-2E$ at $k_0$ is $E/[k_0(1-k_0^2)]>0$, so the separation is proportional to $\lvert k-k_0\rvert^{1/3}$ at fixed $n$. Physical time separation is $2k\lvert h\rvert$.

## Periodic velocity, spatial drift, late times

The body velocity has period $T=4kK$, while the endpoint satisfies $g(t+nT)=h^n g(t)$ for a period translation $h$. Differentiating with respect to the source parameters gives a determinant that is a polynomial of degree at most two in the integer $n$.

For each fixed modulus and phase representatives in $(-K,K)$, away from $\psi\equiv K$, the manuscript derives

$$p_{(j)}=(j+\tfrac12)K-\tfrac12\psi+O(1/j).$$

<details markdown="1">
<summary>Deriving the late-time estimate</summary>

Fix a compact range of interior moduli and keep the normalized phase a positive distance from the ends of $(-1,1)$. One error constant then works for every index. At $K=2E$ the error improves to $O(j^{-2})$ on the same phase range.

Write $p=2nK+s$. At a root, the determinant gives a quadratic weight multiplying $\operatorname{cn}\psi\,\operatorname{cn}(\psi+2s)$. The remainder grows at most linearly in $n$, and stays bounded when $K=2E$. Thus the terminal angular speed tends to zero at the corresponding rate. The left bracket picks the simple zero at $-K$ and the right bracket picks $K$. Solving for $s$ gives the two offsets and the cell count gives their ranks.

The [revised manuscript](/public/research/se2/conjugate-times-folded-phase.pdf) gives the proof. The [Lean source and axiom record](/public/research/se2/large-index-law.zip) reproduce the formal check.

The 23 November proofread covers all eleven numbered results. The Floquet determinant has degree at most two in the period index, and the late scaled times approach an arithmetic progression. The [whole-paper statement review and Lean coverage ledger](/public/research/se2/conjugate-times-review.zip) lists all eleven numbered results and the evidence for 34 claim groups. Of 33 mathematical groups, 27 have full Lean coverage, two have partial coverage and four retain analytic or external steps. The numerical group is reported separately.

<span id="ranked-floquet-law"></span>**From period drift to the ranked time law.** Every period adds a translation of length $L=4(K-E)$. Its length increases with the modulus, while the initial phase changes its direction at rate $k\operatorname{cn}\psi$. These two variations give the signed area in the quadratic coefficient of the Jacobian. The coefficient vanishes precisely when the terminal Jacobi cosine vanishes or the initial phase is $K$ modulo $2K$.

In cell $n$, the Maxwell, beta and alpha bracket endpoints have the three expansions in the manuscript, with a common error bound $C/n^2$ on each compact interior modulus set. To pass from cells to ordered roots, a root has rank $j$ when exactly $j-1$ distinct positive determinant zeros precede it. On compact interior modulus sets and for $\lvert\psi\rvert/K\leq 1-\eta$ with fixed $0<\eta\leq1$, the ordered half-times obey

$$
\left\lvert p_{(j)}-\left[(j+\tfrac12)K-\tfrac12\psi\right]\right\rvert\leq C/j .
$$

At the critical modulus $K=2E$ the linear error term cancels, giving order $j^{-2}$ at these ordinary phases. [Period translation](/projects/proof-atlas/se2-articles/#period_translation) · [Translation length](/projects/proof-atlas/se2-articles/#drift_length) · [Length derivative](/projects/proof-atlas/se2-articles/#length_derivative) · [Angular derivative](/projects/proof-atlas/se2-articles/#direction_deriv) · [Signed drift area](/projects/proof-atlas/se2-articles/#drift_area) · [Leading zero criterion](/projects/proof-atlas/se2-articles/#leading_zero_iff) · [Alpha endpoint](/projects/proof-atlas/se2-articles/#alpha_endpoint_spec) · [Three endpoint bounds](/projects/proof-atlas/se2-articles/#compact_three_endpoints) · [Uniform ranked law](/projects/proof-atlas/se2-articles/#compact_indexed_law) · [Critical rate](/projects/proof-atlas/se2-articles/#critical_ranked_law).

<span id="exceptional-offset-ranks"></span>**Ordering the exceptional integral root.** At initial phase $K$ modulo $2K$, one root is the center $2nK$. The other is $2nK+h_n$, where

$$
\int_0^{h_n}\frac{\operatorname{sn}^2 u\,\operatorname{dn}^2 u}{\operatorname{cn}^2 u}\,du
=2n(2E-K),\qquad -K<h_n<K .
$$

The integral vanishes at zero and increases strictly across the entire open window. Thus the sign of $2E-K$ determines which root comes first. When $2E>K$, the center has rank $2n-1$. When $2E<K$, it has rank $2n$. At equality the two root locations coincide, and the center has rank $n$ among distinct positive zeros. [Integral primitive](/projects/proof-atlas/se2-articles/#integral_eq) · [Strict increase](/projects/proof-atlas/se2-articles/#integral_strict) · [Unique offset](/projects/proof-atlas/se2-articles/#unique_offset) · [Complete root set](/projects/proof-atlas/se2-articles/#exceptional_roots) · [Root order](/projects/proof-atlas/se2-articles/#root_order) · [Distinct ranks](/projects/proof-atlas/se2-articles/#exceptional_ranks).

<span id="uniform-floquet-profiles"></span>**Uniform limits of the two cell profiles.** The offset $s$ in cell $n$ corresponds to half-time $p=2nK+s$. With normalized offset $s/K$ and reciprocal index $1/n$, the periodic Jacobi factors depend only on the modulus and offset. The two secular factors grow linearly in $n$. Expanding their quotient gives the first correction to the squared sine profile,

$$
y(2nK+s)=\operatorname{sn}^2s+
\frac{(K-2E)\operatorname{sn}s\,\operatorname{cn}s\,\operatorname{dn}s}{2nE(K-E)}+O(n^{-2}).
$$

The other profile satisfies $r(2nK+s)=\operatorname{sn}^2(K-s)+O(n^{-1})$. Lean bounds both errors uniformly on the compact parameter sets specified in its theorem. Where the finite-cell value of $r$ lies in the closed unit interval, the two real phases converge uniformly to $K-\lvert s\rvert$ and $K+\lvert s\rvert$. On compact sets with $0<\lvert s\rvert/K<1$, both phases eventually exist and their errors are bounded by a constant times $1/n$. At the central offset and the two boundary offsets the linked convergence result assumes the finite-cell branches exist. [Profile error bounds](/projects/proof-atlas/se2-articles/#compact_profiles) · [Real branch limits](/projects/proof-atlas/se2-articles/#compact_zero_curves) · [Regular branch rate](/projects/proof-atlas/se2-articles/#compact_regular_curves).

</details>

<details markdown="1">
<summary>Individual lemmas and their Lean proofs</summary>

### The three bracket endpoints

Measured from $(2n-1)K$, $(2n+1)K$ and $2nK$, the Maxwell, beta and alpha endpoints have respective first corrections

$$\frac{1}{2n(K-E)},\qquad -\frac{1}{2nE},\qquad \frac{2E-K}{2nE(K-E)}.$$

The errors are bounded by $C/n^2$ with one constant for all three endpoints on each compact interior modulus set. The alpha correction changes sign at $K=2E$, where that endpoint is exactly the center. After shifting by a half-period multiple, each endpoint equation first places the root within order $1/n$ of a simple Jacobi zero. One Taylor expansion then gives the coefficient and the quadratic error. The [proof and its axiom audit](/public/research/se2/bracket-endpoints.zip) include the identification of the indexed alpha root.

### Why the alpha endpoint is simple

The indexed zero $a=p_n^\alpha$ lies strictly between the Maxwell and beta zeros. At $a$, differentiating $\alpha_1=\operatorname{dn}(\alpha_1/\operatorname{dn})$ gives
$$\alpha_1'(a)=-\frac{\epsilon(a) f_1(a)}{\operatorname{dn}(a)}.$$
Both $\epsilon(a)$ and $\operatorname{dn}(a)$ are positive, and $f_1$ has a fixed nonzero sign inside its cell. Thus the derivative is nonzero even at the critical modulus. The signed quotient $(-1)^{n+1}\alpha_1/\operatorname{dn}$ decreases through zero, which gives the signs on both sides. The [Lean proof and whole-paper axiom audit](/public/research/se2/coefficient-sign-chart.zip) include the initial interval and all modulus regimes.

### Equality in the Riccati slope bound

On the open interval of Lemma 3.2, the Riccati terms have the same sign and their product is positive. Write $x=\sqrt{|T_1|}$ and $v=\sqrt{|T_2|}$. The derivative of the phase lift then satisfies
$$|u'|=\frac{x^2+v^2}{2xv},\qquad |u'|-1=\frac{(x-v)^2}{2xv}.$$
This proves the slope bound and identifies every equality point. At each such point the derivative of $H=T_1-T_2$ is nonzero. The [Lean sources and verification record](/public/research/se2/riccati-deficit.zip) cover the original open domain. The whole-paper review includes a checker that flags a changed statement or proof for a fresh elegance assessment.

### Which branch has a cubic crossing?

At an interior crossing, the line has slope one and the signed phase difference has derivative $\sigma u^{\prime}-1$. Thus only the sign with $\sigma u^{\prime}=1$ can be tangent. At such a tangency of a general analytic lift, the first nonzero term of that phase difference has odd order at least three. On the rotating SE(2) brackets, Riccati equality gives the exact order. At equality $H=T_1-T_2$ has a simple zero. The slope deficit is $H^2$ times a continuous positive factor, so integrating it gives a cubic term with nonzero coefficient. The opposite signed branch has derivative $-2$ at the same parameter, for its own crossing phase.

The interior factor $\alpha-\beta$ is positive, so the reduced Jacobian has the same simple or cubic order as the scalar crossing equation. The [Lean proof and whole-paper audit](/public/research/se2/signed-crossing-order.zip) cover both branches and every phase representative modulo $2K$.

### Ordinary corners and finite tangency phases

Write $r=\operatorname{sn}^2 u$. At a corner the line term has zero derivative because either $\operatorname{sn}$ or $\operatorname{cn}$ vanishes. At height zero the linear coefficient of the crossing is the negative one-sided derivative of $r$. At height $K$ it is the one-sided derivative of $1-r$. A nonzero coefficient gives a simple crossing in either orientation.

Infinitely many tangencies would have an accumulation point on the closed bracket. Diverging slope excludes that point at a divergent end. In the interior, or through an analytic extension at the other end, accumulation would force the squared slope to equal one throughout the interior. This contradicts the slope hypothesis. The finite set of parameters therefore gives finitely many signed phase classes modulo $2K$. The [Lean sources and whole-paper audit](/public/research/se2/corner-finiteness.zip) include both endpoint alternatives and the ordinary corner limits.

### Why the ordinary cell endpoints are simple

On each closed bracket $\ell\mathsf D=\alpha-\beta>0$, so $r=-\beta/(\ell\mathsf D)$ and $1-r=\alpha/(\ell\mathsf D)$. At the Maxwell endpoint and at $b_n$, a different factor of $\beta=f_1\beta_1$ vanishes simply while the other stays nonzero. At the two distinct inner endpoints, exactly one factor of $\operatorname{sn}(p)\alpha_1(p)$ vanishes. The Jacobi derivative gives simplicity at $2nK$, and the indexed alpha-zero derivative gives simplicity at $p_n^\alpha$.

Lemma 3.3 now gives a nonzero one-sided derivative of the scalar crossing. Multiplication by $\ell\mathsf D$ preserves it, and the reduced Jacobian is differentiable across the endpoint. Its ordinary derivative is therefore nonzero. The outer endpoints stay simple even at the critical modulus. There the two inner endpoints coincide, and the shared root at the matching phase has order four. The [Lean source and declaration audit](/public/research/se2/ordinary-cell-endpoints.zip) cover every indexed cell.

### When the two bracket roots coincide

Each closed bracket contains a unique root. A common root must belong to their intersection, which is empty unless $K=2E$. At that modulus the brackets meet only at $P=2nK$. There the reduced Jacobian is $\beta(P)\operatorname{cn}^2(\psi+P)$ with $\beta(P)<0$. Since $P$ is a multiple of $2K$, the center is a root precisely when $\psi\equiv K\pmod{2K}$.

At that phase, uniqueness on each bracket identifies both roots with $P$. The half-open cell therefore contains one distinct time, of order four. Every other modulus–phase pair gives two distinct times, including every other phase at the critical modulus. The [Lean proof and whole-paper audit](/public/research/se2/exact-cell-count.zip) include the exact cardinality and the exceptional singleton.

### Ordering the exceptional-phase roots

At the exceptional phase $\psi\equiv K\pmod{2K}$, every cell $n\ge 1$ has the center root $P=2nK$. The other bracket root is $P+h_n$, where the signed offset is the unique solution in $(-K,K)$ of
$$
\int_0^{h_n}\frac{\operatorname{sn}^2 v\,\operatorname{dn}^2 v}{\operatorname{cn}^2 v}\,dv=2n(2E-K).
$$
The integral is odd and strictly increasing. Below the critical modulus the offset is positive, so the center has rank $2n-1$. Above it the offset is negative, so the center has rank $2n$. In both noncritical cases the roots are simple. At the critical modulus the brackets share the center, which has rank $n$ among distinct positive roots.

The magnitude of the offset also has a single estimate on either side. Set $x=\lvert h_n\rvert$ and $D=2\lvert 2E-K\rvert$. Multiplying the integral equation by $\operatorname{cn}x$ removes its pole. The resulting equation gives $K-x=1/(nD)+O(n^{-2})$, uniformly on compact modulus sets avoiding $0$, $k_0$ and $1$. The [Lean proof and declaration audit](/public/research/se2/exceptional-phase.zip) reproduce both parts of Remark 5.2.

### The Floquet determinant and its limiting curves

After each full period the endpoint gains the same translation of length $L=4(K-E)$. Differentiating the translated endpoint adds one drift column per parameter. The modulus also changes the period, which adds a multiple of the time column. This leaves the determinant unchanged. Its quadratic coefficient is the terminal angular speed times the oriented area of the two drift derivatives, $-kLL^{\prime}\operatorname{cn}\psi$. Here $L^{\prime}=4kE/(1-k^2)>0$. The coefficient vanishes precisely when the initial or terminal Jacobi cosine vanishes.

Writing $v=1/n$ gives a regular rational expression for the profile. Its denominator at $v=0$ is $4E(K-E)>0$, so the first-order expansion has a uniform quadratic remainder on compact interior modulus ranges. On the real branches, the inverse elliptic integral gives the limiting heights $K-\lvert s\rvert$ and $K+\lvert s\rvert$. Both heights converge at the corners. Away from $s=0,\pm K$ the inverse has bounded derivative and the error is uniformly $O(1/n)$. The [Lean proof and declaration audit](/public/research/se2/floquet-form.zip) include all six claim groups of Theorem 5.1.

### Counting interior tangencies

An interior tangency occurs where the lift has unit slope in absolute value. To count these points, put $s=\operatorname{sn}(p)$, $d=\operatorname{dn}(p)$ and $P=2nK$. The Riccati equality expression $H=T_1-T_2$ vanishes at interior tangencies. The function $G=H\ell^2/(sd^5)$ extends continuously through $P$. Its derivative has the sign of $-as$, so $G$ strictly decreases to $P$ and strictly increases after it.

The minimum is $G(P)=2n(2E-K)\ell(P)/d(P)^2$. Below the critical modulus the minimum is positive. At the critical modulus it is zero only at the shared endpoint. Neither case has an interior tangency. Above the critical modulus, $G$ is positive at the two outer endpoints and negative at the two inner endpoints. Each open bracket therefore contains exactly one tangency. The matching phase is $u(p_t)-p_t$ on the left and $-u(p_t)-p_t$ on the right, modulo $2K$. Both contacts are cubic. The [Lean source and declaration audit](/public/research/se2/interior-tangencies.zip) cover every indexed cell.

<span id="floquet-determinant"></span>For both rotating signs the endpoint determinant after $n$ periods is a polynomial of degree at most two in $n$. [Inspect the physical determinant identity](/projects/proof-atlas/se2-articles/#geometric_polynomial).

<span id="late-fold-coefficient"></span>The late-fold proof factors its leading coefficient using Jacobi addition. Lean checks the two cosine factors. The uniform geometric fold classification in Proposition 5.3 remains open in Lean. [Inspect the coefficient factorization](/projects/proof-atlas/se2-articles/#leading_factor).

</details>

## The formal proof boundary

The November development constructs the Jacobi functions by inverting the elliptic integral and proves the first-time and exact cell-count theorems for these concrete functions. It also identifies the signed determinant of the actual rectified endpoint map and proves that this determinant has degree at most two in the period index.

For the exceptional phase, Lean verifies the unique critical modulus, the scalar fourth-order coefficient and the fixed-cell splitting formula above, including its fifth-order error bound and local uniqueness. Lean also verifies the ordered-root estimate, joint compact uniformity and the improved rate at the critical modulus. Lean now verifies the bracket endpoint expansions as well. The variational index theorem and geometric fold recognition retain analytic steps.

## Status and sources

The [original 16-page PDF](/public/research/se2/conjugate_times_se2.pdf) is the October snapshot. The December manuscript linked above contains the revised proof. The 22 November 2026 update includes the full coefficient sign chart and the nonzero derivative of the indexed alpha endpoint. The [coefficient sign chart sources](/public/research/se2/coefficient-sign-chart.zip) reproduce the endpoint check. The [Riccati proof sources](/public/research/se2/riccati-deficit.zip) reproduce Lemma 3.2. Peer review remains open.

Foundational sources are Moiseev–Sachkov's [Maxwell-strata paper](https://doi.org/10.1051/cocv/2009004) and Sachkov's [conjugate/cut-time paper](https://doi.org/10.1051/cocv/2009031). Complete citations and statement locators are in the PDF. The project-local literature catalogue preserves its reading and edition limits.

Continue to [the conjugate locus](/articles/se2-conjugate-locus/): apply the endpoint map to the singular sources identified here. The [snapshot manifest](/public/research/se2/se2-provenance.json) records the exact source and PDF hashes used for this web edition.

[Inspect the Lean proof step and its manuscript passage in Proof Atlas](/projects/proof-atlas/se2-articles/#se2-conjugate-times).

</div>
