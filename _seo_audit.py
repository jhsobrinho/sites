# -*- coding: utf-8 -*-
# SEO + AI-search audit dos dois sites (live HTTP, a partir do sitemap).
# Uso: python _seo_audit.py
# Saida: _seo-audit/audit-<site>-<n>.json (utf-16) + _seo-audit/crawl-<site>-<n>.json
import json, re, sys, io, os, time, urllib.request, urllib.parse, concurrent.futures as cf
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

OUT = r'F:\projetos_novos\sites\_seo-audit'
UA = {'User-Agent': 'seo-audit/1.0 (internal)'}

def fetch(url):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.geturl(), r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, url, ''
    except Exception as e:
        return -1, url, str(e)

def norm(base, href):
    u = urllib.parse.urljoin(base, href).split('#')[0]
    p = urllib.parse.urlparse(u)
    return urllib.parse.urlunparse((p.scheme, p.netloc.lower(), p.path, '', '', ''))

def audit(url, status, final, html):
    f = {'verdict': 'pass', 'findings': [], 'meta': {}, 'links': []}
    if status != 200 or not html:
        f['verdict'] = 'fail'
        f['findings'].append({'severity': 'critical', 'area': 'fetch', 'msg': f'status={status}'})
        return f
    head = html.split('</head>')[0]
    t = re.search(r'<title>([^<]*)</title>', head, re.I)
    d = re.findall(r'<meta\s+name="description"\s+content="([^"]*)"', head, re.I)
    h1 = re.findall(r'<h1[\s>]', html, re.I)
    can = re.search(r'<link rel="canonical" href="([^"]+)"', head, re.I)
    jl = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    bad_jl = 0
    for j in jl:
        try: json.loads(j)
        except Exception: bad_jl += 1
    words = len(re.sub(r'<[^>]+>', ' ', html).split())
    hl = re.findall(r'hreflang="([^"]+)"', head)
    m = f['meta'] = {'title_len': len(t.group(1)) if t else 0, 'desc_len': len(d[0]) if d else 0,
                     'desc_count': len(d), 'h1': len(h1), 'words': words, 'jsonld': len(jl) - bad_jl,
                     'jsonld_bad': bad_jl, 'hreflang': len(hl)}
    if not t: f['findings'].append({'severity': 'critical', 'area': 'title', 'msg': 'sem <title>'})
    elif m['title_len'] > 60: f['findings'].append({'severity': 'warn', 'area': 'title', 'msg': f'title-too-long {m["title_len"]}'})
    if not d: f['findings'].append({'severity': 'warn', 'area': 'description', 'msg': 'sem meta description'})
    elif len(d) > 1: f['findings'].append({'severity': 'warn', 'area': 'description', 'msg': f'{len(d)} metas description'})
    elif m['desc_len'] > 155: f['findings'].append({'severity': 'warn', 'area': 'description', 'msg': f'desc-too-long {m["desc_len"]}'})
    elif m['desc_len'] < 70: f['findings'].append({'severity': 'info', 'area': 'description', 'msg': f'desc curta {m["desc_len"]}'})
    if len(h1) != 1: f['findings'].append({'severity': 'warn', 'area': 'h1', 'msg': f'{len(h1)} h1'})
    if not can: f['findings'].append({'severity': 'warn', 'area': 'canonical', 'msg': 'sem canonical'})
    elif can.group(1).rstrip('/') != url.rstrip('/'): f['findings'].append({'severity': 'info', 'area': 'canonical', 'msg': 'canonical != url'})
    if bad_jl: f['findings'].append({'severity': 'critical', 'area': 'jsonld', 'msg': f'{bad_jl} JSON-LD invalido'})
    if 'noindex' in head.lower(): f['findings'].append({'severity': 'critical', 'area': 'index', 'msg': 'noindex'})
    if words < 300: f['findings'].append({'severity': 'info', 'area': 'content', 'msg': f'{words} palavras'})
    # AI search health: jsonld valido + BLUF (primeiro paragrafo informativo) + semantica
    score = 0
    if jl and not bad_jl: score += 40
    sem = len(re.findall(r'<(article|main|section)\b', html))
    if sem >= 2: score += 30
    elif sem == 1: score += 15
    else: f['findings'].append({'severity': 'info', 'area': 'semantic', 'msg': 'semantic-html-low'})
    p1 = re.search(r'<p[^>]*>(.*?)</p>', html, re.S)
    if p1 and len(re.sub(r'<[^>]+>', '', p1.group(1)).split()) >= 15: score += 30
    f['ai_search_health'] = {'score': score}
    if any(x['severity'] == 'critical' for x in f['findings']): f['verdict'] = 'fail'
    elif any(x['severity'] == 'warn' for x in f['findings']): f['verdict'] = 'warn'
    for a in re.finditer(r'<a\s+[^>]*href="([^"]+)"', html):
        u = norm(url, a.group(1))
        if urllib.parse.urlparse(u).netloc.endswith(('algoritmovivo.com.br', 'mavix-ai.com.br')):
            f['links'].append(u)
    return f

def next_n(prefix):
    nums = [int(m.group(1)) for f in os.listdir(OUT) if (m := re.match(rf'{prefix}-?\w*-?(\d+)\.json$', f))]
    return max(nums, default=0) + 1

for site, dom in [('algo', 'algoritmovivo.com.br'), ('mavix', 'mavix-ai.com.br')]:
    st, _, xml = fetch(f'https://{dom}/sitemap.xml')
    urls = re.findall(r'<loc>(https?://[^<]+)</loc>', xml)
    results, links_graph, status_map = {}, {}, {}
    t0 = time.time()
    with cf.ThreadPoolExecutor(20) as ex:
        futs = {ex.submit(fetch, u): u for u in urls}
        for fu in cf.as_completed(futs):
            u = futs[fu]
            s, fin, h = fu.result()
            status_map[u] = s
            r = audit(u, s, fin, h)
            links_graph[u] = r.pop('links')
            results[u] = r
    # orfas: no sitemap mas ninguem linka (fora o proprio sitemap)
    linked = set()
    for ls in links_graph.values(): linked.update(ls)
    orphans = [u for u in urls if u.rstrip('/') not in {x.rstrip('/') for x in linked}]
    errs = {u: s for u, s in status_map.items() if s != 200}
    warns = sum(1 for r in results.values() if r['verdict'] == 'warn')
    crit = sum(1 for r in results.values() if r['verdict'] == 'fail')
    scores = [r['ai_search_health']['score'] for r in results.values() if 'ai_search_health' in r]
    n = next_n('audit-' + site)
    json.dump({'results': results}, open(rf'{OUT}\audit-{site}{n}.json', 'w', encoding='utf-16'), ensure_ascii=False)
    json.dump({'status': status_map, 'links': {u: len(l) for u, l in links_graph.items()}, 'orphans': orphans},
              open(rf'{OUT}\crawl-{site}{n}.json', 'w', encoding='utf-16'), ensure_ascii=False)
    print(f'== {dom}: {len(urls)} URLs em {round(time.time()-t0)}s')
    print(f'   erros HTTP: {len(errs)} | orfas: {len(orphans)} | warn: {warns} | fail: {crit}')
    print(f'   AI health: avg {round(sum(scores)/max(len(scores),1),1)} | min {min(scores, default=0)}')
    for u, s in list(errs.items())[:10]: print('   ERR', s, u)
    for u in orphans[:10]: print('   ORFA', u)
    cnt = {}
    for r in results.values():
        for x in r['findings']: cnt[x['area']] = cnt.get(x['area'], 0) + 1
    print('   findings por area:', dict(sorted(cnt.items(), key=lambda kv: -kv[1])))
