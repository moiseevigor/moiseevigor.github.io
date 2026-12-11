(() => {
  const view = document.querySelector('#reader-view');
  const home = document.querySelector('#reader-home');
  const cache = new Map();
  const base = '/public/research/se2/reader/';
  const ref = '/projects/proof-atlas/se2-proof-reference/';
  let version = 0;
  function node(tag, value) {
    const n = document.createElement(tag);
    if (value !== undefined) n.textContent = value;
    return n;
  }
  function link(label, href) {
    const a = node('a', label);
    a.href = href;
    return a;
  }
  function panel(label, ...children) {
    const details = node('details');
    details.append(node('summary', label), ...children);
    return details;
  }
  function listView(items, label) {
    const section = node('section');
    const list = node('ul');
    const controls = node('div');
    let query = '', start = 0;
    function render() {
      const match = items.filter(([id,text]) => (text+' '+id).toLowerCase().includes(query));
      const shown = match.slice(start,start+7);
      list.replaceChildren(...shown.map(([id,text]) => {
        const li = node('li');
        li.append(link(text, '#'+encodeURIComponent(id)));
        return li;
      }));
      controls.replaceChildren();
      if (!match.length) controls.append(node('p','No matches.'));
      if (match.length <= 7) return;
      const button = (text,offset,disabled) => {
        const b = node('button',text);
        b.disabled = disabled;
        b.onclick = () => {start += offset; render(); controls.querySelector('button:not(:disabled)')?.focus();};
        return b;
      };
      controls.append(button('Previous',-7,start===0),button('Next',7,start+7>=match.length),
        node('span',(start+1)+'–'+(start+shown.length)+' of '+match.length));
    }
    section.append(node('h2',label));
    if (items.length>7) {
      const input = node('input');
      input.type='search'; input.placeholder='Filter by name'; input.setAttribute('aria-label','Filter '+label.toLowerCase());
      input.oninput=()=>{query=input.value.trim().toLowerCase();start=0;render();};
      section.append(input);
    }
    section.append(list,controls);render();return section;
  }
  function display(r,key) {
    const nav = node('nav');nav.setAttribute('aria-label','Proof navigation');
    nav.append(link('All papers','#statement-inventory'));
    if(r.parent) {
      const names = {'se2-conjugate-times':'Conjugate times','se2-conjugate-locus':'The conjugate locus','se2-geodesic-counts':'Geodesic counts'};
      nav.append(' / ',link(names[r.article],'#'+r.parent));
    }
    const heading=node('h1',r.title);heading.tabIndex=-1;
    view.replaceChildren(nav,heading);
    if (key==='ray_cut_signed_cosines') {
      view.append(node('p','Squaring a cosine loses its sign. At a nonzero moving cut, the sideways displacement gives the difference between the two cosines. That fixes both signs.'));
      const argument = panel('How the calculation works',
        node('p','Call the signed cosine coordinates f and g. At a nonzero moving cut their difference d = f − g is nonzero. Factor the difference of their known squares to find their sum.'),
        node('p','f + g = (f² − g²) / d'),
        node('p','Adding d to this sum and dividing by two gives f. Subtracting d and dividing by two gives g.'));
      view.append(node('p','This step applies when the radius is greater than two and the initial angle is taken in its principal range.'), argument);
    } else if(r.scope) view.append(node('p',r.scope));
    for(const [target,caption] of r.related || []) {
      const paragraph=node('p');
      paragraph.append(link(caption,'#'+encodeURIComponent(target)));
      view.append(paragraph);
    }
    if(r.article) {
      const a=node('p');
      a.append(link(key==='ray_cut_signed_cosines'?'See where the signs enter the geodesic count':'Read the article',r.read || '/articles/'+r.article+'/'));
      view.append(a);
    }
    const evidence = r.kind==='proof' ? panel('Manuscript and Lean evidence') : view;

    if(r.items?.length) {
      const label = r.kind==='paper'?'Manuscript statements':r.kind==='proof'?'Related manuscript passages':'Proof steps';
      const items = listView(r.items,label);
      if(r.kind==='proof') {
        items.querySelector('h2').remove();
        evidence.append(node('h2',label),items);
      } else view.append(items);
    }
    if(r.passages?.length) view.append(panel('Equations and remarks',listView(r.passages,'Linked passages')));
    if(r.proofs?.length) view.append(panel('Browse all proof steps',listView(r.proofs,'Proof steps')));
    if(r.raw) {
      const editionPath = '/public/research/se2/editions/'+encodeURIComponent(r.edition)+'/'+encodeURIComponent(r.source);
      const citation = r.source+(r.end?', lines '+r.line+'–'+r.end:', line '+r.line);
      evidence.append(panel('Manuscript text',node('p',citation),node('pre',r.raw),
        link('Download this manuscript edition (TeX)',editionPath),
        node('p','Manuscript edition (SHA-256)'),node('code',r.edition)));
    }
    if(r.term) evidence.append(panel('Lean proof details',node('p','Declaration'),node('code',r.term),node('p','Dependency at the recorded location'),node('code',r.dep),node('p','Path in the compiled proof'),node('pre',r.path)));
    if(evidence!==view) view.append(evidence);
    document.title=r.title+' · SE(2) proof reader';
    heading.focus({preventScroll:true});
  }
  async function route() {
    const request=++version;
    let key;
    try {key=decodeURIComponent(location.hash.slice(1));} catch { key=location.hash.slice(1); }
    const root=!key||key==='statement-inventory';
    home.hidden=!root;view.hidden=root;
    window.scrollTo(0,0);
    if(root){document.title='SE(2) proof reader';return;}
    view.replaceChildren(node('p','Loading proof record…'));
    let bucket=0;
    for(const byte of new TextEncoder().encode(key)) bucket=(bucket+byte)%32;
    try {
      if(!cache.has(bucket)){
        const res=await fetch(base+'se2-reader-page-'+bucket+'.json');
        if(!res.ok) throw Error('Fetch failed');
        cache.set(bucket,await res.json());
      }
      if(request!==version) return;
      const r=cache.get(bucket)[key];
      if(!r) throw Error('Unknown link');
      if(r.kind==='alias'){location.replace('#'+encodeURIComponent(r.to));return;}
      display(r,key);
    } catch {
      if(request!==version) return;
      view.replaceChildren(node('h1','Proof record unavailable'),link('All papers','#statement-inventory'),node('p'),link('Open this link in the technical reference',ref+'#'+encodeURIComponent(key)));
    }
  }
  window.addEventListener('hashchange',route);
  route();
})();
