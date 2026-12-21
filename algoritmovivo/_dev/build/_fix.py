f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()
old = """'og:title" content="' + t["slug" + "_title"][loc] + '"' if slug + "_title" in t else 'og:title" content=""', h, count=1)"""
new = """'og:title" content="' + t["title"][loc] + '"', h, count=1)"""
assert old in h, 'nao achou'
h = h.replace(old, new)
open(f,'w',encoding='utf-8').write(h)
print('fix ok')
