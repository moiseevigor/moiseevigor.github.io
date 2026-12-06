---
layout: distill
last_modified_at: 2026-10-13
title: "The Inverse Map: Reading the Fingerprint"
subtitle: >
  We test which of four known motion rules can be recovered from noisy
  simulations. A count of reachable directions gives a first answer; travel
  times distinguish two rules that look alike at very small scales.
date: 2026-07-22 09:00:00
categories: [mathematics]
tags: [sub-riemannian, caustics, lie-groups, inverse-problems, classification, optimal-control]
image: /public/img/posts/caustics-groups-3.svg
description: >
  Part 3 of the caustics-to-groups series: the inverse estimator. Splitting the
  Heisenberg/SE(2) alias with the nilpotent-deviation moduli; the confusion matrix over
  four groups with graceful, class-preserving degradation; the aliasing map and its two
  rigidity points; and calibrated silence on effective (non-group) flows.
series: caustics-to-groups
series_title: "From Caustics to Groups"
series_part: 3
hidden: true
comments: true
---

<div class="l-body" markdown="1">

<div class="callout">
<div class="callout-title">Which clues survive noise?</div>
<a href="{% post_url 2026-07-15-caustics-to-groups-research-program %}">Part 1</a>
asks what we can infer about a motion rule from where nearby paths focus.
<a href="{% post_url 2026-07-18-caustics-to-groups-forward-map %}">Part 2</a>
generates paths with known rules and measures the <strong>growth vector</strong>:
how many independent directions become reachable as we combine the permitted
moves. This separates several models but gives the same answer for Heisenberg
and SE(2). We now test whether the time it takes nearby paths to refocus
breaks that tie. A table of true versus predicted labels (the confusion
matrix) shows where the method is right, where only a family of answers is
justified, and where a claim of exact identification would overreach. These
are simulations with known answers, not a test on measured biological data.
</div>

**The clue the growth vector can't give.** Heisenberg and SE(2) approach the same limiting geometry when viewed at smaller and smaller scales (their tangent cone, Part 2). The limit alone cannot distinguish them. The difference only shows at *finite*
scale, in how each group's caustic refocuses. A Heisenberg geodesic refocuses exactly when
its circle closes — at time $2\pi/|w|$ for vertical momentum $w$, a law we can prove and the
code reproduces to machine precision. SE(2) is *curved*, and its geodesics refocus **early** —
the more so the larger the loop:

| momentum $w$ | SE(2) refocus time ÷ flat law | reading |
|---|---|---|
| 4 (tight loops) | 0.985 | almost flat — approaching the tangent-cone limit |
| 1.41 | 0.901 | curvature showing |
| 0.5 (wide loops) | 0.658 | strongly early — 34% short of flat |

(Values: one minus the SE(2) entries of `deviation_curves` in `artifacts/e1_results.json`,
computed on the momentum grid $w = 0.5,\ 0.84,\ 1.41,\ 2.38,\ 4$ at launch angle $0.3$ rad.)

Average that shortfall over a range of momenta and you get a single number, the
**nilpotent-deviation** $\delta$ — how far a group's caustic departs from the flat model.
Heisenberg scores $\delta \approx 0$ (it *is* the flat model); SE(2) scores $\delta \approx
0.14$. That gap is the whole ballgame: it's the clue that breaks the tie the growth vector
can't.

**The fingerprint, assembled.** The classifier reads three things, in order:

1. the **growth vector** → the class: $(2,3)$ = {Heisenberg, SE(2)}, $(2,3,4)$ = Engel,
   $(2,3,5)$ = Cartan;
2. within $(2,3)$, the **deviation** $\delta$ → Heisenberg (flat) vs SE(2) (curved);
3. the **abnormal bit**[^abnormal] → a coarse, robust corroborator that splits the contact
   groups from Engel/Cartan.

Run it on noisy synthetic caustics from each group, 25 fresh realizations apiece, and tally
what it guesses. That table is the confusion matrix.

[^abnormal]: Some geometries have a second kind of shortest path, forced by the shape of the allowed directions rather than the metric; whether they exist is a coarse yes/no (Heisenberg and SE(2): no; Engel and Cartan: yes) that survives noise well because it only asks how many directions you can drive, not the fine structure.

</div><!-- /.l-body -->

<figure class="interactive-program l-middle" id="fig-confusion">
  <div style="text-align:center; margin-bottom:0.5em;">
    <button class="fig-toggle active" id="cm-b0">clean (noise 0.001)</button>
    <button class="fig-toggle" id="cm-b1">noise 0.01</button>
    <button class="fig-toggle" id="cm-b2">noise 0.03</button>
  </div>
  <div id="c2g-confusion" style="text-align:center;"></div>
  <figcaption>
    <strong>True group versus predicted group (experiment E1).</strong> Rows are the generating model,
    columns the classifier’s guess, over 25 runs per group; darker cells mean more runs. The first four
    columns are exact group labels; <em>E/C</em> and <em>H/S</em> are <em>coarse</em> guesses
    ("it's Engel-or-Cartan / Heisenberg-or-SE(2)") the classifier falls back to when noise
    blurs the fine detail. Clean data: an essentially perfect diagonal (one Cartan realization hedges to
    <em>E/C</em>), the Heisenberg/SE(2) tie broken by $\delta$. As noise rises the step-3 groups (Engel, Cartan)
    slide into the <em>E/C</em> coarse column — the correct <em>class</em> — and never into a
    wrong exact group; the only wrong answers in the three matrices are 2 of 25 Engel
    realizations at noise 0.03 that land in the wrong coarse class <em>H/S</em>. The failure
    mode is honest hedging, not confident error. "Exact" accuracy counts the diagonal;
    "class" accuracy also counts a coarse label that contains the true group; both are out
    of 100 realizations (chance 0.25). Noise is the standard deviation of Gaussian jitter added to
    geodesic endpoints, in group units; 400 geodesics per realization. Data:
    <code>research/caustics-to-groups/artifacts/e1_results.json</code> (full run: 25 evaluation
    seeds per group, threshold calibrated on 10 disjoint seeds).
  </figcaption>
</figure>

<script>
(function () {
  const host = document.getElementById("c2g-confusion");
  if (!host) return;
  const ns = "http://www.w3.org/2000/svg";
  const SANS = "'Source Sans 3', system-ui, sans-serif";
  const MONO = "'JetBrains Mono', monospace";
  const ROWS = ["Heisenberg", "SE(2)", "Engel", "Cartan"];
  const COLS = ["Heis", "SE2", "Eng", "Car", "E/C", "H/S"];
  // real E1 counts (25 per row); columns = Heis,SE2,Eng,Car,Engel/Cartan,Heisenberg/SE(2)
  const M = {
    "0.001": [[25,0,0,0,0,0],[0,25,0,0,0,0],[0,0,25,0,0,0],[0,0,0,24,1,0]],
    "0.01":  [[25,0,0,0,0,0],[0,25,0,0,0,0],[0,0,20,0,5,0],[0,0,0,18,7,0]],
    "0.03":  [[25,0,0,0,0,0],[0,25,0,0,0,0],[0,0,4,0,19,2],[0,0,0,1,24,0]]
  };
  const ACC = { "0.001": "exact 0.99 · class 1.00", "0.01": "exact 0.88 · class 1.00",
                "0.03": "exact 0.55 · class 0.98" };
  const W = 560, H = 300, mL = 92, mT = 44, cw = 58, ch = 46;
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  svg.style.maxWidth = "560px"; svg.style.width = "100%";
  host.appendChild(svg);
  const el = (t, a, tx) => { const e = document.createElementNS(ns, t);
    for (const k in a) e.setAttribute(k, a[k]); if (tx != null) e.textContent = tx; return e; };

  function render(key) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    const m = M[key];
    // column headers
    COLS.forEach((c, j) => {
      const coarse = j >= 4;
      svg.appendChild(el("text", { x: mL + cw * (j + 0.5), y: mT - 24, "text-anchor": "middle",
        "font-size": 11, fill: coarse ? "#999" : "#333", "font-family": SANS,
        "font-style": coarse ? "italic" : "normal" }, c));
    });
    svg.appendChild(el("text", { x: mL + cw * 3, y: 14, "text-anchor": "middle", "font-size": 11,
      fill: "#555", "font-family": SANS }, "classifier's guess  →"));
    m.forEach((row, i) => {
      svg.appendChild(el("text", { x: mL - 8, y: mT + ch * (i + 0.5) + 4, "text-anchor": "end",
        "font-size": 11.5, fill: "#333", "font-family": SANS }, ROWS[i]));
      row.forEach((v, j) => {
        const x = mL + cw * j, y = mT + ch * i;
        const diag = (i === j);
        const frac = v / 25;
        const base = diag ? [43, 108, 176] : (j >= 4 ? [47, 133, 90] : [197, 48, 48]);
        const fill = v === 0 ? "#f7f7f7"
          : `rgba(${base[0]},${base[1]},${base[2]},${0.15 + 0.8 * frac})`;
        svg.appendChild(el("rect", { x: x + 2, y: y + 2, width: cw - 4, height: ch - 4, rx: 3,
          fill, stroke: "#e2e2e2", "stroke-width": 1 }));
        if (v > 0) svg.appendChild(el("text", { x: x + cw / 2, y: y + ch / 2 + 4,
          "text-anchor": "middle", "font-size": 12, "font-family": MONO,
          fill: frac > 0.5 ? "#fff" : "#333", "font-weight": diag ? 700 : 400 }, v));
      });
    });
    svg.appendChild(el("text", { x: mL, y: H - 8, "text-anchor": "start", "font-size": 11.5,
      fill: "#555", "font-family": SANS }, "accuracy: " + ACC[key]));
  }
  const btns = [["cm-b0", "0.001"], ["cm-b1", "0.01"], ["cm-b2", "0.03"]];
  btns.forEach(([id, key]) => {
    document.getElementById(id).onclick = () => {
      render(key);
      btns.forEach(([bid]) => document.getElementById(bid).classList.toggle("active", bid === id));
    };
  });
  render("0.001");
})();
</script>

<div class="l-body" markdown="1">

## Reading the matrix

**Clean data: a near-perfect diagonal.** Every group named correctly (one Cartan realization hedges
to the coarse class — 24 of 25 exact). The Heisenberg/SE(2) tie that stumped the growth vector
is broken cleanly by $\delta$: those two rows never bleed into each other, at any noise level in
the study. The moduli component does exactly the job the series was premised on.

**Under noise, it degrades the right way.** Turn up the measurement noise and the contact groups
(Heisenberg, SE(2)) stay pinned to the diagonal, while Engel and Cartan slide sideways — but into
the green *E/C* column, the correct *class*, not into a wrong group. That green column is the
abnormal bit doing its work: it asks only "how many directions can you drive?", a question so
coarse it survives noise that erases the fine growth-vector detail (in experiment E2, at noise 0.03,
the full growth vector fails for Cartan in 20 of 20 trials, while the abnormal bit is right
in 20 of 20). So the classifier's exact-group accuracy falls with noise, but its *class-level*
accuracy barely moves — from 1.00 to 0.98 (exact-group accuracy falls from 0.99 to 0.55 over the
same range). **It hedges honestly; it almost never guesses wrong.** For a
method meant to eventually face real data, falling back to "I can only narrow it to two" is exactly the
right kind of failure.

## The aliasing map: where a single clue is load-bearing

Which clue separates which pair? Running each observable on each pair gives a clean map, and it has
exactly two **rigidity points** — pairs held apart by a *single* clue:

- **Heisenberg vs SE(2)** — identical growth vector, identical abnormal bit; separated **only by
  $\delta$**. Remove the deviation moduli and they become indistinguishable.
- **Engel vs Cartan** — both have abnormals, so that bit is useless here; separated **only by the
  growth vector**. Remove it and they collapse together.

Every other pair is separated redundantly (by growth vector *and* abnormal bit), and no pair is
fully aliased under the complete kit. This is the honest rigidity statement the program wanted: not
"everything is distinguishable", but *exactly which distinctions rest on which single piece of
evidence* — and therefore which would be lost first if that evidence were unavailable in the wild.

## Calibrated silence: knowing when not to answer

The sharpest test of an inference method is whether it refuses when it should. A real cosmic-web
caustic field is **not** a single group — it is a patchwork of sheets, filaments and nodes, each
with different local structure. Point the detector at such a field and the honest answer is *"there
is no one group here."*

In the synthetic effective-flow control, no vector occupies even 40% of sampled base points, and the detector abstains. A later [gravitational counterexample](https://github.com/moiseevigor/moiseevigor.github.io/blob/master/research/caustics-to-groups/docs/E5-no-sr-structure-in-gravity.md) shows why that control cannot establish a physical inference from a cosmic-web flow: gravity supplies no controlled distribution, and a fold can imitate the pointwise scaling exponent.

## Result and scope

The synthetic tests separate the stated candidate groups and map which distinctions depend on one observable. They establish neither an unrestricted inverse theorem nor identification from a lone local caustic germ. The effective-flow test below is a synthetic abstention control, not an observation of physical gravitational growth vectors.

The classifier result is restricted to these synthetic candidate models. Inference on an actual diffusion-MRI acquisition remains unmeasured. [Synthetic SE(3) scope]({% post_url 2026-07-26-caustics-to-groups-in-the-wild %}) and [full methods and evidence](https://github.com/moiseevigor/moiseevigor.github.io/tree/master/research/caustics-to-groups) document the boundary.

## Glossary

- **Growth vector** — how fast a group's hidden dimensions fill in; sorts the four models into
  three classes (Part 2).
- **Nilpotent deviation $\delta$** — how far a group's caustic refocusing departs from the flat
  (Heisenberg) law; 0 for Heisenberg, ~0.14 for SE(2); breaks their tie.
- **Abnormal bit** — coarse yes/no for a distribution-forced kind of shortest path; splits contact
  groups from Engel/Cartan and is unusually noise-robust.
- **Confusion matrix** — rows = truth, columns = guess; a perfect classifier is a pure diagonal.
- **Coarse label (E/C, H/S)** — a class-level guess ("Engel-or-Cartan") the classifier falls back to
  when noise blurs the exact group.
- **Aliasing / rigidity point** — a pair of groups separated by only one clue; removing it makes them
  indistinguishable.
- **Calibrated silence** — the method's refusal to name a group when the data is an effective flow
  with no single homogeneous structure.

</div><!-- /.l-body -->

<div class="l-body" markdown="1">
<div class="d-references" style="margin-top:2em; padding-top:1em;">
<h2>References</h2>
<ol>
  <li>A. Agrachev, D. Barilari &amp; U. Boscain (2019). <em>A Comprehensive Introduction to Sub-Riemannian Geometry</em>. Cambridge University Press.</li>
  <li>A. Agrachev &amp; D. Barilari (2012). "Sub-Riemannian structures on 3D Lie groups." <em>J. Dyn. Control Syst.</em> 18, 21–44. <a href="https://arxiv.org/abs/1007.4970">arXiv:1007.4970</a>.</li>
  <li>L. Sacchelli (2019). "Short geodesics losing optimality in contact sub-Riemannian manifolds and stability of the 5-dimensional caustic." <em>SIAM J. Control Optim.</em> 57, 2362–2391. <a href="https://arxiv.org/abs/1812.11340">arXiv:1812.11340</a>.</li>
  <li>Yu. L. Sachkov (2010). "Conjugate and cut time in the sub-Riemannian problem on the group of motions of a plane." <em>ESAIM: COCV</em> 16, 1018–1039. <a href="https://arxiv.org/abs/0903.0727">arXiv:0903.0727</a>.</li>
  <li>J. Feldbrugge, R. van de Weygaert, J. Hidding &amp; J. Feldbrugge (2018). "Caustic skeleton &amp; cosmic web." <em>JCAP</em> 05, 027. <a href="https://arxiv.org/abs/1703.09598">arXiv:1703.09598</a>.</li>
</ol>
</div>
</div><!-- /.l-body -->
