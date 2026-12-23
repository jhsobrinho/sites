# -*- coding: utf-8 -*-
# Gera relatorio HTML consolidado do seo-audit (algo + mavix)
import json, html, collections

def load(name):
    return json.load(open(rf'F:\projetos_novos\sites\_seo-audit\{name}', encoding='utf-16'))

def esc(x): return html.escape(str(x))

rows = []
summaries = []
for site, fname in [('algoritmovivo.com.br', 'audit-algo6.json'), ('mavix-ai.com.br', 'audit-mavix6.json')]:
    d = load(fname)
    res = d['results']
    n = len(res)
    passes = sum(1 for r in res.values() if r['verdict'] == 'pass')
    scores = [r.get('ai_search_health', {}).get('score', 0) for r in res.values()]
    summaries.append((site, n, passes, d.get('critical', 0),
                      round(sum(scores)/len(scores), 1), min(scores), max(scores)))
    for url, r in sorted(res.items(), key=lambda kv: kv[1].get('ai_search_health', {}).get('score', 999)):
        m = r['meta']
        ai = r.get('ai_search_health', {})
        finds = '; '.join(f"{f.get('severity','?')} {f.get('area','')}" for f in r.get('findings', [])) or '—'
        rows.append((site, url, r['verdict'], m.get('title_len',''), m.get('desc_len',''),
                     m.get('words',''), m.get('jsonld',''), m.get('links',''),
                     ai.get('score',''), finds))

out = ['<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>SEO Audit — 23/dez/2026</title>',
'<style>body{font-family:system-ui;margin:24px;background:#f8fafc;color:#0f172a}',
'h1{font-size:22px}h2{font-size:16px;margin-top:28px}',
'table{border-collapse:collapse;width:100%;background:#fff;font-size:12.5px}',
'th{background:#0f172a;color:#fff;text-align:left;padding:8px}td{padding:6px 8px;border-bottom:1px solid #e2e8f0}',
'tr:hover{background:#f1f5f9}.pass{color:#16a34a;font-weight:600}.score{font-weight:700}',
'.url{max-width:420px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}',
'.cards{display:flex;gap:16px;flex-wrap:wrap}.card{background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px 18px;min-width:200px}',
'.card b{display:block;font-size:26px}</style></head><body>',
'<h1>SEO Audit — algoritmovivo.com.br + mavix-ai.com.br <small style="color:#64748b">(execução 23/dez/2026, mercado pt)</small></h1>',
'<div class="cards">']
for site, n, p, crit, avg, lo, hi in summaries:
    out.append(f'<div class="card"><span>{esc(site)}</span><b>{p}/{n} pass</b>'
               f'<span>críticas: {crit} · ai_search médio {avg} (min {lo}, max {hi})</span></div>')
out.append('</div><h2>Detalhe por página (ordenado por menor ai_search_health)</h2>')
out.append('<table><tr><th>site</th><th>url</th><th>verdict</th><th>title</th><th>desc</th>'
           '<th>words</th><th>jsonld</th><th>links</th><th>ai_search</th><th>findings</th></tr>')
for site, url, v, tl, dl, w, j, l, s, f in rows:
    out.append(f'<tr><td>{esc(site.split(".")[0])}</td><td class="url" title="{esc(url)}"><a href="{esc(url)}">{esc(url.replace("https://",""))}</a></td>'
               f'<td class="pass">{esc(v)}</td><td>{esc(tl)}</td><td>{esc(dl)}</td><td>{esc(w)}</td>'
               f'<td>{esc(j)}</td><td>{esc(l)}</td><td class="score">{esc(s)}</td><td>{esc(f)}</td></tr>')
out.append('</table></body></html>')

path = r'F:\projetos_novos\sites\_seo-audit\relatorio-23dez.html'
open(path, 'w', encoding='utf-8').write('\n'.join(out))
print('gerado:', path)
