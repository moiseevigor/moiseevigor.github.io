"""Square thumbnail (python riemann_zeta_thumb.py thumb.png, after riemann_zeta_anim_data.py data): zeta(1/2+it) for 0 <= t <= 60, colored by t (plasma), zeros meet at the origin."""
import json, sys
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
d = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "data/riemann-zeta-spiral.json")); g = json.load(open("data/riemann-zeta-zeros.json"))
re, im = np.array(d["re"]), np.array(d["im"]); t = d["t0"] + d["dt"] * np.arange(len(re))
k = t <= 60
pts = np.c_[re[k], im[k]][:, None, :]
seg = np.concatenate([pts[:-1], pts[1:]], 1)
fig = plt.figure(figsize=(6, 6), dpi=200); ax = fig.add_axes([0, 0, 1, 1])
for w, a in [(9, .06), (5, .12), (2.2, 1)]:                        # soft glow + core line
    lc = LineCollection(seg, cmap="plasma", linewidths=w, alpha=a, capstyle="round")
    lc.set_array(t[k][:-1] / 60 * .9); ax.add_collection(lc)
ax.scatter([0], [0], s=160, color="#1f2a44", zorder=5)
ax.scatter([0], [0], s=900, facecolor="none", edgecolor="#1f2a44", lw=1.2, alpha=.35, zorder=5)
ax.set_xlim(-2.1, 3.9); ax.set_ylim(-3, 3); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(sys.argv[1], transparent=True)
