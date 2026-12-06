/* Preserve the complete former technical record while changing its navigation. */
'use strict';
const fs=require('fs'),crypto=require('crypto'),assert=require('assert/strict');
const source=fs.readFileSync('docs/proof-atlas-evidence.md','utf8'),program=fs.readFileSync('docs/proof-atlas-research-program.md','utf8');
const rows=[...source.matchAll(/<details class="atlas-evidence-entry" data-evidence-order="(\d+)" markdown="1">[\s\S]*?<!-- atlas-original-start -->\n([\s\S]*?)<!-- atlas-original-end -->/g)].map(m=>({order:+m[1],text:m[2]})).sort((a,b)=>a.order-b.order);
assert.equal(rows.length,63);assert.deepEqual(rows.map(r=>r.order),Array.from({length:63},(_,i)=>i));
const sha=crypto.createHash('sha256').update(rows.map(r=>r.text).join('')).digest('hex');assert.equal(sha,'f467d72dbda2e3f853c9dcd69715ee37f41b8e55ac192db87162fd59213ba2f7');assert(source.includes('data-original-sha256="'+sha+'"'));
const aliases=[...program.matchAll(/<a id="([^"]+)" data-evidence-anchor href="([^"]+)"/g)];assert.equal(aliases.length,75);assert.equal(new Set(aliases.map(m=>m[1])).size,75);for(const m of aliases)assert.equal(m[2],'/projects/proof-atlas/evidence/#'+m[1]);
const project=fs.readFileSync('projects.markdown','utf8');const projectNames=[...project.matchAll(/<article class="project-entry"><h3><a href="[^"]+">([^<]+)<\/a><\/h3>/g)].map(m=>m[1]);assert.equal(projectNames.length,(project.match(/class="project-entry"/g)||[]).length);assert.equal(new Set(projectNames).size,projectNames.length);for(const name of ['Proof Atlas','The geometry of shortest paths','Stages of star formation','Bistro Research','Elliptic functions'])assert(projectNames.includes(name),'Missing Projects card: '+name);assert(!project.includes('<hr'));assert(!project.includes('github-button'));assert(!project.includes('<style>'));
const reader=fs.readFileSync('projects/proof-atlas/se2-articles.html','utf8');
const paperRoutes=[...reader.matchAll(/href="#(paper-[^"]+)"/g)].map(m=>m[1]);
assert.deepEqual(paperRoutes,['paper-se2-conjugate-times','paper-se2-conjugate-locus','paper-se2-geodesic-counts']);
for(const anchor of paperRoutes)assert.equal((reader.match(new RegExp('id="'+anchor+'"','g'))||[]).length,1,'Missing or duplicate fallback anchor: '+anchor);
const manual=fs.readFileSync('projects/proof-atlas/manual/index.html','utf8');assert.equal((manual.match(/class="pm-math"/g)||[]).length,8);
console.log(JSON.stringify({status:'PASS',preservedSections:rows.length,formerTechnicalRecordSha256:sha,stableAnchors:aliases.length,researchLayers:5,projectEntries:projectNames.length,mathFigures:8,scope:'Verbatim technical evidence retained and original program anchors mapped; presentation and navigation only.'}));
