f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()

old_t = '''def _t(html, dicts, loc):
    # 1) text nodes exatos  2) raw pass p/ strings longas (attrs, JSON-LD)
    for d in dicts:
        for pt, tr in d.items():
            if not isinstance(tr, dict) or loc not in tr:
                continue
            html = html.replace(">" + pt + "<", ">" + tr[loc] + "<")
    for d in dicts:
        for pt, tr in d.items():
            if not isinstance(tr, dict) or loc not in tr:
                continue
            if len(pt) >= 25:
                html = html.replace(pt, tr[loc])
    return html'''

new_t = '''def _t(html, dicts, loc):
    # 1) text nodes (whitespace flexivel)  2) raw pass p/ strings longas (attrs, JSON-LD)
    for d in dicts:
        for pt, tr in sorted(d.items(), key=lambda kv: -len(kv[0])):
            if not isinstance(tr, dict) or loc not in tr:
                continue
            pat = re.compile(">(\\\\s*)" + re.escape(pt) + "(\\\\s*)<")
            html = pat.sub(lambda m: ">" + m.group(1) + tr[loc] + m.group(2) + "<", html)
    for d in dicts:
        for pt, tr in d.items():
            if not isinstance(tr, dict) or loc not in tr:
                continue
            if len(pt) >= 25:
                html = html.replace(pt, tr[loc])
    return html'''

assert old_t in h, 'nao achou _t'
h = h.replace(old_t, new_t)
h = h.replace('_switch(h, "br", 0)', '_switch(h, "", 0)')
open(f,'w',encoding='utf-8').write(h)
print('ok')
