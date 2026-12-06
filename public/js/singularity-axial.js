(() => {
  "use strict";
  const root = document.getElementById("axial-meridian-app");
  if (!root) return;
  const get = selector => root.querySelector(selector);
  const time = get("#axial-time");
  const roll = get("#axial-roll");
  const paths = get("[data-ax-paths]");
  const chart = get("[data-ax-det]");
  const buttons = Array.from(root.querySelectorAll("[data-ax-event]"));
  const pi = Math.PI;
  const c = 0.4;
  const w0 = Math.sqrt(1 - c * c);
  const w = a => Math.sqrt(1 - (c * Math.cos(a)) ** 2);
  const n = 1800;
  const h = 3 * pi / n;
  const numbers = (a, x, t, s) => ({
    a, x, t, s,
    radius: c * Math.sin(a) ** 2 / (w(a) + w0),
    det: Math.sin(a) * s / w0,
  });
  const grid = [numbers(0, 0, 0, 0)];
  const xRate = a => c * Math.cos(a) ** 2 / w(a);
  const timeRate = a => 1 / w(a);
  const sRate = a => (c * Math.sin(a)) ** 2 / (w(a) * (w(a) + w0) ** 2);
  const simpson = (rate, a, b) => (b - a) * (rate(a) + 4 * rate((a + b) / 2) + rate(b)) / 6;
  const advance = (p, a) => numbers(a, p.x + simpson(xRate, p.a, a),
    p.t + simpson(timeRate, p.a, a), p.s + simpson(sRate, p.a, a));
  for (let i = 1; i <= n; i++) grid.push(advance(grid[i - 1], i * h));
  const cusp = grid[300], first = grid[600], second = grid[1200], third = grid[1800];
  const tieAngle = 1.6666165976834195;
  const tie = advance(grid[Math.floor(tieAngle / h)], tieAngle);
  const eventStates = { cusp, tie, first, second, third };

  // The opposite-arrow branch is drawn only at the independently checked tie.
  const Q = [0.836905012319484, 0.839092386369263];
  const opposite = [{ x: 0, radius: 0 }];
  const targetAngle = tieAngle - pi;
  for (let i = 1; i <= 192; i++) {
    const lo = -targetAngle * (i - 1) / 192, hi = -targetAngle * i / 192;
    const speed = a => Q[0] * Math.cos(a) - Q[1] * Math.sin(a);
    const ratio = a => speed(a) / Math.sqrt(1 - speed(a) ** 2);
    const p = opposite[i - 1];
    opposite.push({
      x: p.x + simpson(a => ratio(a) * Math.cos(a), lo, hi),
      radius: p.radius - simpson(a => ratio(a) * Math.sin(a), lo, hi),
    });
  }
  const stateAt = t => {
    let lo = 0, hi = n;
    while (hi - lo > 1) {
      const m = (lo + hi) >> 1;
      if (grid[m].t <= t) lo = m; else hi = m;
    }
    // Interpolate angle from the time table, then advance both quadratures.
    const p = grid[lo], q = grid[hi];
    return advance(p, p.a + (q.a - p.a) * (t - p.t) / (q.t - p.t));
  };
  const b = "var(--accent)", o = "var(--accent-warm)", muted = "var(--text-muted)";
  const f2 = x => x.toFixed(2);
  const path = (points, color, width, extra = "") => '<path d="' +
    points.map(([x, y], i) => (i ? "L" : "M") + f2(x) + "," + f2(y)).join(" ") +
    '" fill="none" stroke="' + color + '" stroke-width="' + width + '" stroke-linecap="round" stroke-linejoin="round" ' + extra + "/>";
  const dot = ([x, y], color, r) => '<circle cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + r + '" fill="' + color + '"/>';
  const project = (p, phi) => [35 + 137 * p.x + 55 * p.radius * Math.sin(phi), 88 - 205 * p.radius * Math.cos(phi)];
  function arrow(p, unitAngle, phi, color) {
    const [x, y] = project(p, phi);
    let vx = 137 * Math.cos(unitAngle) + 55 * Math.sin(unitAngle) * Math.sin(phi);
    let vy = -205 * Math.sin(unitAngle) * Math.cos(phi);
    const length = Math.hypot(vx, vy);
    if (length < 1e-6) return dot([x, y], color, 3.2);
    vx /= length; vy /= length;
    const end = [x + 25 * vx, y + 25 * vy];
    return path([[x, y], end], color, 2.1) +
      path([[end[0] - 6 * vx + 3.5 * vy, end[1] - 6 * vy - 3.5 * vx], end,
        [end[0] - 6 * vx - 3.5 * vy, end[1] - 6 * vy + 3.5 * vx]], color, 2.1);
  }
  function drawRoutes(s, phi, isTie) {
    const selected = grid.filter((p, i) => p.t < s.t && i % 8 === 0);
    selected.push(s);
    let svg = path([[18, 88], [334, 88]], muted, 1, 'opacity=".48" stroke-dasharray="4 4"') +
      '<text x="342" y="106" text-anchor="end">start axis</text>';
    for (let j = 0; j < 8; j++) {
      svg += path(selected.map(p => project(p, 2 * pi * j / 8)), b, 1.1, 'opacity=".26"');
    }
    if (s.radius > 1e-5) {
      svg += path(Array.from({ length: 49 }, (_, k) => project(s, 2 * pi * k / 48)),
        muted, 1, 'opacity=".65" stroke-dasharray="2 3"');
    }
    const before = selected.filter(p => p.t <= first.t);
    if (s.t > first.t) before.push(first);
    svg += path(before.map(p => project(p, phi)), b, 2.5);
    if (s.t > first.t) {
      svg += path([first, ...selected.filter(p => p.t > first.t)].map(p => project(p, phi)), b,
        2.5, 'stroke-dasharray="6 4"');
    }
    if (isTie) {
      svg += path(opposite.map(p => project(p, phi)), o, 2.5) + arrow(s, s.a - pi, phi, o);
    }
    svg += dot(project(grid[0], phi), muted, 3) + arrow(s, s.a, phi, b) + dot(project(s, phi), b, 3.8);
    paths.innerHTML = svg;
  }
  const peak = Math.max(...grid.map(p => Math.abs(p.det))) * 1.18;
  const xx = t => 32 + 286 * t / third.t;
  const yy = value => 78 - 58 * value / peak;
  const curve = path(grid.filter((_, i) => i % 6 === 0).map(p => [xx(p.t), yy(p.det)]), b, 2);
  const stationaryChart = '<rect x="' + f2(xx(first.t)) + '" y="13" width="' +
    f2(xx(third.t) - xx(first.t)) + '" height="130" fill="' + b + '" opacity=".06"/>' +
    path([[32, 78], [318, 78]], muted, 1, 'opacity=".6"') +
    '<text x="26" y="82" text-anchor="end">0</text><text x="322" y="172" text-anchor="end">Hamiltonian time</text>' +
    [first, second, third].map(p => path([[xx(p.t), 14], [xx(p.t), 145]], muted, 1, 'opacity=".56" stroke-dasharray="3 4"') +
      '<text x="' + f2(xx(p.t)) + '" y="155" text-anchor="middle">' + f2(p.t) + "</text>").join("") + curve;
  function render(s) {
    const event = Object.keys(eventStates).find(k => Math.abs(eventStates[k].t - s.t) < 1e-9);
    const phase = Number(roll.value);
    get("#axial-time-value").value = s.t.toFixed(3);
    get("#axial-roll-value").value = phase + "°";
    time.setAttribute("aria-valuetext", s.t.toFixed(3) + " Hamiltonian time units");
    buttons.forEach(el => el.setAttribute("aria-pressed", String(el.dataset.axEvent === event)));
    const summaries = {
      cusp: "The spatial velocity vanishes, but the endpoint map still has full rank. Different turning planes end at different positions.",
      tie: "Two shortest routes reach the same point with opposite arrows. For a line target, either route is accepted. Neither endpoint derivative loses rank here.",
      first: "First half-turn. The blue and faint meridians all reach the same pose and are shortest to that arrow. The spatial map loses one rank; the planar map stays regular.",
      second: "Second half-turn. The extremals meet again and spatial rank drops by one. These routes are past their cut and are not shortest.",
      third: "Third half-turn. The same transverse rank loss recurs, still beyond the cut.",
    };
    get("[data-ax-status]").textContent = summaries[event] || (s.t === 0 ? "Start: all meridians leave the same position and heading."
      : s.t < first.t ? "The spatial endpoint map has full rank. Rotate the blue path to see its arrival move."
        : "The spatial endpoint map has full rank at this instant. The dashed continuation is not shortest.");
    drawRoutes(s, phase * pi / 180, event === "tie");
    const x = xx(s.t);
    chart.innerHTML = stationaryChart + path([[x, 13], [x, 143]], o, 1.4) + dot([x, yy(s.det)], o, 4);
  }
  time.max = third.t;
  let state = first;
  function jump(p) { state = p; time.value = p.t; render(p); }
  buttons.forEach(el => el.addEventListener("click", () => jump(eventStates[el.dataset.axEvent])));
  time.addEventListener("input", () => { state = stateAt(Number(time.value)); render(state); });
  // Keep the native accessible slider, but provide predictable keyboard steps for step=any.
  time.addEventListener("keydown", event => {
    const d = { ArrowLeft: -0.02, ArrowDown: -0.02, ArrowRight: 0.02, ArrowUp: 0.02, PageUp: 0.4, PageDown: -0.4 };
    if (event.key === "Home" || event.key === "End" || Object.hasOwn(d, event.key)) {
      event.preventDefault();
      const t = event.key === "Home" ? 0 : event.key === "End" ? third.t :
        Math.min(third.t, Math.max(0, state.t + d[event.key]));
      jump(stateAt(t));
    }
  });
  roll.addEventListener("input", () => render(state));
  jump(first);
  get("[data-ax-ui]").hidden = false;
  get("[data-ax-fallback]").hidden = true;
})();
