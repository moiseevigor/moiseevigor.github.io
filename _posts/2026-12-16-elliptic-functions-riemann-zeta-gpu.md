---
layout: post
title: "From elliptic integrals to the zeros of zeta"
subtitle: "Two centuries of history, one identity of Jacobi, and millions of Z(t) values on a GPU"
date: 2026-12-16 12:00:00 +0000
categories: [mathematics]
tags: [elliptic-functions, riemann-zeta, riemann-hypothesis, theta-functions, gpu, pytorch, number-theory]
permalink: /mathematics/elliptic-functions-riemann-zeta-gpu/
image: /public/img/posts/riemann-zeta-gpu/thumb.png
result: '$\vartheta_3(q)^2 = \tfrac{2K(m)}{\pi}\ \Rightarrow\ \Xi(t)=\tfrac12-(t^2+\tfrac14)\int_1^\infty \psi(x)\,x^{-3/4}\cos(\tfrac t2\ln x)\,dx$'
math: true
published: true
comments: false
description: "How Jacobi's theta functions gave Riemann the functional equation of zeta, how to compute Riemann's Xi from the complete elliptic integral K, and how to evaluate Hardy's Z(t) in large batches with PyTorch on CPU or GPU."
---

The arc length of an ellipse has no formula in elementary functions. In the 18th and early 19th century this problem produced elliptic integrals, elliptic functions and theta functions. In 1859, Riemann used one of Jacobi's theta identities to prove the functional equation of the zeta function, in the paper that states the Riemann hypothesis.

This post follows that thread in three steps:

1. a short history of elliptic functions and of $\zeta(s)$;
2. a computation of Riemann's $\Xi(t)$ from the **complete elliptic integral $K$**, using the [`elliptic`](https://github.com/moiseevigor/elliptic) library;
3. a batched evaluation of Hardy's $Z(t)$ in PyTorch, timed on an NVIDIA L4 and used to count 1.75 million zeta zeros.

Every number below comes from the script [`python/examples/riemann_zeta_gpu.py`](https://github.com/moiseevigor/elliptic/blob/master/python/examples/riemann_zeta_gpu.py) and is checked against [mpmath](https://mpmath.org) at 40–50 digits.

## Watch zeta pass through zero

As $t$ grows, the point $\zeta(\tfrac12+it)$ draws loops in the complex plane. Each time the curve passes through the origin, $t$ is the ordinate of a zero. The Riemann hypothesis says that every non-trivial zero is one of these passes on the line $\operatorname{Re}s=\tfrac12$.

<link rel="stylesheet" href="/public/css/riemann-zeta-anim.css">
<div class="zeta-anim" data-zeta-spiral>
  <div class="zeta-controls">
    <button type="button" data-play>Play</button>
    <label>Speed <select data-speed aria-label="Animation speed"><option value="0.5">0.5×</option><option value="1" selected>1×</option><option value="3">3×</option></select></label>
    <label class="grow">t <input data-t type="range" min="0" max="100" step="0.02" value="0" aria-label="Height t on the critical line"></label>
  </div>
  <canvas role="img" aria-label="Animated path of zeta(1/2 + it) in the complex plane for t from 0 to 100"></canvas>
  <p data-readout role="status" aria-live="off"></p>
  <p data-zeros></p>
  <p class="zeta-legend">Horizontal axis: Re ζ(½+it); vertical axis: Im ζ(½+it), both dimensionless and on the same linear scale. Colour runs from dark blue (t = 0) to yellow (t = 100). The dark dot is the origin; a red ripple marks each zero. Values are <code>elliptic.zeta</code> at steps of 0.02 in t, and zeros are bisected sign changes of <code>elliptic.hardyZ</code>, matching <code>mpmath.zetazero</code> to 10⁻⁹.</p>
  <noscript>Enable JavaScript to run the animation.</noscript>
</div>

## A short history

**Elliptic integrals (1718–1825).** Fagnano (1718) found that arcs of the lemniscate can be doubled and halved with ruler-and-compass algebra. Euler (1751–1753) turned this into a general *addition theorem* for integrals $\int dx/\sqrt{P(x)}$ with $P$ of degree 4. Legendre spent forty years reducing all such integrals to three standard kinds, $F(\varphi\mid m)$, $E(\varphi\mid m)$ and $\Pi(\varphi,n\mid m)$, and tabulated them by hand.

**Elliptic functions (1827–1829).** Abel and Jacobi had the decisive idea independently: invert the integral. If $u = F(\varphi\mid m)$, then $\varphi = \operatorname{am}(u)$ and $\operatorname{sn}u = \sin\varphi$ is a *doubly periodic* function of a complex variable, with periods $4K$ and $2iK'$. Jacobi's *Fundamenta Nova* (1829) wrote these functions as ratios of **theta functions**, rapidly converging $q$-series such as

$$
\vartheta_3(0, q) = \sum_{n=-\infty}^{\infty} q^{n^2}, \qquad q = e^{-\pi K'/K},
$$

where $q$ is the *nome*. Two of his identities matter here:

$$
\vartheta_3(0,q)^2 = \frac{2K(m)}{\pi} \qquad\text{and}\qquad \sum_{n} e^{-\pi n^2/x} = \sqrt{x}\,\sum_n e^{-\pi n^2 x}.
$$

The second is the modular transformation of $\vartheta_3$ under $\tau \to -1/\tau$. Weierstrass later rebuilt the theory around $\wp(z)$ and the lattice of periods. This is the form used in elliptic curves, and later in the proof of Fermat's Last Theorem.

**Zeta (1737–1859).** Euler showed $\sum n^{-s} = \prod_p (1-p^{-s})^{-1}$, which ties the integers to the primes. Riemann's eight-page memoir of 1859 extended $\zeta(s)$ to the whole complex plane, gave the explicit formula linking primes to the zeros of $\zeta$, and conjectured that all non-trivial zeros lie on the critical line $\operatorname{Re}s = \tfrac12$. His **second** proof of the functional equation multiplies $\zeta$ by $\Gamma(s/2)\pi^{-s/2}$, writes it as a Mellin transform of $\psi(x) = \sum_{n\ge1} e^{-\pi n^2 x}$, and uses Jacobi's theta transformation above. The symmetry $s \leftrightarrow 1-s$ of zeta comes from the modularity of a theta function.

**Computing zeros (1903–today).** Gram computed the first 15 zeros (1903). Hardy proved infinitely many lie on the line (1914). Siegel found in Riemann's unpublished notes the asymptotic formula Riemann had used to compute zeros by hand: the **Riemann–Siegel formula** (1932). Turing (1953) gave the first rigorous method for checking that no zero was missed, and ran it on the Manchester Mark 1. Odlyzko's computations near the $10^{20}$-th zero (1980s) matched the Montgomery–Dyson prediction that zero spacings follow random-matrix (GUE) statistics. In a rigorous finite-height computation, Platt and Trudgian (2021) verified that RH holds for all zeros up to height $3\cdot10^{12}$, that is, the first 12 363 153 437 138 zeros, checked with interval arithmetic.

## Where things stand in 2026

- **Lean-verified proof.** Levent Alpöge released a Lean proof of the Riemann hypothesis on 20 November 2026. The [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) verified that it proves Mathlib’s statement of RH and checked the exported proof with multiple independent checkers. The numerical experiments below illustrate the zeros on the critical line; they are not part of that proof.
- **Zero-density.** The biggest unconditional advance is Guth and Maynard (announced 2024). They improved Ingham's 1940 bound on how many zeros can lie far from the critical line, the first improvement in that range in about 85 years. Follow-up work has carried the method to GL₂ automorphic L-functions ([arXiv:2609.27715](https://arxiv.org/abs/2609.27715); survey in [arXiv:2607.04632](https://arxiv.org/abs/2607.04632)). Gafni and Tao used the new estimates for primes in short intervals ([arXiv:2505.24017](https://arxiv.org/abs/2505.24017)). Maynard himself calls the result a *workaround* for not having RH, not a road to it ([Scientific American](https://www.scientificamerican.com/article/the-riemann-hypothesis-the-biggest-problem-in-mathematics-is-a-step-closer/)).
- **de Bruijn–Newman constant.** RH is equivalent to $\Lambda \le 0$. Rodgers and Tao (2018) proved $\Lambda \ge 0$, and the Polymath 15 project and Platt–Trudgian bounded $\Lambda \le 0.2$. Together, the Lean-verified result and the Rodgers–Tao lower bound give $\Lambda=0$: RH holds "only just".
- **Elliptic side.** Recent work connects moments of $K$ to L-values of modular forms ([Au, arXiv:2509.19960](https://arxiv.org/abs/2509.19960)). Elliptic functions, theta and Eisenstein series have been formalized in Isabelle/HOL ([Eberl, Li, Paulson, ITP 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITP.2026.23)).
- **Computation.** Verification beyond $3\cdot10^{12}$ is so far only claimed by unreviewed GPU projects. The bottleneck is *certified* arithmetic (interval or ball arithmetic), not raw floating-point throughput.

## Step 1 — Riemann's $\Xi(t)$ from the elliptic integral $K$

On the critical line $s = \tfrac12 + it$, Riemann's function

$$
\Xi(t) = \xi(\tfrac12+it), \qquad \xi(s) = \tfrac12 s(s-1)\pi^{-s/2}\Gamma(\tfrac s2)\zeta(s),
$$

is **real**, and its zeros are exactly the non-trivial zeros of $\zeta$. The theta-function proof of the functional equation gives

$$
\Xi(t) = \frac12 - \left(t^2+\frac14\right)\int_1^\infty \psi(x)\,x^{-3/4}\cos\!\left(\frac t2\ln x\right)dx,
\qquad \psi(x) = \sum_{n\ge1} e^{-\pi n^2 x}.
$$

Jacobi's identity turns $\psi$ into the complete elliptic integral. With $q = e^{-\pi x}$ and $m$ the parameter whose nome is $q$:

$$
\psi(x) = \frac{\vartheta_3(0,q)-1}{2} = \frac{\sqrt{2K(m)/\pi}-1}{2}.
$$

In code, with `inversenomeq` ($q \mapsto m$) and Bulirsch's `cel1` ($K$ from the complementary modulus $k_c=\sqrt{1-m}$):

```python
import numpy as np, elliptic

def psi(x):
    m = elliptic.inversenomeq(np.exp(-np.pi * x))
    K = elliptic.cel1(np.sqrt(1.0 - m))
    return (np.sqrt(2.0 * K / np.pi) - 1.0) / 2.0

def Xi(t, nodes=200, xmax=12.0):
    g, w = np.polynomial.legendre.leggauss(nodes)       # Gauss–Legendre on [1, 12]
    x = 1 + (xmax - 1) * (g + 1) / 2;  w = w * (xmax - 1) / 2
    t = np.atleast_1d(t)[:, None]
    I = (w * psi(x) * x**-0.75 * np.cos(t / 2 * np.log(x))).sum(1)
    return 0.5 - (t[:, 0]**2 + 0.25) * I
```

The integrand decays like $e^{-\pi x}$, so cutting at $x=12$ costs nothing in double precision. Against mpmath:

| $t$ | $\Xi(t)$ via $K$ | mpmath (50 digits) |
|---|---|---|
| 0 | 4.971207781883e-01 | 4.971207781883e-01 |
| 5 | 2.755499973442e-01 | 2.755499973442e-01 |
| 14.1347… (1st zero) | 3.5e-13 | ≈ 0 |
| 21.0220… (2nd zero) | 7.5e-13 | ≈ 0 |
| 30 | −1.50152e-08 | −1.50166e-08 |

The first zeros appear at the right places. By $t=30$, though, only four digits are left: $\Xi(t)$ decays like $e^{-\pi t/4}$, while the two terms being subtracted stay of order one. The lower panel of the figure shows the decay. This *cancellation* is why nobody hunts zeros with $\Xi$ in double precision, and why Riemann himself used something else.

![Hardy Z(t) with the first 13 zeros marked above; the magnitude of Xi(t) on a log scale below, comparing the elliptic-integral and mpmath evaluations.](/public/img/posts/riemann-zeta-gpu/z_and_xi.png)

*Top: Hardy's $Z(t)$ (dimensionless, linear scale) against height $t$ on the critical line; red dots are the first 13 zeros from `mpmath.zetazero`. Bottom: $\lvert\Xi(t)\rvert$ (dimensionless, log scale) from the elliptic integral $K$ (solid) and from mpmath (dashed). The dips are the zeros; the overall decay is what limits this method.*

## Step 2 — Hardy's $Z(t)$, batched for the GPU

Multiply $\zeta(\tfrac12+it)$ by the phase $e^{i\theta(t)}$ and you get Hardy's function $Z(t)$. It is real, has the same size as $\zeta$ on the line, and changes sign at every simple zero. The Riemann–Siegel formula evaluates it with only $N=\lfloor\sqrt{t/2\pi}\rfloor$ terms:

$$
Z(t) = 2\sum_{n=1}^{N} \frac{\cos(\theta(t) - t\ln n)}{\sqrt n} + (-1)^{N-1}\left(\frac{t}{2\pi}\right)^{-1/4} C_0(p) + O(t^{-3/4}),
$$

$$
\theta(t) = \frac t2\ln\frac{t}{2\pi} - \frac t2 - \frac\pi8 + \frac{1}{48t} + \frac{7}{5760t^3}+\dots,\qquad
C_0(p) = \frac{\cos 2\pi(p^2-p-\tfrac1{16})}{\cos 2\pi p},\quad p = \sqrt{t/2\pi}-N.
$$

Each $t$ is independent, and the sum is an outer product of a vector of heights with a vector of $\ln n$. That is exactly the shape a GPU is good at. In PyTorch, with the sum taken in blocks of $n$ so memory stays at `len(t) × block`:

```python
import math, torch

def theta_rs(t):
    return t/2*torch.log(t/(2*math.pi)) - t/2 - math.pi/8 + 1/(48*t) + 7/(5760*t**3)

def Z(t, block=512):
    a = torch.sqrt(t / (2*math.pi));  N = torch.floor(a);  th = theta_rs(t)
    acc = torch.zeros_like(t)
    for n0 in range(1, int(N.max()) + 1, block):
        n = torch.arange(n0, min(n0 + block, int(N.max()) + 1), dtype=t.dtype, device=t.device)
        terms = torch.cos(th[:, None] - t[:, None]*torch.log(n)) / torch.sqrt(n)
        acc += (terms * (n <= N[:, None])).sum(1)
    p = a - N
    c = torch.cos(2*math.pi*p)
    c = torch.where(c.abs() < 1e-9, torch.full_like(c, 1e-9), c)   # removable singularity
    C0 = torch.cos(2*math.pi*(p*p - p - 1/16)) / c
    return 2*acc + (1 - 2*torch.remainder(N - 1, 2)) * (t/(2*math.pi))**-0.25 * C0

t = torch.linspace(1e6, 1e6 + 1e4, 2_000_000, dtype=torch.float64, device="cuda")
z = Z(t)
```

This sketch keeps only $C_0$, so its error is $O(t^{-3/4})$: about $10^{-3}$ at $t=100$ and $10^{-6}$ at $t=10^6$. The library version, `elliptic.hardyZ`, adds Gabcke's corrections $C_1,\dots,C_4$. Below $t=2000$ it switches to Euler–Maclaurin summation of $\zeta$ itself. Measured on an NVIDIA L4 against `mpmath.siegelz` at 40 digits:

| $t$ | `elliptic.hardyZ` on L4 | mpmath | abs. error |
|---|---|---|---|
| $10^2$ | 2.692697056664400 | 2.692697056664464 | 6.4e-14 |
| $10^3$ | 0.997794637522045 | 0.997794637521587 | 4.6e-13 |
| $10^4$ | −0.341394724208198 | −0.341394724231209 | 2.3e-11 |
| $10^6$ | −2.806133879520658 | −2.806133878430698 | 1.1e-09 |
| $10^8$ | 3.645409089245246 | 3.645407868093673 | 1.2e-06 |

The error now grows with $t$. Truncation is no longer the problem: it is below $10^{-13}$ from $t\approx 5000$ on. What limits accuracy is the *phase*. $\theta(t)$ and $t\ln n$ are of size $t\ln t$, and a double carries them only to about $10^{-16}\,t\ln t$ absolute. The CPU gives the same digits, so this is a limit of float64, not of the GPU.

**Float64 is not optional.** At $t=10^6$ the last term has phase $t\ln 398 = 5\,986\,452.005284$ rad. Float32 stores it as $5\,986\,452.000000$, which is already 0.005 rad off. At $t=10^8$ the error passes 1 rad, and every cosine becomes noise. This matters for hardware choice: consumer GPUs and the L4 run float64 at 1/32–1/64 of their float32 rate, while data-centre cards (A100, H100) run it at 1/2. For this workload the float64 rate, not the headline TFLOPS figure, sets the speed. `elliptic` therefore promotes float32 inputs to float64.

**Throughput.** Same script, same container, one Cloud Run job: NVIDIA L4 versus the job's 4 vCPUs, float64, best of three, device-resident data. Values are millions of function values per second.

| function | height $t$ | batch | L4 | 4 vCPU | speed-up |
|---|---|---|---|---|---|
| `hardyZ` | $10^4$ | $10^6$ | 9.40 | 0.48 | 20× |
| `hardyZ` | $10^6$ | $10^6$ | 3.65 | 0.16 | 23× |
| `hardyZ` | $10^6$ | $10^7$ | 2.83 | — | — |
| `hardyZ` | $10^8$ | $10^6$ | 0.50 | 0.02 | 25× |
| `zeta` $(\tfrac12+it)$ | $10$ | $10^6$ | 17.0 | 1.10 | 15× |
| `zeta` $(\tfrac12+it)$ | $10^3$ | $10^6$ | 4.86 | 0.21 | 23× |

Cost per value grows like $\sqrt{t}$ for `hardyZ` (Riemann–Siegel uses $N=\lfloor\sqrt{t/2\pi}\rfloor$ terms) and like $|t|$ for `zeta` (Euler–Maclaurin). Ten million values of $Z$ near $t=10^8$, about 4 000 terms each, take 21.5 s on one L4.

## Step 3 — counting zeros, and how a count can go wrong

The number of zeros with $0<\operatorname{Im}\rho<T$ is

$$
N(T) = \frac{\theta(T)}{\pi} + 1 + S(T), \qquad S(T) = \frac1\pi\arg\zeta(\tfrac12+iT) = O(\log T),
$$

and the mean spacing between zeros at height $t$ is $2\pi/\ln(t/2\pi)$. Counting sign changes of $Z$ on a grid gives a lower bound for the number of zeros on the line. If it matches $N(T)$, every zero up to $T$ is on the line and simple.

| range of $t$ | grid step | grid points | sign changes | $N(T)$ (mpmath) | device, time |
|---|---|---|---|---|---|
| (10, 10³) | spacing/20 | 16 thousand | 649 | 649 | M2 Pro CPU, < 0.01 s |
| (10, 10⁴) | spacing/20 | 234 thousand | **10 140** | 10 142 | M2 Pro CPU, 0.06 s |
| (10, 10⁴) | spacing/200 | 2.3 million | 10 142 | 10 142 | M2 Pro CPU, 0.39 s |
| (10, 10⁶) | spacing/40 | 76 million | **1 747 122** | 1 747 146 | NVIDIA L4, 23.3 s |

The coarse grids miss zeros: 2 below $10^4$, and 24 of 1.75 million below $10^6$. That is not a bug in $Z$. Where two zeros sit closer together than the grid step, the grid steps over both sign changes at once. Such near-collisions are called **Lehmer pairs**, and they are the reason RH verification uses smarter sampling: Gram points, Turing's method for certifying the count, and the Odlyzko–Schönhage algorithm. Odlyzko–Schönhage evaluates $Z$ at many points at once with FFTs, so about $T^{1/2}$ values near height $T$ cost $O(T^{1/2+\varepsilon})$ in total instead of $O(T^{1/2})$ each. Historically, qualifying Lehmer pairs yielded successively sharper lower bounds on $\Lambda$, approaching zero from below (see [Rodgers and Tao, §1](https://arxiv.org/abs/1801.05914)).

## Hearing the primes in the zeros

Riemann's explicit formula turns the zeros back into primes. With the Chebyshev function $\psi(x)=\sum_{p^k\le x}\ln p$, a staircase that jumps by $\ln p$ at every prime power,

$$
\psi(x) = x - \sum_{\rho} \frac{x^{\rho}}{\rho} - \ln 2\pi - \tfrac12 \ln\!\left(1-x^{-2}\right),
$$

valid at every $x$ that is not a prime power. For a zero $\rho=\tfrac12+i\gamma$ and its conjugate, the two terms add to the wave $2\sqrt{x}\,\dfrac{\tfrac12\cos(\gamma\ln x)+\gamma\sin(\gamma\ln x)}{\tfrac14+\gamma^2}$. Its amplitude grows like $\sqrt x$ *because* the zero sits on the line $\operatorname{Re}\rho=\tfrac12$. A zero off the line would add a wave growing like $x^{\operatorname{Re}\rho}$, and the primes would be distributed less evenly.

Press Play to add the first 1 000 zeros one wave at a time. The plot subtracts the main term $x$, so what remains is the part of the primes the zeros have to explain: the saw-tooth $\psi(x)-x$. With a dozen zeros the orange curve follows its swings; with 1 000 it lands on every step. Untick "subtract x" to see the plain staircase.

<div class="zeta-anim" data-zeta-primes>
  <div class="zeta-controls">
    <button type="button" data-play>Play</button>
    <label>x up to <select data-range aria-label="Range of x"><option value="50">50</option><option value="100" selected>100</option><option value="1000">1 000</option><option value="10000">10 000</option></select></label>
    <label><input type="checkbox" data-detrend checked> subtract x</label>
    <label class="grow">zeros <input data-k type="range" min="0" max="1000" step="1" value="0" aria-label="Number of zeros in the explicit formula"></label>
  </div>
  <canvas role="img" aria-label="Chebyshev psi staircase and its explicit-formula approximation using a chosen number of zeta zeros"></canvas>
  <p data-readout role="status" aria-live="off"></p>
  <p class="zeta-legend">Horizontal axis: x (linear). Vertical axis: ψ(x), or ψ(x) − x with "subtract x" (dimensionless, linear). Dark staircase: the exact ψ(x) from a sieve. Orange: the explicit formula truncated after the first K conjugate pairs of zeros; with K = 0 it is the smooth main term x − ln 2π − ½ ln(1 − x⁻²). The readout gives the mean absolute gap between the two curves, measured away from the jumps. The truncated sum converges slowly; near a jump it overshoots by a fixed fraction of the step, as a Fourier series does (Gibbs phenomenon).</p>
  <noscript>Enable JavaScript to run the animation.</noscript>
</div>
<script type="module" src="/public/js/riemann-zeta-anim.js"></script>

The zeros behave like frequencies. The first one, $\gamma_1\approx 14.13$, gives the slowest wave in $\ln x$, and higher zeros add finer detail. This is why mathematicians speak of the "music of the primes", and why one false zero off the critical line would change how the primes are spread out. [Download the data script](/public/code/riemann_zeta_anim_data.py) to recompute the curve and the 1 000 zeros with `elliptic`.

## What the library has, and what it lacks

[`elliptic`](https://github.com/moiseevigor/elliptic) covers the elliptic side: $F, E, \Pi$, Jacobi sn/cn/dn (real and complex), theta functions, Weierstrass $\wp, \zeta, \sigma$, Carlson and Bulirsch forms, nome and AGM. With this post it also gets the Riemann side, on NumPy, PyTorch (CPU/CUDA) and JAX:

```python
import elliptic
elliptic.zeta(s)                 # Riemann zeta, real or complex s; zeta(1) = inf
elliptic.riemannXi(s)            # xi(s), entire; real on the critical line
elliptic.riemannSiegelTheta(t)   # theta(t)
elliptic.hardyZ(t)               # Z(t): Euler–Maclaurin below t = 2000, Riemann–Siegel C0..C4 above
```

Its tests check against three kinds of reference:

- **closed forms** from DLMF ch. 25: $\zeta(2n)$ through Bernoulli numbers, $\zeta(-n) = -B_{n+1}/(n+1)$ (exact and correctly rounded up to $n=99$), trivial zeros exactly 0, $\xi(2)=\pi/6$, $\xi(4)=\pi^2/15$, and the Laurent constant $\gamma$ at $s=1$;
- **published digits** from OEIS and Odlyzko's zero tables, each also checked against mpmath so that a typo cannot loosen a test;
- **reference libraries:** mpmath at 40 digits and Arb's rigorous balls via python-flint, on grids of real and complex $s$ evaluated at the exact double inputs, plus Gram points, the count $N(1000)=649$, and Lehmer's pair near $t=7005$.

Still missing for deep work, in order of value:

1. Gram-point sampling and Turing's method for certified zero counts;
2. Hurwitz $\zeta(s,a)$ and Dirichlet $L(s,\chi)$;
3. the modular side of theta: Dedekind $\eta(\tau)$, Eisenstein series, $j(\tau)$, all in the variable $\tau$ rather than $m$;
4. Odlyzko–Schönhage multi-evaluation, and double-double phases, for heights beyond $10^{8}$;
5. a MATLAB/Octave port of the zeta functions.

For certified results, interval or ball arithmetic ([Arb, now part of FLINT](https://flintlib.org)) remains the reference; GPU float64 is for exploration, statistics and plots.

## Glossary

- **$m$, $k$, $k_c$** — parameter, modulus $k=\sqrt m$, complementary modulus $k_c=\sqrt{1-m}$ of an elliptic integral.
- **$K(m)$, $K'(m)$** — complete elliptic integrals of the first kind, $K'(m)=K(1-m)$.
- **Nome $q$** — $q=e^{-\pi K'/K}$; the expansion variable of theta functions.
- **$\vartheta_3(0,q)$** — Jacobi theta function, $\sum_n q^{n^2}$.
- **$\psi(x)$** — $\sum_{n\ge1}e^{-\pi n^2 x}$, the theta series in Riemann's 1859 proof.
- **$\xi(s)$, $\Xi(t)$** — Riemann's completed zeta, $\xi(s)=\tfrac12 s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)$, and $\Xi(t)=\xi(\tfrac12+it)$, real for real $t$.
- **$\theta(t)$** — Riemann–Siegel theta function, the phase $\arg\Gamma(\tfrac14+\tfrac{it}2) - \tfrac t2\ln\pi$.
- **$Z(t)$** — Hardy's function $e^{i\theta(t)}\zeta(\tfrac12+it)$; real, $\lvert Z\rvert = \lvert\zeta\rvert$ on the critical line.
- **$N(T)$, $S(T)$** — number of zeros with $0<\operatorname{Im}\rho<T$, and its oscillating part.
- **Mean spacing** — $2\pi/\ln(t/2\pi)$, the average gap between consecutive zeros at height $t$.
- **$\psi(x)$ (Chebyshev)** — $\sum_{p^k\le x}\ln p$, a staircase jumping by $\ln p$ at each prime power $p^k$; $\psi(x)\sim x$ is the prime number theorem. Not to be confused with the theta series $\psi(x)$ above; context makes clear which is meant.
- **Explicit formula** — $\psi(x)=x-\sum_\rho x^\rho/\rho-\ln 2\pi-\tfrac12\ln(1-x^{-2})$ (von Mangoldt, 1895), the sum taken over zeros $\rho$ in order of $\lvert\operatorname{Im}\rho\rvert$.
- **$K$ (zeros used)** — the number of conjugate pairs $\rho,\bar\rho$ kept in the truncated explicit formula.
- **Lehmer pair** — two consecutive zeros much closer than the mean spacing.
- **Gram point** — $g_n$ with $\theta(g_n)=n\pi$; $Z$ usually alternates sign between them.
- **$\Lambda$** — de Bruijn–Newman constant; RH $\iff \Lambda\le 0$, and $\Lambda \ge 0$ is known.
- **Absolute error** — $\lvert Z_{\text{computed}}(t) - Z_{\text{mpmath}}(t)\rvert$, mpmath at 40–50 significant digits, evaluated at the same double $t$.
- **$C_0,\dots,C_4$** — Riemann–Siegel correction terms, built from derivatives of $\Psi(p)=\cos 2\pi(p^2-p-\tfrac1{16})/\cos 2\pi p$ (Gabcke 1979).
- **M values/s** — millions of function values per second, best of three runs, excluding host–device transfer.

## Reproduce

```bash
git clone https://github.com/moiseevigor/elliptic && cd elliptic/python
PYTHONPATH=. uv run --no-project --with torch --with mpmath --with numpy --with array-api-compat \
  python examples/riemann_zeta_gpu.py cuda --count-to 1e6   # or: cpu --count-to 1e4
PYTHONPATH=. uv run --no-project --with pytest --with mpmath --with numpy --with array-api-compat \
  --with python-flint python -m pytest tests/test_riemann_zeta.py
```

## References

- B. Riemann, *Über die Anzahl der Primzahlen unter einer gegebenen Grösse* (1859).
- C. G. J. Jacobi, *Fundamenta nova theoriae functionum ellipticarum* (1829).
- H. M. Edwards, *Riemann's Zeta Function* (1974) — the history of the Riemann–Siegel formula.
- A. M. Odlyzko, A. Schönhage, *Fast algorithms for multiple evaluations of the Riemann zeta function*, Trans. AMS (1988).
- W. Gabcke, *Neue Herleitung und explizite Restabschätzung der Riemann-Siegel-Formel*, PhD thesis, Göttingen (1979).
- NIST Digital Library of Mathematical Functions, [chapter 25: Zeta and related functions](https://dlmf.nist.gov/25).
- D. Platt, T. Trudgian, *The Riemann hypothesis is true up to $3\cdot10^{12}$*, Bull. LMS (2021).
- B. Rodgers, T. Tao, *The de Bruijn–Newman constant is non-negative*, Forum Math. Pi (2020).
- L. Guth, J. Maynard, *New large value estimates for Dirichlet polynomials* (2024).
- [A decades-long breakthrough in zero-density estimates and primes in short intervals](https://arxiv.org/abs/2607.04632), arXiv:2607.04632 (2026).
