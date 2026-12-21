f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()

old = '''    h = re.sub(r'(<a href="#contato" class="btn btn--primary nav__cta">[^<]*</a>)',
               r'\\1 ' + nav, h, count=1)'''
new = '''    h = re.sub(r'(<a [^>]*nav__cta[^>]*>[^<]*</a>)',
               r'\\1 ' + nav, h, count=1)'''
assert old in h, 'switch regex'
h = h.replace(old, new)

old2 = '''    # links: solucoes/blog/ferramentas ficam em PT (prefixo ../../../ ja correto p/ /es/lp/whatsapp/)
    h = _t(h, [HOME_T, LP_T], "es")'''
new2 = '''    # links: solucoes/blog/ferramentas ficam em PT (prefixo ../../../ ja correto p/ /es/lp/whatsapp/)
    nav, foot = lang_switcher("es")
    h = h.replace('</header>', nav + '\\n</header>', 1)
    h = h.replace('<span>Feito com 💚 por', foot + '\\n          <span>Feito com 💚 por', 1)
    h = _t(h, [HOME_T, LP_T], "es")'''
assert old2 in h, 'es lp'
h = h.replace(old2, new2)
open(f,'w',encoding='utf-8').write(h)
print('ok')
