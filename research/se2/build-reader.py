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
    'forward_increment_eq': 'The forward elliptic increment',
    'canonical_level_smooth': 'Smoothness of the canonical level',
    'canonical_physical_derivative': 'The physical derivative without cosine division',
    'critical_second_rate': 'Differentiating the numerator at a stationary point',
    'critical_curvature_sign': 'The sign of the physical curvature',

    'physical_level_local_lifts': 'Following the two endpoint angles locally',
    'physical_level_rate': 'Differentiating the physical level',
    'angle_modulus_rate': 'The physical modulus along the angle chart',
    'physical_critical_quadratic': 'When does the physical level have a stationary point?',
    'second_increment_unique': 'Why a full turn preserves the elliptic increment',
    'regular_rate_algebra': 'Cancelling the endpoint denominators',
    'physical_regular_off_flip': 'The regular numerator away from cosine zeros',
    'physical_regular_rate': 'The physical derivative at a cosine zero',
    'physical_rate_at_stationary_modulus': 'The sign at a stationary modulus',
    'physical_regular_critical_iff': 'One stationarity test across cosine zeros',

    'flip_polynomials': 'Two polynomials for the endpoint cosines',
    'at_most_four_flip_slopes': 'How many slopes can have a zero endpoint cosine?',
    'extend_across_flip': 'Why a continuous identity extends across isolated flips',

    'short_primitive_rate': 'How the two elliptic integrals vary',
    'short_endpoint_rate': 'Eliminating the endpoint angle velocity',
    'unwrapped_level_rate': 'Differentiating the level along a smooth endpoint chart',

    'chart_critical_test': 'Applying the quadratic to the axis chart',
    'admissible_terminal_zero': 'Can an endpoint cosine vanish inside the chart?',
    'level_critical_quadratic': 'When does the quadratic detect stationarity?',
    'critical_numerator_factor': 'Removing division at an endpoint flip',

    'profile_lt_time': 'Why the height factor stays below the half-time',
    'height_below_cone': 'An upper bound for the graph height',
    'excludes_signed_source': 'Which targets lie above the graph?',
    'ray_radius_excludes': 'At what radius is a separatrix source excluded?',

    'root_analytic': 'How the half-time depends on the target',
    'height_analytic': 'Why the graph height is analytic',
    'height_slope_bound': 'How steep can the separatrix graph be?',
    'height_horizontal': 'Why the tangent is horizontal at the origin',

    'graph_root_unique': 'Why the half-time is unique',
    'height_even': 'Reflection preserves the graph height',
    'height_strictMono': 'Why the graph rises',
    'graph_source_unique': 'Recovering the time, phase and signs',
    'graph_iff_unique_source': 'Which targets have a separatrix source?',

    'left_sheet_positive': 'Applying the positive certificate in every cell',
    'left_sheet_sign_chart': 'The left sheet and its endpoints',
    'physical_cell_bounds': 'Two bounds on a right half-cell',
    'physical_bracket_negative': 'From Jacobi coordinates to the fold test',
    'right_sheet_negative': 'How bracket membership fixes the sign',
    'right_sheet_sign_chart': 'The right sheet and its endpoints',
    'drift_positive': 'A shorter proof of positive drift',
    'boundary_above': 'Which boundary is reached?',
    'normalized_sheet_negative': 'Why the boundary signs settle the interior',
    'normalized_positive': 'Two charts for one coefficient',
    'second_control_positive': 'Why the second coefficient is positive',
    'second_face_negative': 'Why the second boundary has negative sign',
    'third_weight_sum_positive': 'Checking the 111 positive weights',
    'third_control_positive': 'Why the third coefficient is positive',
    'sign_of_one_control': 'Reducing the proof to one coefficient',
    'first_weight_sum_positive': 'Checking the 133 positive weights',
    'first_control_positive': 'Why the first coefficient is positive',
    'sign_of_two_controls': 'The two remaining interior coefficients',

    'cleared_face_cubic': 'How the fold test becomes a cubic',
    'cubic_controls': 'Four coefficients for a cubic',
    'last_control_positive': 'Why the last coefficient is positive',
    'second_face_sign_of_controls': 'Which coefficients remain to be checked',
    'second_face_lower_cut': 'Where the cubic interval begins',

    'margin_polynomial_negative': 'Why the boundary quadratic stays negative',
    'full_face_negative': 'The sign on the whole normalized boundary',
    'signed_face_negative': 'Applying the sheet margin to signed coordinates',
    'simultaneous_negation': 'Reversing the three signs',
    'common_end': 'Why the fold polynomial vanishes at the common end',
    'face_identity': 'An affine formula on the boundary',
    'face_negative': 'Negativity in the first boundary regime',
    'ray_cut_signed_cosines': 'Which signs belong to an endpoint?',
    'ray_cut_residue_ratio': 'How the endpoint numerator grows',
    'ray_cut_residue_positive': 'Why the endpoint numerator is positive',
    'ray_four_cut_level_limits': 'The level at all four endpoints',
    'ray_eventual_cut_level_limit': 'The large-radius limit at one endpoint',
    'ray_cut_level_limit': 'Approaching an endpoint at a fixed radius',
    'ray_level_quadratic': 'A quadratic equation for the limiting levels',
    'ray_square_deficit': 'A square gives the exact deficit',
}
# Reader titles and inclusive excerpt ranges in the edition checked against the ledger.
PASSAGES = {
    'caustic-critical-curvature-sign': ('Curvature at a stationary point', 2649, 2650, '20b8413a759cb64925b767d9133f6b75bca45f4d5a356c23bdd8a0ca20a74cdc'),
    'caustic-continuation-at-flips': ('Continuity at an endpoint flip', 2095, 2098, 'ab71f675cbbbf441da0e89373dc656e8934247224b476565d0ba1df623d7acc3'),
    'eq:N-prime': ('The derivative along the endpoint chart', 1239, 1242, 'a4d8685967efd41492cef3bacff4429cd3c8b2dad5d02b20ee9ec1cfd65d5a0d'),
    'caustic-critical-quadratic': ('The quadratic test for stationarity', 1243, 1248, '32f1f77b4b6fe9847f7f2b985d7d65347171fb1c122543dfc54ca0ed3222a969'),
    'caustic-flip-factor': ('Removing division by the endpoint cosines', 2638, 2650, '129ab590272cdd69bf6791b2ef4c187bbb385377ba64241efab2bdd371e9a050'),
    'eq:slope': ('The slope bound and its exact deficit', 366, 370, '60c8c3a091e8187994ea80fe46a9befb341f02bc17a56738cbd7913ea4ed657d'),
    'riccati-equality-simplicity': ('When the slope bound is sharp', 371, 372, '322aa2994a9d073a48316c94475a0985bdfe5fe4c763f47c7e44f1a4a7bf4493'),
    'eq:c3radius': ('The radius that excludes a separatrix source', 1893, 1895, '667cf9797ea26d8c94220bf7d769b3091e82be075d2a2fb771e391cb1b15b751'),
    'eq:separatrix-slope': ('How steep can the graph be?', 2005, 2007, '444c8fb3d176f270b0ae34b77c3cb25c4896571e1766eb1c919aa2687d079cca'),
    'rem:coincident': ('When two bracket roots give one time', 657, 658, '990e2cd90a42d9ab1365e8566cdc20a2c2d1f68f0a5b708a9e4fefd709bd2cec'),
    'eq:zero-set': ('The phase condition for a zero', 352, 355, 'd292ca491f47a4252e7c347da083fe25f1d5e603b6d1cbba9d0555763f9e2e9b'),
    'rem:exceptional-phase': ('Ordering the roots at the exceptional phase', 969, 1004, '02b4021e2377602aa062a4742f775ac7c92904c0c3c5644ed70fa7a71b3bb7b2'),
    'counts-first-variation': ('How travel time varies with the endpoint', 3195, 3200, 'aab9d7e486e049f650c2ddc65f59269b741bb541e4163c580dce72aa62fd1c7a'),
    'eq:decomposition': ('Displacement along and across the initial axis', 373, 379, '05ebf30136fd90b6d9f7a78db2a52c12ae1f813c1eb157bce071f33298a4b808'),
    'eq:bound': ('Bounding displacement over complete periods', 387, 394, '0dbef95fff6577f5e8fb198bc6aec73fe2546d85952b74a1877f43a2ca80e774'),
    'eq:short': ('The signed short integral', 765, 779, 'd244dbdaa81771d2046bb01813d7fa414ac3faf0980ea48d08db8fcb7b41a16b'),
    'eq:Lm': ('How the period drift varies with the modulus', 752, 755, '3405eb888048fd6c9a972ee0bbfd1cd965a6db2e75fbcfc3237991a9d7f7867c'),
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
            manuscript = archive.read('manuscripts/' + article['source'])
            assert hashlib.sha256(manuscript).hexdigest() == article['sha256'], paper
            lines = manuscript.decode().splitlines()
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
            inventory = {item['id'] for item in article['inventory']}
            for step in article['mapped_steps']:
                label = step['id']
                if label in inventory:
                    continue
                heading, start, end, checksum = PASSAGES[label]
                assert 1 <= start <= step['line'] <= end <= len(lines)
                excerpt = '\n'.join(lines[start-1:end])
                assert hashlib.sha256(excerpt.encode()).hexdigest() == checksum, (paper,label)
                passage_id = anchor(paper,label).replace('statement-','passage-',1)
                terms = [term.rsplit('.',1)[-1] for term in step['terms']]
                records[passage_id] = dict(kind='passage',title=heading,scope=step.get('scope',''),
                    raw=excerpt,line=start,end=end,source=article['source'],
                    parent=paper_id,article=slug,items=[[key,title(key)] for key in terms])
                records[paper_id].setdefault('passages',[]).append([passage_id,heading])
                for term in terms:
                    statements.setdefault(term,[]).append([passage_id,heading])
    for full, e in ledger['reverse'].items():
        key = full.rsplit('.',1)[-1]
        paper = e['article']
        _,slug = PAPERS[paper]
        scope = e.get('scope') or 'The proof archive identifies the compiled dependency used at this manuscript passage. Open the related statement for its mathematical scope.'
        companion = re.search(r'href="(/articles/[^"]+)"', re.split(r'<h[23]\b|</section>',raw.split('id="'+key+'"',1)[1],maxsplit=1)[0])
        source = paper+'.tex'
        records[key] = dict(kind='proof',title=title(key),scope=scope,term=full,dep=e['dependency'],path=e['path'],source=source,line=e['line'],raw='\n'.join(posts[paper][e['line']-1:e.get('line_end',e['line'])]),items=statements.get(key,[]),article=slug,read=companion[1] if companion else '/articles/'+slug+'/',parent='paper-'+slug)
        if 'line_end' in e:
            assert 1 <= e['line'] <= e['line_end'] <= len(posts[paper])
            records[key]['end'] = e['line_end']
        records['paper-'+slug].setdefault('proofs',[]).append([key,title(key)])
    for key, record in records.items():
        if record['kind'] in ('statement','passage'):
            for term,_ in record['items']:
                assert [key,record['title']] in records[term]['items'], (key,term)
        elif record['kind']=='proof':
            assert record['items'], record['term']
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
    print(len(records),'routes;',sum(map(len,statements.values())),'statement and passage links')

if __name__ == '__main__':
    build()
