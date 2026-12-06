---
layout: distill
last_modified_at: 2026-10-14
title: "Forbidden Directions: Exact Magnetic Laws and Estimator Limits"
subtitle: >
  A holonomy growth law and exact magnetic identities hold under stated assumptions. Matched estimator comparisons favour standard fits, and a purported magnetospheric null census fails its domain audit.
date: 2026-08-05 09:00:00
categories: [mathematics]
tags: [sub-riemannian, magnetic-fields, holonomy, connections, nonholonomic, plasma]
image: /public/img/posts/forbidden-directions-1.svg
result: '$\delta(\varepsilon)=1-\tfrac{2}{\pi}K(2\varepsilon),\quad \varepsilon<\tfrac12$'
description: >
  How the magnetic field sets the cost of accumulating flux, what its refocusing pattern can measure, and where simpler estimators win.
series: preferred-directions
series_title: "The Geometry of Forbidden Directions"
series_part: 1
comments: true
---

<div class="l-body" markdown="1">

The question is whether the shape of allowed motion can reveal a magnetic field and its zeros. Imagine keeping track of the flux swept by a path as well as its position. You can step north or east, but you cannot change the flux at fixed position without first going around a loop. The cost of getting to that extra coordinate gives a way to distinguish a direction that is genuinely unavailable from one that is merely slow. We then test whether the same geometry measures anything that conventional field estimates miss.

**Results and scope.** Tracking the change accumulated around a loop (the holonomy) gives the identity $Q=d+k+2$: the $d$ spatial coordinates each contribute one, while the flux coordinate contributes the field’s order of vanishing $k$ plus two. This holds under the stated finite-order assumptions. Exact magnetic identities and tested profile corrections hold under their stated assumptions; the geometric check for magnetic nulls (points where the field vanishes) has not outperformed standard detection or classification.

[Research timeline](#research-timeline) · Published chapters in order.

**Admissible motion.** Sub-Riemannian geometry models directions that cannot be followed directly but can be reached by combining allowed motions. Anisotropic coefficients alone, including slow cross-field diffusion, define a Riemannian model. The [selection rule](#the-selection-rule) distinguishes these cases.

The **growth vector** tracks how many directions are reachable by direct moves, then by successive combinations of those moves. **Ball–box exponents** describe how far each coordinate can change with a small length budget. A **caustic** is the pattern where initially nearby trajectories refocus.

**Scope of the construction.**

> If a physical environment carries **a connection whose curvature is a physical field**,
> it carries genuine sub-Riemannian geometry — and then the geometry *reads that field
> off*: the growth vector gives the field's vanishing order, the ball–box exponents give the
> cost of accumulating holonomy, and the caustic gives a profile-calibrated combination
> of the field's gradient and profile curvature — $(1-\tfrac34\beta)|\nabla\ln B|^2$
> at leading order for one-dimensional profiles (Part 3, article §4).

(One direction only: sub-Riemannian geometry also arises without any field — rolling,
parking, the falling cat — so the field-curvature environments are a *class* of SR
geometries, not the definition of them.)

A **connection**[^connection] is a rule for carrying a quantity along a path; its
**curvature** is the local rate of mismatch per enclosed area. The mismatch accumulated around a whole loop is the **holonomy**. For a magnetic
field, the connection is the vector potential $\mathbf A$, the curvature is $\mathbf B$, and
the holonomy is the magnetic flux $\varphi = \oint \mathbf A\cdot d\boldsymbol\ell$ you sweep.
Adjoin that flux to position as an extra coordinate, and moving in the flux direction becomes
*forbidden except by going around a loop*. That is the sub-Riemannian structure this program
studies.

## The selection rule

The construction requires a constraint on admissible motion. Most **anisotropic** transport models, where travel is easier in some directions than others, do not meet this condition. In the table, a **bracket** measures what changes when two allowed moves are made in opposite orders; a **contact** structure here is one where a bracket opens the missing direction.

| Environment | What the structure is | Sub-Riemannian? |
|---|---|---|
| Cross-field transport, $D_\perp \ll D_\parallel$ | *coefficient* anisotropy | ✗ — anisotropic Riemannian, still $Q = n$ |
| The limit $D_\perp \to 0$ | rank-1 distribution | ✗ — integrable (field lines), no bracket |
| Anisotropic media, birefringence | Finsler metric | ✗ — $Q = n$ |
| Gravitational structure formation | a *flow*, no control system | ✗ — no distribution at all |
| **Magnetic field** | connection $\mathbf A$, curvature $\mathbf B$ | ✓ — contact where $\mathbf B \neq 0$ |
| **Rotating frame** (Coriolis) | connection, curvature $2\boldsymbol\omega$ | ✓ — uniform rotation *is* Heisenberg |
| **Berry connection** | Berry curvature | ✓ — but degeneracies diverge, a distinct regime |

The diagnostic that separates the rows is the **homogeneous dimension** $Q$, the exponent in
how a small ball grows, $\mathrm{vol}\,B(r)\sim r^{Q}$ — that formula holds where the structure
is regular; at the singular points themselves (the nulls) $Q$ is defined through the dilation
weights, and whether the ball volume obeys the same exponent there is an open question
([Appendix D3](/mathematics/2026/08/19/forbidden-directions-D3-the-law-derived/)). A Riemannian space (however anisotropic)
has $Q$ equal to its ordinary dimension $n$. A genuinely sub-Riemannian space has $Q > n$ —
it is "bigger than it looks" because the forbidden direction is expensive to reach. **Slow
directions do not raise $Q$; forbidden directions do.** Why this matters so much — and why a
gravitational caustic can *counterfeit* $Q > n$ at a single point without being sub-Riemannian
— is the subject of [Appendix D2](/mathematics/2026/08/18/forbidden-directions-D2-selection-rule/).

## The law: Q = d + k + 2

The program's central organising identity — a two-line dimensional count under the assumptions below, verified numerically wherever the program has probed
it. Adjoin the holonomy $\varphi$ to a
$d$-dimensional space; then wherever the curvature (field) vanishes to order $k$,

$$
\boxed{\,Q \;=\; d \;+\; k \;+\; 2\,}
$$

Each term is one physical idea. The **$d$** spatial directions are drivable directly (weight
one each). The flux coordinate $\varphi$ is not — you accumulate it only by enclosing area,
and *flux is area-like*: a loop of size $r$ encloses area $\sim r^2$ and catches flux
$\sim B\,r^2$. Where the field is ordinary that makes $\varphi$ a **weight-2** coordinate (the
"$+2$"); where the field *vanishes* to order $k$, the same loop catches only $\sim r^k\cdot r^2$,
so $\varphi$ costs even more — **weight $k+2$** (the "$+k$"). The figure makes the area
argument visible.

[^connection]: A connection is a rule for transporting a quantity (a phase, a frame, a vector) along a path so it stays "parallel"; go around a loop and you generally come back rotated or shifted — that leftover is the holonomy, and the field that causes it is the curvature.

</div><!-- /.l-body -->

<figure class="interactive-program l-body" id="fig-holonomy">
  <div style="text-align:center; margin-bottom:0.5em;">
    <button class="fig-toggle active" id="fd-b-uniform">ordinary field (k=0)</button>
    <button class="fig-toggle" id="fd-b-null">near a null (k=1)</button>
    <button id="fd-replay" style="font-size:0.8rem;padding:2px 12px;cursor:pointer;border:1px solid #bbb;background:#fafafa;border-radius:3px;">replay</button>
  </div>
  <div id="fd-holonomy" style="text-align:center;"></div>
  <figcaption>
    <strong>Why the flux coordinate is area-like.</strong> A charged particle drives a loop;
    the shaded region is the area it encloses, and the meter is the magnetic flux
    $\varphi = B \times \text{area}$ it accumulates — the "forbidden" third coordinate, reached
    only by going around. Because area grows as (loop size)$^2$, flux is a <em>weight-2</em>
    coordinate, giving $Q = d + 2$. <em>Near a null</em> the field is weak in the loop's
    interior, so the same loop catches far less flux (fainter shading): the coordinate costs
    more to reach — weight $k+2$ — and $Q$ rises to $d + k + 2$. Schematic; the measured
    exponents are in Part 2.
  </figcaption>
</figure>

<script>
(function () {
  const host = document.getElementById("fd-holonomy");
  if (!host) return;
  const ns = "http://www.w3.org/2000/svg";
  const SANS = "'Source Sans 3', system-ui, sans-serif";
  const MONO = "'JetBrains Mono', monospace";
  const W = 520, H = 300, cx = 150, cy = 155, R = 92;
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  svg.style.maxWidth = "520px"; svg.style.width = "100%";
  host.appendChild(svg);
  const el = (t, a, tx) => { const e = document.createElementNS(ns, t);
    for (const k in a) e.setAttribute(k, a[k]); if (tx != null) e.textContent = tx; return e; };

  let mode = "uniform";        // "uniform" | "null"
  let t0 = performance.now();

  function frame(now) {
    const T = 3.2;                                   // seconds per loop
    let f = ((now - t0) / 1000) / T;                 // fraction of loop
    if (f > 1) f = 1;
    const ang = f * 2 * Math.PI;
    while (svg.firstChild) svg.removeChild(svg.firstChild);

    // field strength weighting: uniform=1 everywhere; null grows from centre outward
    const fieldColor = mode === "uniform" ? "#1565c0" : "#1565c0";
    // shaded swept sector (the enclosed area so far)
    const nseg = Math.max(1, Math.round(f * 60));
    let d = `M ${cx} ${cy}`;
    for (let i = 0; i <= nseg; i++) {
      const a = (i / 60) * ang * (60 / Math.max(nseg, 1));
      d += ` L ${(cx + R * Math.cos(a - Math.PI / 2)).toFixed(1)} ${(cy + R * Math.sin(a - Math.PI / 2)).toFixed(1)}`;
    }
    d += " Z";
    // flux caught: uniform -> area; null -> area weighted small near centre (field ~ radius)
    const areaFrac = f;                              // fraction of full disc area swept
    const opacity = mode === "uniform" ? 0.16 : 0.055;
    svg.appendChild(el("path", { d, fill: fieldColor, "fill-opacity": opacity, stroke: "none" }));

    // the loop outline
    svg.appendChild(el("circle", { cx, cy, r: R, fill: "none", stroke: "#bbb", "stroke-width": 1, "stroke-dasharray": "3 4" }));
    // the traced arc so far
    const ax = cx + R * Math.cos(ang - Math.PI / 2), ay = cy + R * Math.sin(ang - Math.PI / 2);
    const large = ang > Math.PI ? 1 : 0;
    if (f > 0.001)
      svg.appendChild(el("path", { d: `M ${cx} ${cy - R} A ${R} ${R} 0 ${large} 1 ${ax.toFixed(1)} ${ay.toFixed(1)}`,
        fill: "none", stroke: "#1565c0", "stroke-width": 2 }));
    // the particle
    svg.appendChild(el("circle", { cx: ax, cy: ay, r: 4.5, fill: "#e65100" }));
    // null marker at centre in null mode
    if (mode === "null") {
      svg.appendChild(el("circle", { cx, cy, r: 3, fill: "#e65100" }));
      svg.appendChild(el("text", { x: cx, y: cy + 16, "text-anchor": "middle", "font-size": 10, fill: "#e65100", "font-family": SANS }, "B ≈ 0 here"));
    }

    // flux meter
    const mx = 330, my = 60, mw = 150, mh = 22;
    const fluxFrac = mode === "uniform" ? areaFrac : areaFrac * 0.34;   // less flux near a null
    svg.appendChild(el("text", { x: mx, y: my - 8, "font-size": 12.5, fill: "#333", "font-family": SANS }, "flux φ = B × area"));
    svg.appendChild(el("rect", { x: mx, y: my, width: mw, height: mh, rx: 3, fill: "#f2f2f2", stroke: "#ddd" }));
    svg.appendChild(el("rect", { x: mx, y: my, width: (mw * fluxFrac).toFixed(1), height: mh, rx: 3, fill: "#1565c0", "fill-opacity": 0.8 }));
    svg.appendChild(el("text", { x: mx, y: my + mh + 30, "font-size": 12, fill: "#555", "font-family": SANS }, mode === "uniform" ? "ordinary field:" : "near a null:"));
    svg.appendChild(el("text", { x: mx, y: my + mh + 48, "font-size": 12.5, fill: "#333", "font-family": MONO },
      mode === "uniform" ? "φ ~ r²  (weight 2)" : "φ ~ r³  (weight 3)"));
    svg.appendChild(el("text", { x: mx, y: my + mh + 74, "font-size": 13, fill: "#e65100", "font-family": MONO, "font-weight": 700 },
      mode === "uniform" ? "Q = d + 2" : "Q = d + 1 + 2"));

    if (f < 1) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  const bu = document.getElementById("fd-b-uniform"), bn = document.getElementById("fd-b-null");
  bu.onclick = () => { mode = "uniform"; bu.classList.add("active"); bn.classList.remove("active"); t0 = performance.now(); requestAnimationFrame(frame); };
  bn.onclick = () => { mode = "null"; bn.classList.add("active"); bu.classList.remove("active"); t0 = performance.now(); requestAnimationFrame(frame); };
  document.getElementById("fd-replay").onclick = () => { t0 = performance.now(); requestAnimationFrame(frame); };
})();
</script>

<div class="l-body" markdown="1">

## Positive results and their scope

The numerical results and derivations are recorded in [the experiment reports](https://github.com/moiseevigor/moiseevigor.github.io/tree/master/research/preferred-directions/docs).

| Result | Question | Verdict |
|---|---|---|
| **The law (2D)** | Is $Q = d+k+2$ real? | ✓ confirmed, orders $k=0,1,2,3$: exponents $2,3,4,5$ |
| **The moduli** | Does the caustic read $\nabla B$? | ✓ confirmed on the exponential profile: $\delta = -\varepsilon^2 + O(\varepsilon^4)$, $\varepsilon = \lvert\nabla\ln B\rvert\,r_L$ — with a later-derived qualifier: the leading coefficient is profile-dependent, $c_2 = 1-\tfrac34\beta$ in general (Part 3, article §4) |
| **The law (3D)** | Does $Q = k+5$ hold in 3D? | ✓ confirmed; the growth vector jumps $5\to6$ at a null |
| **Null detection** | Does it agree with the standard finder? | ✓ on an analytic solenoidal test field (location + order); on real extrapolations the raw-grid read needs the super-pixel scale window, and the tangent-cone $Q$ is a consistency check, not an independent detection (Part 4) |

Three cases specify the scope. **Uniform magnetic motion is exactly the Heisenberg
group** — a classical identification (it is the isoperimetric/magnetic model in Montgomery's
book), stated here because the whole program leans on it: the Larmor orbit of a charged
particle *is* a sub-Riemannian geodesic, and the flux it sweeps is the Heisenberg group's
third coordinate. **The caustic measures the field
gradient**: the deviation of the refocusing pattern from the flat model scales as the square
of the dimensionless gradient — with unit coefficient on the exponential profile, and with
the calibration $(1-\tfrac34\beta)$ for general one-dimensional profiles — invertible as a
leading-order estimator once that profile factor is supplied (Part 3, and the companion
article's §4). And **the growth vector indexes magnetic nulls**:
it sits at $Q = d+2$ almost everywhere and pops up by exactly $k$ on the measure-zero set where
the field vanishes to order $k$ — a curvature-degeneracy meter in principle; what "detection"
costs on real data is tested in Parts 4 and 5.

## Negative results

The growth vector confirms the order of sampled nulls at locations supplied by a standard finder. It does not distinguish radial from spiral type. An integrated classifier works on the synthetic battery, but a fitted field Jacobian is more robust in the matched noise comparison. Likewise, a scale-crossover estimate of pair separation loses to a polynomial fit and root finding by one to four orders of magnitude. [Null classification]({% post_url 2026-08-24-forbidden-directions-null-gallery %}); [matched estimator race]({% post_url 2026-08-30-forbidden-directions-litmus-tests %}).

The T96 magnetospheric census's physical interpretation was withdrawn: all 70 audited core-box roots lie outside the model's own magnetopause, and no interior null was found at the seven tested IMF values. These are structures of a model continuation, not observed magnetospheric nulls. A solar-emergence sequence also did not capture a fold birth. [Domain audit and collision tests]({% post_url 2026-08-27-forbidden-directions-transition-state %}).

The exact period-average identity for the exponential profile is a positive analytical result. Identification of that period with conjugate time remains a numerically supported conjecture. Singular-point ball-volume scaling and a general physical null detector are not established by the growth identity alone. [Analytical status and results]({% post_url 2026-08-30-forbidden-directions-litmus-tests %}).

## Glossary

- **Connection / holonomy / curvature** — a rule for transporting a quantity along a path; the
  net change around a loop; the local mismatch per enclosed area. For magnetism: $\mathbf A$, the flux
  $\varphi$, and $\mathbf B$.
- **Homogeneous dimension $Q$** — the exponent in ball-volume growth $\mathrm{vol}\,B(r)\sim r^Q$
  at regular points; at a singular point (a null) $Q$ is read from the dilation weights, and
  whether ball volume obeys the same exponent there is open. Equals the ordinary dimension for a
  Riemannian space, exceeds it for a sub-Riemannian one.
- **Forbidden vs slow direction** — a forbidden direction is reachable only by a bracket of
  allowed moves (it raises $Q$); a slow direction is still directly drivable (it does not).
- **Vanishing order $k$** — the order to which the field vanishes at a point; $k=0$ where
  $\mathbf B\neq0$, $k=1$ at a generic null.
- **Larmor orbit** — the circular path of a charged particle in a magnetic field; here, a
  sub-Riemannian geodesic.
- **Magnetic null** — a point where $\mathbf B = 0$; a *candidate* reconnection site in plasma
  physics (reconnection itself requires localized non-ideal evolution, and can occur without a
  null — Pontin & Priest 2022).

{% include research-program-timeline.html %}


## References

- R. Montgomery (2002). <em>A Tour of Subriemannian Geometries, Their Geodesics and
  Applications</em>. AMS Mathematical Surveys and Monographs 91.
- A. Agrachev, D. Barilari &amp; U. Boscain (2019). <em>A Comprehensive Introduction to
  Sub-Riemannian Geometry</em>. Cambridge University Press.
- V. I. Arnold, B. A. Khesin (1998). <em>Topological Methods in Hydrodynamics</em>. Springer.
  (ABC / Beltrami fields.)
- D. I. Pontin &amp; E. R. Priest (2022). "Magnetic reconnection: MHD theory and modelling."
  <em>Living Rev. Solar Phys.</em> 19, 1.
  <a href="https://doi.org/10.1007/s41116-022-00032-9">doi:10.1007/s41116-022-00032-9</a>.
  (Nulls vs reconnection: non-ideal evolution required; reconnection possible without nulls.)
- D. W. Longcope (2005). "Topological methods for the analysis of solar magnetic fields."
  <em>Living Rev. Solar Phys.</em> 2, 7. (Magnetic charge topology and coronal nulls.)

</div><!-- /.l-body -->
