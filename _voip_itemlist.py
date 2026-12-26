# -*- coding: utf-8 -*-
import io,sys
sys.stdout.reconfigure(encoding="utf-8")
p=r"F:\projetos_novos\sites\voipsimples\public\artigos\index.html"
h=io.open(p,encoding="utf-8").read()
h=h.replace('''        "@type": "ListItem",
        "@type": "ListItem",
        "position": 52,''','''        "@type": "ListItem",
        "position": 52,''')
assert '"numberOfItems": 52,' in h
h=h.replace('"numberOfItems": 52,','"numberOfItems": 53,')
old='''        "url": "https://noticias.voipsimples.com.br/artigos/reforma-tributaria-empresas-tech.html",
        "name": "Reforma tributária adiada pra março: o que muda na conta de quem vende software e tecnologia"
      }
    ]'''
assert old in h
new='''        "url": "https://noticias.voipsimples.com.br/artigos/reforma-tributaria-empresas-tech.html",
        "name": "Reforma tributária adiada pra março: o que muda na conta de quem vende software e tecnologia"
      },
      {
        "@type": "ListItem",
        "position": 53,
        "url": "https://noticias.voipsimples.com.br/artigos/custo-de-um-atendente.html",
        "name": "Quanto custa um atendente: a conta completa (salário é só o começo)"
      }
    ]'''
h=h.replace(old,new)
io.open(p,"w",encoding="utf-8",newline="\n").write(h)
import json,re
ld=re.search(r'<script type="application/ld\+json">(.*?)</script>',h,re.S).group(1)
d=json.loads(ld); print("numberOfItems:",d["mainEntity"]["numberOfItems"],"| items:",len(d["mainEntity"]["itemListElement"]))
