(() => {
  'use strict';
  const root = document.querySelector('.sf-normal');
  if (!root) return;
  const $ = sel => root.querySelector(sel);
  const slider = $('#sfn-height');
  const presets = $('.sfn-presets');
  let mode = 'cusp', a = -1, b = 0, selected = 'interior';
  const abs = Math.abs, eps = 1e-11;
  const turningHeight = a => a < 0 ? 2 * (-a / 3) ** 1.5 : 0;
  const set = {
    fold: [
      ['absent', 'No source', 0, -.55],
      ['edge', 'At the fold', 0, 0],
      ['interior', 'Two sources', 0, .55]
    ],
    cusp: [
      ['interior', 'Inside: three', -1, 0],
      ['edge', 'On a fold edge', -1, turningHeight(-1)],
      ['outside', 'Outside: one', -1, .7],
      ['tip', 'At the cusp tip', 0, 0]
    ]
  };
  const n = x => Math.abs(x) < .0005 ? '0.000' : x.toFixed(3).replace('-', '−');
  const output = (a, s) => mode === 'fold' ? s * s : s ** 3 + a * s;
  function realRoots() {
    if (mode === 'fold') return b < -eps ? [] : abs(b) <= eps ? [0] : [-Math.sqrt(b), Math.sqrt(b)];
    const c = Math.sqrt(Math.max(0, -a / 3));
    const edges = a < 0 ? [-2, -c, c, 2] : [-2, 2];
    const g = s => output(a, s) - b;
    const roots = [];
    function add(s) {
      if (!roots.some(x => abs(x - s) < 1e-8)) roots.push(s);
    }
    for (let i = 1; i < edges.length; i++) {
      let lo = edges[i - 1], hi = edges[i], flo = g(lo), fhi = g(hi);
      if (abs(flo) <= eps) add(lo);
      if (abs(fhi) <= eps) add(hi);
      if (abs(flo) <= eps || abs(fhi) <= eps || flo * fhi >= 0) continue;
      for (let j = 0; j < 56; j++) {
        const mid = (lo + hi) / 2, fm = g(mid);
        if (fm === 0) { lo = hi = mid; break; }
        if (flo * fm < 0) hi = mid;
        else { lo = mid; flo = fm; }
      }
      add((lo + hi) / 2);
    }
    return roots.sort((a, b) => a - b);
  }
  const left=44, top=13, width=302, height=198, X=1.6, Y=1.35;
  const xx = x => left + width * (x + X) / (2 * X);
  const yy = y => top + height * (Y - y) / (2 * Y);
  const poly = pairs => pairs.map(([x, y]) => xx(x).toFixed(2) + ',' + yy(y).toFixed(2)).join(' ');
  const line = (x1,y1,x2,y2,stroke,w=1,dash='') => `<line x1="${xx(x1)}" y1="${yy(y1)}" x2="${xx(x2)}" y2="${yy(y2)}" stroke="${stroke}" stroke-width="${w}" ${dash ? `stroke-dasharray="${dash}"` : ''}/>`;
  const dot = (x, y, color, size=5) => `<circle cx="${xx(x)}" cy="${yy(y)}" r="${size}" fill="${color}" stroke="white" stroke-width="1.1"/>`;
  const label = (x, y, v, align='middle') => `<text x="${x}" y="${y}" text-anchor="${align}">${v}</text>`;
  const curve='var(--sfn-curve)', target='var(--sfn-tie)', source='var(--sfn-source)', grid='var(--sfn-grid)';
  const ticks = [-1,-.5,0,.5,1];
  function axes(xaxis, yaxis) {
    return `<rect x="${left}" y="${top}" width="${width}" height="${height}" fill="none" stroke="${grid}"/>`
      + ticks.map(v => line(v,-Y,v,Y,grid) + line(-X,v,X,v,grid) + label(xx(v),top+height+17,v) + label(left-7,yy(v)+4,v,'end')).join('')
      + label(left+width/2,249,xaxis) + `<text transform="translate(11 ${top+height/2}) rotate(-90)" text-anchor="middle">${yaxis}</text>`;
  }
  function clip(id, html) {
    return `<defs><clipPath id="${id}"><rect x="${left}" y="${top}" width="${width}" height="${height}"/></clipPath></defs><g clip-path="url(#${id})">${html}</g>`;
  }
  function draw(roots) {
    const points = Array.from({length:181}, (_,i) => {const s=-X+2*X*i/180;return [s,output(a,s)];});
    let graph = `<polyline points="${poly(points)}" fill="none" stroke="${curve}" stroke-width="2.5"/>`
      + line(-X,b,X,b,target,1.8,'6 4')
      + roots.map(s => dot(s,b,source)).join('');
    $('[data-sfn-graph]').innerHTML = axes('Input s', mode === 'fold' ? 'Height f(s)' : 'Height fₐ(s)') + clip('sfn-left-window',graph);
    let backdrop;
    if (mode === 'fold') {
      backdrop = `<polygon points="${poly([[-X,0],[X,0],[X,Y],[-X,Y]])}" fill="${curve}" opacity=".13"/>`
        + line(-X,0,X,0,curve,2.4);
    } else {
      const topArc = Array.from({length:101},(_,i) => {const p=-X+X*i/100;return [p,turningHeight(p)];});
      const bottomArc = topArc.map(([p,q]) => [p,-q]);
      backdrop = `<polygon points="${poly([...topArc,...bottomArc.slice().reverse()])}" fill="${curve}" opacity=".13"/>`
        + [topArc,bottomArc].map(p=>`<polyline points="${poly(p)}" fill="none" stroke="${curve}" stroke-width="2.4"/>`).join('');
    }
    const panel = backdrop + line(a,-Y,a,Y,target,1.1,'4 4') + dot(a,b,target,6);
    $('[data-sfn-target]').innerHTML = axes(mode === 'fold' ? 'Other target coordinate' : 'Shape setting a','Target height b') + clip('sfn-right-window',panel);
  }
  function mathTokens(node, tokens) {
    node.replaceChildren(...tokens.map(([name, value]) => {
      const part = document.createElementNS('http://www.w3.org/1998/Math/MathML', name);
      part.textContent = value;
      return part;
    }));
  }
  function render() {
    const roots = realRoots();
    const count = roots.length;
    const atEdge = mode === 'fold' ? abs(b) <= eps : a < 0 && abs(abs(b) - turningHeight(a)) <= eps;
    const tip = mode === 'cusp' && a === 0 && abs(b) <= eps;
    const label = tip ? 'At the cusp tip, all three inputs merge.' : atEdge ? 'On the blue boundary, two inputs merge.' : mode === 'cusp' ? (count===3 ? 'Inside the blue boundary.' : 'Outside the three-input region.') : (count===2 ? 'Above the fold boundary.' : 'Below the fold boundary.');
    $('[data-sfn-height]').textContent = n(b);
    slider.setAttribute('aria-valuetext', n(b));
    $('[data-sfn-count]').textContent = count + (count===1 ? ' distinct input' : ' distinct inputs');
    $('[data-sfn-context]').textContent = label;
    const fold = mode === 'fold';
    $('[data-sfn-fold]').toggleAttribute('hidden', !fold);
    $('[data-sfn-cusp]').toggleAttribute('hidden', fold);
    const guide = $('[data-sfn-formula-guide]');
    guide.hidden = fold;
    mathTokens($('[data-sfn-values]'), [
      ...(fold ? [] : [['mi','a'],['mo','='],['mn',n(a)],['mo',',']]),
      ['mi','b'],['mo','='],['mn',n(b)]
    ]);
    const values = $('[data-sfn-roots]');
    values.toggleAttribute('hidden', !count);
    mathTokens(values, [['mi','s'],['mo','∈'],['mo','{'],
      ...roots.flatMap((s, i) => [...(i ? [['mo',',']] : []), ['mn',n(s)]]),
      ['mo','}']]);
    root.querySelectorAll('[data-sfn-preset]').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.sfnPreset===selected)));
    draw(roots);
  }
  function select(key) {
    const row = set[mode].find(p=>p[0]===key);
    [selected,,a,b] = row;
    slider.value = String(b);
    render();
  }
  function buildPresets() {
    presets.replaceChildren(...set[mode].map(([key,title]) => {
      const item = document.createElement('button');
      item.type='button';
      item.dataset.sfnPreset=key;
      item.textContent=title;
      item.addEventListener('click',()=>select(key));
      return item;
    }));
  }
  root.querySelectorAll('[data-sfn-mode]').forEach(button => button.addEventListener('click', () => {
    if (button.dataset.sfnMode === mode) return;
    mode = button.dataset.sfnMode;
    root.querySelectorAll('[data-sfn-mode]').forEach(x => x.setAttribute('aria-pressed',String(mode===x.dataset.sfnMode)));
    buildPresets();
    select('interior');
  }));
  slider.addEventListener('input', () => { b = Number(slider.value); selected = ''; render(); });
  buildPresets();
  select('interior');
})();
