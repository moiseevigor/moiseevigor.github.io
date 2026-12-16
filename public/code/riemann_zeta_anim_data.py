"""Data for the blog animations, computed with the `elliptic` library (pip install elliptic-functions).

    python riemann_zeta_anim_data.py OUTDIR

riemann-zeta-spiral.json  zeta(1/2 + it) for t in [0, 100], step 0.02: [t0, dt, re..., im...]
riemann-zeta-zeros.json   ordinates gamma_k of the first 1000 nontrivial zeros, found as sign
             changes of Hardy's Z(t) on a grid of step 0.01, refined by bisection,
             checked against mpmath.zetazero for k <= 50 and k = 1000.
"""
import json, sys
from pathlib import Path
import numpy as np
import elliptic

out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out.mkdir(parents=True, exist_ok=True)

t = np.round(np.arange(0.0, 100.0 + 1e-9, 0.02), 2)
z = elliptic.zeta(0.5 + 1j * t)
(out / "riemann-zeta-spiral.json").write_text(json.dumps(
    {"t0": 0.0, "dt": 0.02, "re": [round(float(v), 4) for v in z.real], "im": [round(float(v), 4) for v in z.imag]},
    separators=(",", ":")))

grid = np.arange(1.0, 1430.0, 0.01)
Z = elliptic.hardyZ(grid)
i = np.nonzero(np.sign(Z[1:]) != np.sign(Z[:-1]))[0]
lo, hi = grid[i], grid[i + 1]
zlo = elliptic.hardyZ(lo)
for _ in range(45):                                    # bisection to ~1e-16 relative
    mid = 0.5 * (lo + hi)
    zm = elliptic.hardyZ(mid)
    left = np.sign(zm) == np.sign(zlo)
    lo, zlo = np.where(left, mid, lo), np.where(left, zm, zlo)
    hi = np.where(left, hi, mid)
gam = 0.5 * (lo + hi)[:1000]
assert len(gam) == 1000, len(gam)

import mpmath as mp
mp.mp.dps = 30
for k in list(range(1, 51)) + [1000]:
    ref = float(mp.im(mp.zetazero(k)))
    assert abs(gam[k - 1] - ref) < 1e-9, (k, gam[k - 1], ref)
(out / "riemann-zeta-zeros.json").write_text(json.dumps([round(float(g), 9) for g in gam], separators=(",", ":")))
print(f"{len(gam)} zeros, last {gam[-1]:.6f}; spiral {len(t)} points")
