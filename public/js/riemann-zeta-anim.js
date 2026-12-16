// Two animations for "From elliptic integrals to the zeros of zeta".
// Data: /public/data/riemann-zeta/{spiral,zeros}.json, computed with the
// `elliptic` Python library (see /public/code/riemann_zeta_anim_data.py).
const BASE = '/public/data/riemann-zeta/';
const PLASMA = [[13,8,135],[84,2,163],[139,10,165],[185,50,137],[219,92,104],[244,136,73],[254,188,43],[240,249,33]];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const load = name => fetch(BASE + name).then(r => r.json());
let zerosP;
const zeros = () => (zerosP ||= load('riemann-zeta-zeros.json'));

export function plasma(u) {                       // u in [0,1] -> css colour
  const x = Math.min(1, Math.max(0, u)) * (PLASMA.length - 1), i = Math.min(PLASMA.length - 2, Math.floor(x)), f = x - i;
  const c = PLASMA[i].map((v, k) => Math.round(v + (PLASMA[i + 1][k] - v) * f));
  return `rgb(${c})`;
}
function theme() {
  const dark = document.documentElement.dataset.theme === 'dark';
  return dark ? {fg: '#e8e8ef', muted: '#8d8da0', grid: '#33333f', stair: '#e8e8ef', fit: '#ff9e57', dot: '#ffffff'}
              : {fg: '#1a1a1a', muted: '#6b6b78', grid: '#e6e6ec', stair: '#1f2a44', fit: '#d9480f', dot: '#1f2a44'};
}
function sizeCanvas(canvas, ratio) {
  const w = Math.max(260, canvas.getBoundingClientRect().width), h = Math.round(w * ratio);
  const dpr = Math.min(devicePixelRatio || 1, 2);
  canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
  const ctx = canvas.getContext('2d'); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  return [ctx, w, h];
}
function onRedraw(root, draw) {
  new ResizeObserver(() => draw()).observe(root);
  new MutationObserver(() => draw()).observe(document.documentElement, {attributes: true, attributeFilter: ['data-theme']});
}

// ---------------------------------------------------------------- spiral ----
async function mountSpiral(root) {
  const [sp, gam] = await Promise.all([load('riemann-zeta-spiral.json'), zeros()]);
  const n = sp.re.length, T = sp.t0 + sp.dt * (n - 1);
  const canvas = root.querySelector('canvas'), out = root.querySelector('[data-readout]');
  const play = root.querySelector('[data-play]'), scrub = root.querySelector('[data-t]');
  const speed = root.querySelector('[data-speed]'), list = root.querySelector('[data-zeros]');
  scrub.max = T;
  let xmin = Infinity, xmax = -Infinity, ymax = 0;
  for (let i = 0; i < n; i++) { xmin = Math.min(xmin, sp.re[i]); xmax = Math.max(xmax, sp.re[i]); ymax = Math.max(ymax, Math.abs(sp.im[i])); }
  let t = reduced ? 60 : 0, running = !reduced, last = null, flash = [];
  const passed = () => gam.filter(g => g <= t);

  function draw() {
    const C = theme();
    const [ctx, w, h] = sizeCanvas(canvas, 0.72);
    const pad = 18, s = Math.min((w - 2 * pad) / (xmax - xmin), (h - 2 * pad) / (2 * ymax));
    const X = x => pad + (x - xmin) * s + ((w - 2 * pad) - (xmax - xmin) * s) / 2, Y = y => h / 2 - y * s;
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = C.grid; ctx.lineWidth = 1; ctx.beginPath();
    ctx.moveTo(0, Y(0)); ctx.lineTo(w, Y(0)); ctx.moveTo(X(0), 0); ctx.lineTo(X(0), h); ctx.stroke();
    ctx.fillStyle = C.muted; ctx.font = '12px var(--sans, sans-serif)';
    ctx.fillText('Re ζ', w - 34, Y(0) - 6); ctx.fillText('Im ζ', X(0) + 6, 14);
    const k = Math.min(n - 1, Math.floor((t - sp.t0) / sp.dt));
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (let a = 0; a < k; a += 40) {                       // colour by t, in runs of 40 samples
      const b = Math.min(k, a + 40);
      ctx.strokeStyle = plasma(a / (n - 1)); ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(X(sp.re[a]), Y(sp.im[a]));
      for (let i = a + 1; i <= b; i++) ctx.lineTo(X(sp.re[i]), Y(sp.im[i]));
      ctx.stroke();
    }
    const now = performance.now();
    flash = flash.filter(f => now - f < 900);
    for (const f of flash) {                                // ripple when the path crosses 0
      const u = (now - f) / 900;
      ctx.strokeStyle = `rgba(217,72,15,${1 - u})`; ctx.lineWidth = 2; ctx.beginPath();
      ctx.arc(X(0), Y(0), 6 + 28 * u, 0, 2 * Math.PI); ctx.stroke();
    }
    ctx.fillStyle = C.dot; ctx.beginPath(); ctx.arc(X(0), Y(0), 4, 0, 2 * Math.PI); ctx.fill();
    const px = X(sp.re[k]), py = Y(sp.im[k]);
    ctx.fillStyle = plasma(k / (n - 1)); ctx.globalAlpha = .25; ctx.beginPath(); ctx.arc(px, py, 11, 0, 2 * Math.PI); ctx.fill();
    ctx.globalAlpha = 1; ctx.beginPath(); ctx.arc(px, py, 5, 0, 2 * Math.PI); ctx.fill();
    const p = passed();
    out.textContent = `t = ${t.toFixed(2)}    ζ(½ + it) = ${sp.re[k].toFixed(3)} ${sp.im[k] < 0 ? '−' : '+'} ${Math.abs(sp.im[k]).toFixed(3)}i    zeros passed: ${p.length}`;
    list.textContent = p.length ? p.slice(-6).map((g, j) => `γ${p.length - Math.min(6, p.length) + j + 1} = ${g.toFixed(6)}`).join('   ') : 'The first zero is at t = 14.134725…';
    scrub.value = t;
  }
  function frame(ts) {
    if (running) {
      const dt = last === null ? 0 : Math.min(50, ts - last) / 1000;
      const before = t;
      t = Math.min(T, t + dt * 2.5 * Number(speed.value));
      for (const g of gam) if (g > before && g <= t) flash.push(performance.now());
      if (t >= T) { running = false; play.textContent = 'Replay'; }
    }
    last = ts; draw();
    if (running || flash.length) requestAnimationFrame(frame); else last = null;
  }
  play.addEventListener('click', () => {
    if (t >= T) t = 0;
    running = !running; play.textContent = running ? 'Pause' : 'Play';
    if (running) requestAnimationFrame(frame);
  });
  scrub.addEventListener('input', () => { t = Number(scrub.value); running = false; play.textContent = 'Play'; draw(); });
  play.textContent = running ? 'Pause' : 'Play';
  onRedraw(root, draw);
  requestAnimationFrame(frame);
}

// ---------------------------------------------------------------- primes ----
function psiStaircase(N) {                                  // psi(x) = sum_{p^k <= x} log p
  const flags = new Uint8Array(N + 1).fill(1), jumps = [];
  for (let p = 2; p <= N; p++) if (flags[p]) {
    for (let q = p * p; q <= N; q += p) flags[q] = 0;
    for (let q = p; q <= N; q *= p) jumps.push([q, Math.log(p)]);
  }
  jumps.sort((a, b) => a[0] - b[0]);
  return jumps;
}

async function mountPrimes(root) {
  const gam = await zeros();
  const canvas = root.querySelector('canvas'), out = root.querySelector('[data-readout]');
  const play = root.querySelector('[data-play]'), kIn = root.querySelector('[data-k]');
  const range = root.querySelector('[data-range]'), detrend = root.querySelector('[data-detrend]');
  kIn.max = gam.length;
  const jumps = psiStaircase(10000);
  const M = 1400;
  let X = 0, xs, L, rs, base, sum, kDone, K = reduced ? 1000 : 0, running = !reduced, last = null;

  function reset() {
    X = Number(range.value);
    xs = new Float64Array(M); L = new Float64Array(M); rs = new Float64Array(M); base = new Float64Array(M); sum = new Float64Array(M);
    for (let i = 0; i < M; i++) {
      const x = 1.5 + (X - 1.5) * i / (M - 1);
      xs[i] = x; L[i] = Math.log(x); rs[i] = Math.sqrt(x);
      base[i] = x - Math.log(2 * Math.PI) - 0.5 * Math.log(1 - 1 / (x * x));   // x - log 2pi - trivial zeros
    }
    kDone = 0;
  }
  function addZeros(k) {                                    // sum_{rho} x^rho / rho over conjugate pairs
    if (k < kDone) { sum.fill(0); kDone = 0; }
    for (let j = kDone; j < k; j++) {
      const g = gam[j], d = 0.25 + g * g;
      for (let i = 0; i < M; i++) sum[i] += 2 * rs[i] * (0.5 * Math.cos(g * L[i]) + g * Math.sin(g * L[i])) / d;
    }
    kDone = k;
  }
  function draw() {
    const C = theme(), k = Math.round(K);
    if (Number(range.value) !== X) reset();
    addZeros(k);
    const [ctx, w, h] = sizeCanvas(canvas, 0.6);
    const sub = detrend.checked, padL = 44, padB = 26, pad = 10;
    const fx = i => base[i] - sum[i] - (sub ? xs[i] : 0);
    const stair = [];                                        // staircase as polyline
    let y = 0;
    for (const [q, v] of jumps) { if (q > X) break; stair.push([q, y], [q, y + v]); y += v; }
    stair.push([X, y]);
    let ymin = Infinity, ymax = -Infinity;
    const yS = (x, v) => v - (sub ? x : 0);
    for (const [x, v] of stair) { ymin = Math.min(ymin, yS(x, v)); ymax = Math.max(ymax, yS(x, v)); }
    if (sub) { ymin -= 0.3 * (ymax - ymin + 1); ymax += 0.3 * (ymax - ymin + 1); } else { ymin = Math.min(ymin, 0); ymax *= 1.08; }
    const PX = x => padL + (x - 1.5) / (X - 1.5) * (w - padL - pad), PY = v => h - padB - (v - ymin) / (ymax - ymin) * (h - padB - pad);
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = C.grid; ctx.fillStyle = C.muted; ctx.font = '11px var(--sans, sans-serif)'; ctx.lineWidth = 1;
    for (let j = 0; j <= 4; j++) {
      const v = ymin + (ymax - ymin) * j / 4, xv = 1.5 + (X - 1.5) * j / 4;
      ctx.beginPath(); ctx.moveTo(padL, PY(v)); ctx.lineTo(w - pad, PY(v)); ctx.stroke();
      ctx.fillText(v.toFixed(Math.abs(ymax - ymin) < 20 ? 1 : 0), 2, PY(v) + 4);
      ctx.textAlign = j === 0 ? 'left' : j === 4 ? 'right' : 'center';
      ctx.fillText(Math.round(xv).toLocaleString(), PX(xv), h - 8);
      ctx.textAlign = 'left';
    }
    ctx.fillText(sub ? 'ψ(x) − x' : 'ψ(x)', padL + 4, pad + 12);
    ctx.fillText('x', w - pad - 10, h - padB - 6);
    ctx.save(); ctx.beginPath(); ctx.rect(padL, pad, w - padL - pad, h - padB - pad); ctx.clip();
    ctx.strokeStyle = C.stair; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(PX(1.5), PY(yS(1.5, 0)));
    for (const [x, v] of stair) ctx.lineTo(PX(x), PY(yS(x, v)));
    ctx.stroke();
    ctx.strokeStyle = k ? C.fit : C.muted; ctx.lineWidth = 1.8; ctx.globalAlpha = .9; ctx.beginPath();
    for (let i = 0; i < M; i++) (i ? ctx.lineTo : ctx.moveTo).call(ctx, PX(xs[i]), PY(fx(i)));
    ctx.stroke(); ctx.globalAlpha = 1; ctx.restore();
    let err = 0, cnt = 0;                                   // mean |error| away from the jumps
    for (let i = 0; i < M; i += 7) {
      let s = 0; for (const [q, v] of jumps) { if (q > xs[i]) break; s += v; }
      if (jumps.every(([q]) => Math.abs(q - xs[i]) > 0.02 * X / 100 + 0.3)) { err += Math.abs(s - base[i] + sum[i]); cnt++; }
    }
    out.textContent = `zeros used: ${k}${k ? ` (up to γ = ${gam[k - 1].toFixed(2)})` : ''}    mean |ψ − approximation| = ${(err / Math.max(cnt, 1)).toFixed(2)}`;
    kIn.value = k;
  }
  function frame(ts) {
    if (running) {
      const dt = last === null ? 0 : Math.min(50, ts - last) / 1000;
      K = Math.min(gam.length, K + dt * (6 + 0.5 * K));      // slow at first, then faster
      if (K >= gam.length) { running = false; play.textContent = 'Replay'; }
    }
    last = ts; draw();
    if (running) requestAnimationFrame(frame); else last = null;
  }
  play.addEventListener('click', () => {
    if (K >= gam.length) K = 0;
    running = !running; play.textContent = running ? 'Pause' : 'Play';
    if (running) requestAnimationFrame(frame);
  });
  kIn.addEventListener('input', () => { K = Number(kIn.value); running = false; play.textContent = 'Play'; draw(); });
  range.addEventListener('change', draw); detrend.addEventListener('change', draw);
  play.textContent = running ? 'Pause' : 'Play';
  reset(); onRedraw(root, draw);
  requestAnimationFrame(frame);
}

document.querySelectorAll('[data-zeta-spiral]').forEach(mountSpiral);
document.querySelectorAll('[data-zeta-primes]').forEach(mountPrimes);
