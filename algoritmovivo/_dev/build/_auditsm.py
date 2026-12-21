import re, os, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def url_for(site, path):
    rel = os.path.relpath(path, site['root']).replace('\\','/')
    if rel == 'index.html': return site['base'] + '/'
    if rel.endswith('/index.html'): return site['base'] + '/' + rel[:-len('index.html')]
    return site['base'] + '/' + rel

for site in [
    {'name':'algo','root':r'F:\projetos_novos\sites\algoritmovivo\public','base':'https://algoritmovivo.com.br'},
    {'name':'mavix','root':r'F:\projetos_novos\sites\mavix\public','base':'https://mavix-ai.com.br'},
]:
    ondisk = set()
    for dp,_,fns in os.walk(site['root']):
        for fn in fns:
            if fn.endswith('.html'):
                p = os.path.join(dp,fn)
                rel = os.path.relpath(p, site['root']).replace('\\','/')
                if rel in ('404.html','admin.html','google8d61c26464f293d2.html') or 'google' in fn:
                    continue
                ondisk.add(url_for(site,p))
    sm = open(os.path.join(site['root'],'sitemap.xml'),encoding='utf-8').read()
    insm = set(re.findall(r'<loc>([^<]+)</loc>', sm))
    missing = sorted(ondisk - insm)
    extra = sorted(insm - ondisk)
    print(f"== {site['name']}: disco={len(ondisk)} sitemap={len(insm)}")
    for u in missing: print('   FALTA NO SITEMAP:', u)
    for u in extra: print('   NO SITEMAP SEM ARQUIVO:', u)
