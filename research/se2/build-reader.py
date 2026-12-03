"""Rebuild lightweight views from the edition ledger, original excerpts and proof archive."""
import hashlib
import html
import json
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'public/research/se2'
OUT = DATA / 'reader'
SOURCE = ROOT / 'projects/proof-atlas/se2-proof-reference.html'
PAPERS = {
    'conjugate_times_se2': ('Conjugate times', 'se2-conjugate-times'),
    'first_caustic_se2': ('The conjugate locus', 'se2-conjugate-locus'),
    'inversion_counts_se2': ('Geodesic counts', 'se2-geodesic-counts'),
}
NAMES = {
    'ray_cut_signed_cosines': 'Which signs belong to an endpoint?',
    'ray_cut_residue_ratio': 'How the endpoint numerator grows',
    'ray_cut_residue_positive': 'Why the endpoint numerator is positive',
    'ray_four_cut_level_limits': 'The level at all four endpoints',
    'ray_eventual_cut_level_limit': 'The large-radius limit at one endpoint',
    'ray_cut_level_limit': 'Approaching an endpoint at a fixed radius',
    'ray_level_quadratic': 'A quadratic equation for the limiting levels',
    'ray_square_deficit': 'A square gives the exact deficit',
}
def plain(s):
    return html.unescape(re.sub('<[^>]*>', '', s)).strip()

def title(key):
    return NAMES.get(key, key.replace('_', ' ').capitalize())

def anchor(paper, label):
    return 'statement-' + paper + '-' + re.sub('[^a-zA-Z0-9_-]', '-', label)

def build():
    raw = SOURCE.read_text()
    ledger = json.loads((DATA / 'article-occurrences.json').read_text())
    records = {}
    statements = {}
    posts = {}
    with ZipFile(DATA / 'se2-article-bridges.zip') as archive:
        for article in ledger['articles']:
            paper = Path(article['source']).stem
            name, slug = PAPERS[paper]
            lines = archive.read('manuscripts/' + article['source']).decode().splitlines()
            posts[paper] = lines
            paper_id = 'paper-' + slug
            entries = []
            for item in article['inventory']:
                key = anchor(paper, item['id'])
                match = re.search('<details id="' + re.escape(key) + '"><summary>(.*?)</summary>.*?<pre[^>]*>(.*?)</pre>', raw, re.S)
                summary, passage = plain(match[1]), html.unescape(match[2])
                assert hashlib.sha256(passage.encode()).hexdigest() == item['statement_sha256']
                heading = ' · '.join(summary.split(' · ')[:2])
                evidence = [n.rsplit('.',1)[-1] for n in item.get('evidence',[])]
                records[key] = dict(kind='statement',title=heading,scope=item.get('coverage') or 'This statement is awaiting a linked Lean proof.',raw=passage,source=article['source'],line=item['line'],parent=paper_id,article=slug,items=[[k,title(k)] for k in evidence])
                entries.append([key,heading])
                for term in evidence:
                    statements.setdefault(term,[]).append([key,heading])
            records[paper_id] = dict(kind='paper',title=name,article=slug,items=entries)
    for full, e in ledger['reverse'].items():
        key = full.rsplit('.',1)[-1]
        paper = e['article']
        _,slug = PAPERS[paper]
        scope = e.get('scope') or 'The proof archive identifies the compiled dependency used at this manuscript passage. Open the related statement for its mathematical scope.'
        companion = re.search(r'href="(/articles/[^"]+)"', re.split(r'<h[23]\b|</section>',raw.split('id="'+key+'"',1)[1],maxsplit=1)[0])
        source = paper+'.tex'
        records[key] = dict(kind='proof',title=title(key),scope=scope,term=full,dep=e['dependency'],path=e['path'],source=source,line=e['line'],raw=posts[paper][e['line']-1],items=statements.get(key,[]),article=slug,read=companion[1] if companion else '/articles/'+slug+'/',parent='paper-'+slug)
        records['paper-'+slug].setdefault('proofs',[]).append([key,title(key)])
    # Retain earlier topic and passage links as navigable views.
    current = None
    body = raw[raw.index('<!-- statement index ends -->'):]
    for m in re.finditer(r'<(section|h2|h3|details)\b([^>]*)>', body):
        tag, attrs = m.groups()
        label = re.match(r'(?:<h2>)?(.*?)</h[23]>',body[m.end():m.end()+350],re.S)
        heading = label[1] if label else ''
        ident = re.search(r'\bid="([^"]+)"',attrs)
        if not ident:
            if tag=='h2' and body[:m.start()].rstrip().endswith('</p>'):
                current=None
            continue
        key = ident[1]
        if tag=='details' and key.startswith('passage-'):
            records[key] = dict(kind='alias',to=key[8:])
        elif key in records:
            if current: current['items'].append([key,title(key)])
        elif tag in ('section','h2','h3'):
            current = dict(kind='topic',title=plain(heading or title(key)),items=[])
            records[key] = current
    records['statement-inventory'] = dict(kind='home')
    assert set(re.findall(r' id="([^"]+)"',raw)) <= records.keys()
    shards = [{} for _ in range(32)]
    for key, record in records.items():
        bucket = sum(key.encode('utf-8')) % len(shards)
        shards[bucket][key] = record
    OUT.mkdir(parents=True,exist_ok=True)
    for i, shard in enumerate(shards):
        (OUT/f'se2-reader-page-{i}.json').write_text(json.dumps(shard,ensure_ascii=False,separators=(',',':'))+'\n')
    print(len(records),'routes;',sum(map(len,statements.values())),'statement links')

if __name__ == '__main__':
    build()
