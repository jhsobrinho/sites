# -*- coding: utf-8 -*-
# For anchors that are icon-only (aria-label but no text/img-alt/title), add title=<aria-label>
# so Google has an anchor-text fallback. Only touches <a> tags.
import os, re

tag_re = re.compile(r'<a\s[^>]*>')
attr = lambda tag, name: (re.search(name + r'="([^"]*)"', tag) or [None, None])[1]

n_files = n_subs = 0
for site in ['algoritmovivo', 'mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root, _, fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html'): continue
            path = os.path.join(root, f)
            s = open(path, encoding='utf-8').read()
            changed = False
            def repl(m):
                global changed
                tag = m.group(0)
                al = attr(tag, 'aria-label')
                if al and 'title=' not in tag and 'aria-hidden' not in tag:
                    # icon-only anchors (svg inside, no text) get a title fallback
                    changed = True
                    return tag[:-1] + f' title="{al}">'
                return tag
            s2 = tag_re.sub(repl, s)
            if changed:
                open(path, 'w', encoding='utf-8').write(s2)
                n_files += 1
                n_subs += len([1 for m2 in tag_re.finditer(s) if attr(m2.group(0),'aria-label') and 'title=' not in m2.group(0)])
print(f'{n_subs} anchors titled in {n_files} files')
