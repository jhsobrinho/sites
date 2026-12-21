f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()
old = '''if __name__ == "__main__":
    patch_br_home()
    for loc in LOCALES:'''
new = '''if __name__ == "__main__":
    for loc in LOCALES:'''
assert old in h; h = h.replace(old, new)
old2 = '''    build_es_lp()
    NEW_URLS.append("/es/lp/whatsapp/")
    print("geradas:", len(NEW_URLS) + 1, "(+home BR patcheada)")'''
new2 = '''    build_es_lp()
    NEW_URLS.append("/es/lp/whatsapp/")
    patch_br_home()
    print("geradas:", len(NEW_URLS) + 1, "(+home BR patcheada)")'''
assert old2 in h; h = h.replace(old2, new2)
open(f,'w',encoding='utf-8').write(h)
print('reorder ok')
