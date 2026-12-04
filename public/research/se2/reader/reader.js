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
      view.append(node('p','Squaring the starting and ending cosines loses their signs. The sideways displacement supplies one more piece of information: the difference of the two cosines. At a nonzero moving cut, that difference picks out one signed pair.'));
      view.append(panel('Exact hypotheses and conclusion',node('p',r.scope)));
    } else if(r.scope) view.append(node('p',r.scope));
    if(r.article) {
      const a=node('p');
      a.append(link(key==='ray_cut_signed_cosines'?'Read the endpoint argument in the article':'Read the article',r.read || '/articles/'+r.article+'/'));
      view.append(a);
    }
    if(r.items?.length) view.append(listView(r.items,r.kind==='paper'?'Manuscript statements':r.kind==='proof'?'Manuscript links':'Proof steps'));
    if(r.passages?.length) view.append(panel('Equations and remarks',listView(r.passages,'Linked passages')));
    if(r.proofs?.length) view.append(panel('Browse all proof steps',listView(r.proofs,'Proof steps')));
    if(r.raw) view.append(panel('Manuscript text',node('p',r.source+(r.end?', lines '+r.line+'–'+r.end:', line '+r.line)),node('pre',r.raw)));
    if(r.term) view.append(panel('Lean proof details',node('p','Declaration'),node('code',r.term),node('p','Dependency at the recorded location'),node('code',r.dep),node('p','Path in the compiled proof'),node('pre',r.path)));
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
