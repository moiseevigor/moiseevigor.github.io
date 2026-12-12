"""Check rendered article routes and the downloadable TeX edition behind each reader excerpt.

Run after a production build: python3 research/se2/check-reader-links.py SITE_OUTPUT
"""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.urls = []
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids[attrs['id']] += 1
        if tag == 'a' and attrs.get('href'):
            self.urls.append(attrs['href'])


def check(site):
    data = site / 'public/research/se2'
    ledger = json.loads((data / 'article-occurrences.json').read_text())
    records = {}
    for bucket in range(32):
        shard = json.loads((data / 'reader' / f'se2-reader-page-{bucket}.json').read_text())
        for key in shard:
            assert sum(key.encode()) % 32 == bucket and key not in records, key
        records.update(shard)
    manuscripts = {}
    for article in ledger['articles']:
        name, digest = article['source'], article['sha256']
        raw = (data / 'editions' / digest / name).read_bytes()
        assert sha256(raw).hexdigest() == digest, name
        manuscripts[name] = (digest, raw.decode().splitlines())
    slugs = {record['article'] for record in records.values() if record['kind'] == 'paper'}
    pages = {f'/articles/{slug}/': Links(site / 'articles' / slug / 'index.html') for slug in slugs}
    assert len(pages) == 3
    for paper in (r for r in records.values() if r['kind'] == 'paper'):
        slug = paper['article']
        sources = {r['source'] for r in records.values() if r.get('article') == slug and 'source' in r}
        assert len(sources) == 1, slug
        name, = sources
        digest, _ = manuscripts[name]
        urls = pages[f'/articles/{slug}/'].urls
        exact = f'/public/research/se2/editions/{digest}/{name}'
        historical = f'/public/research/se2/{name}'
        assert exact in urls or (historical in urls and sha256((data / name).read_bytes()).hexdigest() == digest), slug
    proof_names = set()
    for key, record in records.items():
        if 'source' in record:
            digest, lines = manuscripts[record['source']]
            assert record['edition'] == digest, key
            start = record['line']
            end = record.get('end', start)
            assert 1 <= start <= end <= len(lines) and record['raw'] == '\n'.join(lines[start-1:end]), key
        if record['kind'] == 'proof':
            term = record['term']
            assert term not in proof_names, (key, term, 'duplicate proof')
            proof_names.add(term)
            occurrence = ledger['reverse'][term]
            assert record['source'] == occurrence['article'] + '.tex', key
            assert record['line'] == occurrence['line'], key
            assert record.get('end', record['line']) == occurrence.get('line_end', occurrence['line']), key
            assert record['dep'] == occurrence['dependency'] and record['path'] == occurrence['path'], key
            assert record['items'], (key, 'missing manuscript link')
            for passage, _ in record['items']:
                target = records[passage]
                assert target['kind'] in ('statement', 'passage'), (key, passage)
                assert any(other == key for other, _ in target['items']), (key, passage)
            dest = urlsplit(record['read'])
            assert pages[dest.path].ids[unquote(dest.fragment)] == 1, (key, dest)
        if record['kind'] in ('statement', 'passage'):
            for proof, _ in record['items']:
                target = records[proof]
                assert target['kind'] == 'proof', (key, proof)
                assert any(other == key for other, _ in target['items']), (key, proof)
    assert proof_names == set(ledger['reverse'])
    routes = set()
    for path, page in pages.items():
        for url in page.urls:
            dest = urlsplit(url)
            if dest.path == '/projects/proof-atlas/se2-articles/' and dest.fragment:
                key = unquote(dest.fragment)
                routes.add((path, key))
                visited = set()
                while records[key]['kind'] == 'alias':
                    assert key not in visited, key
                    visited.add(key)
                    key = records[key]['to']
    print(f'{len(routes)} article links, {len(proof_names)} proof return links and '
          f'{len(manuscripts)} exact TeX editions checked.')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
