import io, re, os, html

SITES = r'F:\projetos_novos\sites'

def shorten_title(t, brand):
    suffix = ' | ' + brand
    limit = 60 - len(suffix)  # 43 algo / 53 mavi
    if len(t) <= 60:
        return t
    # main = antes do ultimo separador de marca
    for sep in [' — Blog ', ' — ' + brand, ' | ' + brand, ' — ']:
        if sep in t:
            main = t.rsplit(sep, 1)[0].strip()
            break
    else:
        main = t
    if len(main) > limit:
        for sep in [' — ', ': ', ' – ']:
            if sep in main:
                cand = main.split(sep)[0].strip()
                if len(cand) <= limit:
                    main = cand
                    break
        if len(main) > limit:
            main = main[:limit].rsplit(' ', 1)[0].rstrip(',;:—–-')
    return main + suffix

def shorten_desc(d):
    if len(d) <= 155:
        return d
    cut = d[:152]
    # corta no fim de frase ou palavra
    for end in ['. ', '! ', '? ']:
        idx = cut.rfind(end)
        if idx > 60:
            return cut[:idx+1]
    return cut.rsplit(' ', 1)[0].rstrip(',;:—–-') + '…'

changed = []
for site, brand in [('algoritmovivo','Algoritmo Vivo'), ('mavix','Mavi')]:
    base = SITES + '\\' + site + r'\public'
    for root, dirs, files in os.walk(base):
        for f in files:
            if not f.endswith('.html'): continue
            fp = os.path.join(root, f)
            s = io.open(fp, encoding='utf-8').read()
            s0 = s

            # ---- title ----
            m = re.search(r'<title>(.*?)</title>', s, re.S)
            if m:
                t = html.unescape(m.group(1).strip())
                if len(t) > 60:
                    nt = shorten_title(t, brand)
                    s = s.replace(m.group(0), '<title>'+html.escape(nt)+'</title>', 1)

            # ---- description ----
            m = re.search(r'<meta name="description" content="([^"]*)"', s)
            if m:
                d = html.unescape(m.group(1))
                if len(d) > 155:
                    nd = shorten_desc(d)
                    s = s.replace(m.group(0), '<meta name="description" content="'+html.escape(nd)+'"', 1)

            # ---- twitter cards ----
            if 'name="twitter:card"' not in s:
                # pega og:title/desc/image ou fallbacks
                ot = re.search(r'property="og:title" content="([^"]*)"', s)
                od = re.search(r'property="og:description" content="([^"]*)"', s)
                oi = re.search(r'property="og:image" content="([^"]*)"', s)
                tt = ot.group(1) if ot else (m.group(1) if m else brand)
                td = od.group(1) if od else tt
                ti = oi.group(1) if oi else 'https://' + ('algoritmovivo.com.br' if site=='algoritmovivo' else 'mavix-ai.com.br') + '/assets/img/og-image.png'
                block = ('<meta name="twitter:card" content="summary_large_image" />\n'
                         '  <meta name="twitter:title" content="'+tt+'" />\n'
                         '  <meta name="twitter:description" content="'+td+'" />\n'
                         '  <meta name="twitter:image" content="'+ti+'" />')
                if '<meta name="twitter:' in s:
                    pass
                elif '<meta property="og:image"' in s:
                    s = re.sub(r'(<meta property="og:image"[^>]*/>)', r'\1\n  '+block, s, count=1)
                else:
                    s = s.replace('</head>', '  '+block+'\n</head>', 1)
            elif 'name="twitter:title"' not in s:
                # completa card incompleto
                ot = re.search(r'property="og:title" content="([^"]*)"', s)
                od = re.search(r'property="og:description" content="([^"]*)"', s)
                oi = re.search(r'property="og:image" content="([^"]*)"', s)
                md = re.search(r'<meta name="description" content="([^"]*)"', s)
                tt = ot.group(1) if ot else brand
                td = od.group(1) if od else (md.group(1) if md else tt)
                ti = oi.group(1) if oi else 'https://' + ('algoritmovivo.com.br' if site=='algoritmovivo' else 'mavix-ai.com.br') + '/assets/img/og-image.png'
                extra = ('<meta name="twitter:title" content="'+tt+'" />\n'
                         '  <meta name="twitter:description" content="'+td+'" />\n'
                         '  <meta name="twitter:image" content="'+ti+'" />')
                s = re.sub(r'(<meta name="twitter:card"[^>]*/>)', r'\1\n  '+extra, s, count=1)

            if s != s0:
                io.open(fp,'w',encoding='utf-8',newline='').write(s)
                changed.append(site+'/'+os.path.relpath(fp, base))
print('paginas alteradas:', len(changed))
for c in changed[:15]: print(' ', c)
