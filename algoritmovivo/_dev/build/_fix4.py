f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()
old = '''def _head_home(h, loc, L):
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')'''
new = '''def _head_home(h, loc, L):
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'\\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)'''
assert old in h
h = h.replace(old, new)
open(f,'w',encoding='utf-8').write(h)
print('head fix ok')
