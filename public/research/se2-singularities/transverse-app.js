(() => {
  'use strict';
  const k=.90890855754854, px=-1, py=-Math.sqrt(1-k*k)/k, T=8.438487857570586;
  const N=4096, stride=4, dt=T/N;
  function motion(v) {
    const [a,w,x,y,zp,bp,dp,ze,be,de]=v;
    const c=Math.cos(a),s=Math.sin(a),u=px*c+py*s,q=u*u-w*w;
    return [w,-u*(-px*s+py*c),u*c,u*s,u*bp,dp,q*bp-u,u*be,de,q*be];
  }
  let v=[0,0,0,0,0,0,0,0,0,1], samples=[v];
  for(let i=1;i<=N;i++) {
    const a=motion(v), b=motion(v.map((x,j)=>x+dt*a[j]/2));
    const c=motion(v.map((x,j)=>x+dt*b[j]/2)), d=motion(v.map((x,j)=>x+dt*c[j]));
    v=v.map((x,j)=>x+dt*(a[j]+2*b[j]+2*c[j]+d[j])/6);
    if(i%stride===0) samples.push(v);
  }
  const last=samples.length-1, fullDet=v[4]*v[8]-v[7]*v[5];
  if(Math.abs(fullDet-17.80201933059)>1e-8) return;
  const speed=a=>px*Math.cos(a)+py*Math.sin(a);
  const crossing=samples.findIndex(row=>speed(row[0])>0);
  const frac=-speed(samples[crossing-1][0])/(speed(samples[crossing][0])-speed(samples[crossing-1][0]));
  const cusp=crossing-1+frac, cuspStep=Math.round(cusp);
  const cuspRow=samples[crossing-1].map((x,j)=>x+frac*(samples[crossing][j]-x));
  const f=(n,d=5)=>Math.abs(n)<.5*10**(-d)?'0':n.toFixed(d).replace(/^-/, '−');
  const pt=(x,y)=>x.toFixed(2)+','+y.toFixed(2);
  const line=(x,y,X,Y,cls)=>'<line x1="'+x+'" y1="'+y+'" x2="'+X+'" y2="'+Y+'" class="'+cls+'"/>';
  const label=(x,y,s,anchor='start')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+s+'</text>';
  const circle=(x,y,r,fill,id='')=>'<circle '+(id?'data-h="'+id+'" ':'')+'cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" stroke="var(--sft-surface)" stroke-width="1.5"/>';
  const path=(points,cls)=>'<path d="M'+points.join('L')+'" class="'+cls+'"/>';
  const extent=j=>[Math.min(...samples.map(v=>v[j])),Math.max(...samples.map(v=>v[j]))];
  const [xa,xb]=extent(2),[ya,yb]=extent(3), xmid=(xa+xb)/2,ymid=(ya+yb)/2;
  const scale=Math.min(272/(xb-xa+.5),152/(yb-ya+.5));
  const pxMap=x=>193+scale*(x-xmid),pyMap=y=>104-scale*(y-ymid);
  const sourcePts=samples.map(v=>pt(pxMap(v[2]),pyMap(v[3])));
  const stepT=index=>44+299*index/last;
  const plotDefs=[
    {lo:25,hi:88,cols:[4,7],title:'Position response z'},
    {lo:122,hi:185,cols:[5,8],title:'Heading response b'}
  ].map(p=>{
    const es=p.cols.map(extent), ranges=es.flat();
    const mn=Math.min(...ranges),mx=Math.max(...ranges);
    const scale=(p.hi-p.lo)/(mx-mn+.55);
    return {...p,mn,mx,y:x=>(p.lo+p.hi)/2-scale*(x-(mx+mn)/2)};
  });
  const title='<title>Computed critical rotating shot projected to its turning plane</title>';
  let base=title+'<rect x="38" y="12" width="306" height="184" rx="8" fill="var(--sft-paper)"/>';
  for(let x=Math.ceil(xmid-148/scale);x<=Math.floor(xmid+149/scale);x++){
    const X=pxMap(x);
    base+=line(X,13,X,196,'sft-grid')+label(X,212,x,'middle');
  }
  for(let y=Math.ceil(ymid-88/scale);y<=Math.floor(ymid+89/scale);y++){
    const Y=pyMap(y);
    base+=line(39,Y,345,Y,'sft-grid')+label(32,Y+4,y,'end');
  }
  base+=label(349,212,'x')+label(20,19,'y');
  base+=path(sourcePts,'sft-base')+'<path data-h="trace" class="sft-active"/>';
  base+=circle(pxMap(0),pyMap(0),3.7,'var(--sft-note)')+circle(pxMap(cuspRow[2]),pyMap(cuspRow[3]),4.1,'var(--sft-orange)');
  base+='<path data-h="arrow" fill="none" stroke="var(--sft-blue)" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>'+circle(0,0,4.8,'var(--sft-blue)','shot');
  let right='<title>Four entries of the transverse Jacobi block as functions of time</title>';
  for(const [i,p] of plotDefs.entries()){
    right+=label(44,p.lo-9,p.title);
    for(let j=0;j<=4;j++){const X=stepT(j*last/4);right+=line(X,p.lo,X,p.hi,'sft-grid')}
    const dy=p.mx-p.mn>5?2:1;
    for(let d=Math.ceil(p.mn/dy)*dy;d<=p.mx;d+=dy){
      right+=line(44,p.y(d),343,p.y(d),d===0?'sft-axis':'sft-grid')+label(36,p.y(d)+4,d,'end');
    }
    right+=line(stepT(cusp),p.lo,stepT(cusp),p.hi,'sft-cusp');
    p.cols.forEach((j,c)=>{right+=path(samples.filter((_,s)=>s%2===0).map((v,s)=>pt(stepT(s*2),p.y(v[j]))),c?'sft-eta':'sft-p')});
    right+='<line data-h="cursor'+i+'" y1="'+p.lo+'" y2="'+p.hi+'" class="sft-cursor"/>';
    p.cols.forEach((j,c)=>{right+=circle(0,0,4,c?'var(--sft-orange)':'var(--sft-blue)','r'+i+c)});
  }
  right+=[0,2,4,6,8].map(t=>label(stepT(t*last/T),204,t,'middle')).join('')+label(355,204,'t','end');
  document.querySelectorAll('[data-transverse-app]').forEach(app=>{
    const ask=s=>app.querySelector(s), slider=ask('input[type=range]');
    const left=ask('[data-sft-planar]'), rv=ask('[data-sft-tilt]');
    slider.max=last;
    left.innerHTML=base;rv.innerHTML=right;
    const el=id=>ask('[data-h="'+id+'"]');
    const attr=(e,o)=>Object.entries(o).forEach(([k,v])=>e.setAttribute(k,v));
    const presets={start:0,cusp:cuspStep,return:last};
    function update(i){
      const v=samples[i],t=i*T/last;
      slider.value=i;
      slider.setAttribute('aria-valuetext','Hamiltonian time '+t.toFixed(5));
      ask('#sft-time-label').textContent='t = '+t.toFixed(5);
      app.querySelectorAll('[data-sft-event]').forEach(b=>b.setAttribute('aria-pressed',String(presets[b.dataset.sftEvent]===i)));
      const x=pxMap(v[2]),y=pyMap(v[3]),a=v[0];
      const tip=[x+22*Math.cos(a),y-22*Math.sin(a)];
      const wing=s=>[tip[0]-7*Math.cos(a+s),tip[1]+7*Math.sin(a+s)];
      attr(el('shot'),{cx:x,cy:y});attr(el('arrow'),{d:'M'+pt(x,y)+'L'+pt(...tip)+'M'+pt(...wing(.47))+'L'+pt(...tip)+'L'+pt(...wing(-.47))});
      attr(el('trace'),{d:'M'+sourcePts.slice(0,i+1).join('L')});
      const tx=stepT(i);
      plotDefs.forEach((p,j)=>{
        attr(el('cursor'+j),{x1:tx,x2:tx});
        p.cols.forEach((col,c)=>attr(el('r'+j+c),{cx:tx,cy:p.y(v[col])}));
      });
      [v[4],v[7],v[5],v[8]].forEach((value,j)=>ask('[data-sft-v="'+j+'"]').textContent=f(value));
      const det=v[4]*v[8]-v[7]*v[5];
      const detText=Math.abs(det)>0&&Math.abs(det)<.00001?det.toExponential(3):f(det);
      ask('[data-sft-det]').textContent=detText;
      ask('[data-sft-inline-det]').textContent=detText;
      ask('[data-sft-status]').textContent=i===last?'Both transverse output directions are independent at the complete period.':i===cuspStep?'Nearest sampled time to the first projected cusp; transverse rank is a separate test.':i===0?'At zero time every shot still shares its starting state.':'Read the signed determinant of these two response columns at the current time.';
    }
    slider.addEventListener('input',()=>update(Number(slider.value)));
    app.querySelectorAll('[data-sft-event]').forEach(b=>b.addEventListener('click',()=>update(presets[b.dataset.sftEvent])));
    ['.sft-controls','.sft-charts','.sft-matrix'].forEach(sel=>ask(sel).hidden=false);
    update(last);
  });
})();
