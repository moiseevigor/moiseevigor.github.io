#!/usr/bin/env node
// Application graph of the site: every post, article, appendix and page, with
// its card thumbnail, layout, series, and the scripts, styles, data and code it
// loads; every interactive script with the data it fetches.
//
//   node scripts/build-site-graph.cjs           write docs/design/site-graph.json
//                                               and docs/design/APPLICATION_GRAPH.md
//   node scripts/build-site-graph.cjs --check   fail if either file is stale or a
//                                               card thumbnail is missing
//
// Source of truth: front matter and file contents. The architecture notes below
// are the only hand-written part; edit them here, never in the generated files.
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const OUT_JSON = 'docs/design/site-graph.json';
const OUT_MD = 'docs/design/APPLICATION_GRAPH.md';
const MIN_THUMB_WIDTH = 1200;                               // README: "at least 1200 px wide"
const SKIP_DIRS = new Set(['_site', '_site_production', 'vendor', 'node_modules', '.git', '.jekyll-cache',
  '_layouts', '_includes', '_drafts', '_code_examples', 'public', 'research', 'docs', 'scripts', 'keywords', 'search']);

const rel = p => path.relative(ROOT, p).split(path.sep).join('/');
const exists = p => fs.existsSync(path.join(ROOT, p.replace(/^\//, '')));
const read = p => fs.readFileSync(path.join(ROOT, p), 'utf8');

// ---- front matter (the YAML subset the site uses: scalars, quoted strings, [a, b] lists)
function frontMatter(text) {
  const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(text);
  if (!m) return null;
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = /^([A-Za-z_][\w-]*):\s*(.*)$/.exec(line);
    if (!kv) continue;
    let v = kv[2].trim();
    if (v.startsWith('[') && v.endsWith(']')) v = v.slice(1, -1).split(',').map(s => s.trim().replace(/^['"]|['"]$/g, '')).filter(Boolean);
    else v = v.replace(/^'(.*)'$/, '$1').replace(/^"(.*)"$/, '$1');
    if (v === 'true') v = true; else if (v === 'false') v = false;
    fm[kv[1]] = v;
  }
  return {fm, body: text.slice(m[0].length)};
}

// ---- image size from the file header (PNG, JPEG, GIF, WebP, SVG)
function imageSize(p) {
  const file = path.join(ROOT, p.replace(/^\//, ''));
  if (!fs.existsSync(file)) return null;
  const b = fs.readFileSync(file);
  if (b.slice(1, 4).toString() === 'PNG') return {format: 'png', width: b.readUInt32BE(16), height: b.readUInt32BE(20)};
  if (b.slice(0, 3).toString() === 'GIF') return {format: 'gif', width: b.readUInt16LE(6), height: b.readUInt16LE(8)};
  if (b.slice(0, 4).toString() === 'RIFF' && b.slice(8, 12).toString() === 'WEBP') {
    const kind = b.slice(12, 16).toString();
    if (kind === 'VP8X') return {format: 'webp', width: 1 + b.readUIntLE(24, 3), height: 1 + b.readUIntLE(27, 3)};
    if (kind === 'VP8L') { const n = b.readUInt32LE(21); return {format: 'webp', width: 1 + (n & 0x3fff), height: 1 + ((n >> 14) & 0x3fff)}; }
    return {format: 'webp', width: b.readUInt16LE(26) & 0x3fff, height: b.readUInt16LE(28) & 0x3fff};
  }
  if (b[0] === 0xff && b[1] === 0xd8) {
    for (let i = 2; i < b.length - 9;) {
      if (b[i] !== 0xff) { i++; continue; }
      const marker = b[i + 1], len = b.readUInt16BE(i + 2);
      if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker))
        return {format: 'jpeg', width: b.readUInt16BE(i + 7), height: b.readUInt16BE(i + 5)};
      i += 2 + len;
    }
    return {format: 'jpeg', width: null, height: null};
  }
  const svg = b.toString('utf8', 0, 2000);
  if (/<svg/.test(svg)) {
    const vb = /viewBox="[\d.\s-]+?\s([\d.]+)\s([\d.]+)"/.exec(svg);
    return {format: 'svg', width: vb ? Number(vb[1]) : null, height: vb ? Number(vb[2]) : null, vector: true};
  }
  return {format: path.extname(p).slice(1), width: null, height: null};
}

// ---- URL as Jekyll builds it (permalink: pretty)
function urlOf(kind, file, fm) {
  if (fm.permalink) return fm.permalink;
  const base = path.basename(file).replace(/\.(md|markdown|html)$/, '');
  if (kind === 'post') {
    const m = /^(\d{4})-(\d{2})-(\d{2})-(.*)$/.exec(base);
    const cats = [].concat(fm.categories || fm.category || []).flatMap(c => String(c).split(/\s+/)).filter(Boolean);
    return m ? `/${cats.map(c => c.toLowerCase()).join('/')}${cats.length ? '/' : ''}${m[1]}/${m[2]}/${m[3]}/${m[4]}/` : null;
  }
  if (kind === 'page') return ('/' + file).replace(/(^|\/)index\.(md|markdown|html)$/, '$1').replace(/\.(md|markdown|html)$/, '/');
  return null;                                              // collection default, see _config.yml
}

// ---- references inside a document body or a script
const REF = /\/public\/(js|css|code|data|img|research)\/[\w./%-]+/g;
function refs(text) {
  const out = new Set();
  for (const m of text.matchAll(REF)) out.add(m[0].replace(/[).,;'"]+$/, ''));
  return [...out].sort();
}
const includesOf = text => [...new Set([...text.matchAll(/\{%-?\s*include\s+([\w./-]+)/g)].map(m => m[1]))].sort();

// ---- series register: url -> {series, part}
function seriesIndex() {
  const idx = {}, list = [];
  if (!exists('_data/series.yml')) return {idx, list};
  let cur = null, part = null;
  for (const line of read('_data/series.yml').split('\n')) {
    let m;
    if ((m = /^- id:\s*(\S+)/.exec(line))) { cur = {id: m[1], title: '', status: ''}; list.push(cur); continue; }
    if (cur && (m = /^  title:\s*"?(.*?)"?\s*$/.exec(line))) cur.title = m[1];
    if (cur && (m = /^  status:\s*(\S+)/.exec(line))) cur.status = m[1];
    if ((m = /^\s+- part:\s*(\S+)/.exec(line))) part = m[1];
    if (cur && (m = /^\s+url:\s*(\S+)/.exec(line))) idx[m[1]] = {series: cur.id, part};
  }
  return {idx, list};
}

function walk(dir, acc = []) {
  for (const e of fs.readdirSync(path.join(ROOT, dir), {withFileTypes: true})) {
    const p = dir ? `${dir}/${e.name}` : e.name;
    if (e.isDirectory()) { if (!SKIP_DIRS.has(e.name) && !e.name.startsWith('.')) walk(p, acc); }
    else if (/\.(md|markdown|html)$/.test(e.name)) acc.push(p);
  }
  return acc;
}

function build() {
  const {idx: seriesOf, list: seriesList} = seriesIndex();
  const nodes = [], edges = [], problems = [], warnings = [];
  const node = (id, type, data = {}) => { if (!nodes.find(n => n.id === id)) nodes.push({id, type, ...data}); };
  const edge = (from, rel, to) => edges.push({from, rel, to});

  for (const s of seriesList) node(`series:${s.id}`, 'series', {title: s.title, status: s.status});
  const docs = [];
  for (const [dir, kind] of [['_posts', 'post'], ['_articles', 'article'], ['_appendices', 'appendix']])
    for (const f of fs.readdirSync(path.join(ROOT, dir)).filter(f => /\.(md|markdown|html)$/.test(f)).sort()) docs.push([`${dir}/${f}`, kind]);
  for (const f of walk('').sort()) if (!f.startsWith('_')) docs.push([f, 'page']);

  for (const [file, kind] of docs) {
    const parsed = frontMatter(read(file));
    if (!parsed) continue;                                  // not a Jekyll document
    const {fm, body} = parsed;
    if (kind === 'page' && /^tag\//.test(file)) { node('pages:tag', 'page-group', {title: 'Tag index pages', count: 0}); nodes.find(n => n.id === 'pages:tag').count++; continue; }
    const id = `${kind}:${file}`;
    const url = urlOf(kind, file, fm);
    const date = (/^(\d{4}-\d{2}-\d{2})/.exec(path.basename(file)) || [])[1] || (fm.date ? String(fm.date).slice(0, 10) : null);
    const data = {file, url, title: fm.title || null, date, layout: fm.layout || null,
      categories: [].concat(fm.categories || []), published: fm.published !== false, hidden: fm.hidden === true};
    if (fm.image) {
      const size = imageSize(fm.image);
      data.thumbnail = {path: fm.image, ...(size || {missing: true})};
      if (!size) problems.push(`${file}: thumbnail ${fm.image} does not exist`);
      else if (!size.vector && size.width && size.width < MIN_THUMB_WIDTH) data.thumbnail.belowMinWidth = true;
      node(`asset:${fm.image}`, 'thumbnail');
      edge(id, 'has_thumbnail', `asset:${fm.image}`);
    }
    const s = url && seriesOf[url];
    if (s) { data.series = s.series; data.part = s.part; edge(id, 'part_of', `series:${s.series}`); }
    node(id, kind, data);
    if (fm.layout) { node(`layout:${fm.layout}`, 'layout'); edge(id, 'uses_layout', `layout:${fm.layout}`); }
    for (const inc of includesOf(body)) { node(`include:${inc}`, 'include'); edge(id, 'includes', `include:${inc}`); }
    for (const r of refs(body)) {
      if (r === fm.image) continue;
      const type = r.split('/')[2];
      node(`asset:${r}`, {js: 'script', css: 'style', code: 'code', data: 'data', img: 'image', research: 'research-asset'}[type]);
      edge(id, {js: 'loads', css: 'styled_by', code: 'links_code', data: 'links_data', img: 'shows', research: 'links_research'}[type], `asset:${r}`);
      if (!exists(r) && !/[*{]/.test(r)) warnings.push(`\`${file}\` mentions \`${r}\`, which does not exist`);
    }
  }
  // scripts -> the data they fetch (string literals under /public/data/)
  for (const n of nodes.filter(n => n.type === 'script')) {
    const p = n.id.slice('asset:'.length);
    if (!exists(p)) continue;
    for (const r of refs(read(p.slice(1)))) if (r.startsWith('/public/data/')) {
      node(`asset:${r}`, 'data');
      edge(n.id, 'fetches', `asset:${r}`);
    }
  }
  nodes.sort((a, b) => a.id.localeCompare(b.id));
  edges.sort((a, b) => (a.from + a.rel + a.to).localeCompare(b.from + b.rel + b.to));
  return {graph: {schema: 'site-graph/1', generator: 'scripts/build-site-graph.cjs', nodes, edges, warnings}, problems};
}

// ---- Markdown view ------------------------------------------------------------
const ARCHITECTURE = `## Architecture

\`\`\`mermaid
flowchart LR
  subgraph Source
    P[_posts / _articles / _appendices] --> J
    D[_data: series.yml, research.yml] --> J
    L[_layouts + _includes] --> J
    A[public: css, js, img, data, code] --> S
  end
  J[Jekyll build, kramdown + KaTeX] --> S[_site]
  S --> GH[GitHub Pages, branch master]
  S --> HP[CircleCI: HTMLProofer link check]
  R[research/program: scripts, artifacts] -- numbers, figures --> P
  W[public/js widgets] -- fetch --> PD[public/data JSON]
\`\`\`

| Component | Role |
|---|---|
| \`_posts/\`, \`_articles/\`, \`_appendices/\` | Content. Front matter sets the layout, card thumbnail (\`image\`), card formula (\`result\`), series membership (via \`_data/series.yml\`) and visibility (\`published\`, \`hidden\`). |
| \`_layouts/\` | \`post\`, \`distill\` (margin notes), \`page\`, \`default\`, \`tag_index\`. |
| \`index.html\` | Home feed: one card per visible post with its thumbnail and \`result\` formula. |
| \`public/js/\`, \`public/css/\` | Interactive widgets, mounted on \`data-*\` attributes in the post body, plus their styles. |
| \`public/data/\` | Precomputed JSON the widgets fetch at run time. \`_config.yml\` excludes \`*.json\` from the build, so every JSON file a page fetches needs a unique basename listed under \`include:\` (Jekyll 3 matches includes by basename); otherwise it is 404 on the live site. |
| \`public/code/\`, \`research/\` | Scripts that regenerate figures and data; numbers quoted in posts come from their artifacts. |
| \`.circleci/config.yml\` | Jekyll build + HTMLProofer on every push. |
| \`.github/workflows/\` | Proof Atlas browser and Lean checks, spellcheck, and the freshness check of this graph. |
| GitHub Pages | Builds and serves \`master\` within minutes of a push. |

Thumbnail rule (README): at least ${MIN_THUMB_WIDTH} px wide, transparent PNG preferred, stored in
\`public/img/posts/<post>/\`. Rows marked **small** below break the width rule; **missing** means the file does not exist.
`;

function markdown(g) {
  const docs = g.nodes.filter(n => ['post', 'article', 'appendix', 'page'].includes(n.type));
  const out = [`# Application graph of moiseevigor.github.io`, '',
    `Generated by \`node scripts/build-site-graph.cjs\` from front matter and file contents; do not edit by hand.`,
    `Machine-readable form: [site-graph.json](site-graph.json) (schema \`site-graph/1\`: ${g.nodes.length} nodes, ${g.edges.length} edges).`, '',
    ARCHITECTURE];
  const thumbs = docs.filter(n => n.thumbnail);
  out.push(`## Summary`, '', '| Kind | Documents | With thumbnail | Thumbnails below ${MIN_THUMB_WIDTH} px |'.replace('${MIN_THUMB_WIDTH}', MIN_THUMB_WIDTH), '|---|---|---|---|');
  for (const k of ['post', 'article', 'appendix', 'page']) {
    const d = docs.filter(n => n.type === k);
    out.push(`| ${k} | ${d.length} | ${d.filter(n => n.thumbnail).length} | ${d.filter(n => n.thumbnail?.belowMinWidth).length} |`);
  }
  const tagGroup = g.nodes.find(n => n.id === 'pages:tag');
  if (tagGroup) out.push('', `Tag index pages under \`tag/\` (${tagGroup.count}) are counted as one group and not listed.`);
  out.push('');
  const cell = s => String(s ?? '').replace(/\|/g, '\\|');
  const thumbCell = t => !t ? '—' : t.missing ? `**missing** \`${t.path}\`` :
    `\`${t.path}\` ${t.format}${t.width ? ` ${t.width}×${t.height}` : ''}${t.vector ? ' (vector)' : ''}${t.belowMinWidth ? ' **small**' : ''}`;
  const assets = id => g.edges.filter(e => e.from === id && ['loads', 'styled_by', 'links_code', 'links_data'].includes(e.rel)).map(e => '`' + e.to.slice(6) + '`');
  for (const [k, title] of [['post', 'Posts'], ['article', 'Articles'], ['appendix', 'Appendices'], ['page', 'Pages']]) {
    const d = docs.filter(n => n.type === k).sort((a, b) => String(b.date || b.file).localeCompare(String(a.date || a.file)));
    out.push(`## ${title}`, '', '| Date | Title | URL | Series | State | Thumbnail | Interactive assets |', '|---|---|---|---|---|---|---|');
    for (const n of d) out.push(`| ${n.date || ''} | ${cell(n.title)} | ${n.url ? '`' + n.url + '`' : ''} | ${n.series ? `${n.series} ${n.part || ''}` : ''} | ${!n.published ? 'unpublished' : n.hidden ? 'hidden' : 'live'} | ${thumbCell(n.thumbnail)} | ${assets(n.id).join(', ')} |`);
    out.push('');
  }
  const scripts = g.nodes.filter(n => n.type === 'script');
  out.push('## Interactive scripts and their data', '', '| Script | Used by | Fetches |', '|---|---|---|');
  for (const s of scripts) {
    const users = g.edges.filter(e => e.to === s.id && e.rel === 'loads').map(e => '`' + e.from.split(':').slice(1).join(':') + '`');
    const data = g.edges.filter(e => e.from === s.id && e.rel === 'fetches').map(e => '`' + e.to.slice(6) + '`');
    out.push(`| \`${s.id.slice(6)}\` | ${users.join(', ')} | ${data.join(', ')} |`);
  }
  out.push('', '## Series', '', '| Series | Status | Documents |', '|---|---|---|');
  for (const s of g.nodes.filter(n => n.type === 'series'))
    out.push(`| ${cell(s.title)} (\`${s.id.slice(7)}\`) | ${s.status} | ${g.edges.filter(e => e.to === s.id).length} |`);
  out.push('', '## Dangling references', '', 'Paths under `/public/` mentioned in a document (link, tag or comment) that do not exist. Listed, not enforced.', '');
  out.push(...(g.warnings.length ? g.warnings.map(w => `- ${w}`) : ['None.']));
  return out.join('\n') + '\n';
}

const {graph, problems} = build();
const json = JSON.stringify(graph, null, 1) + '\n', md = markdown(graph);
if (process.argv.includes('--check')) {
  const stale = [[OUT_JSON, json], [OUT_MD, md]].filter(([f, c]) => !exists(f) || read(f) !== c).map(([f]) => f);
  for (const f of stale) console.error(`stale: ${f} (run node scripts/build-site-graph.cjs)`);
  for (const p of problems) console.error(`problem: ${p}`);
  process.exit(stale.length || problems.length ? 1 : 0);
}
fs.mkdirSync(path.join(ROOT, 'docs/design'), {recursive: true});
fs.writeFileSync(path.join(ROOT, OUT_JSON), json);
fs.writeFileSync(path.join(ROOT, OUT_MD), md);
for (const p of problems) console.warn(`problem: ${p}`);
console.log(`${OUT_MD}, ${OUT_JSON}: ${graph.nodes.length} nodes, ${graph.edges.length} edges, ${problems.length} problems`);
