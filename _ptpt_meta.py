# -*- coding: utf-8 -*-
# pt-PT nos metas (title/desc/h1/og) das paginas /pt/ — diferencia de pt-BR
# onde o vocabulario legitimo difere. Uso: _ptpt_meta.py [--apply]
import io,os,re,sys
sys.stdout.reconfigure(encoding="utf-8")

# ordenado: frases longas primeiro, depois lexema (word boundary, case-aware)
PAIRS = [
 ("corretoras de seguros","mediadoras de seguros"),
 ("corretora de seguros","mediadora de seguros"),
 ("escolas de idiomas","escolas de línguas"),
 ("escola de idiomas","escola de línguas"),
 ("móveis planejados","móveis por medida"),
 ("móvel planejado","móvel por medida"),
 ("revendas de veículos","stands de automóveis"),
 ("revenda de veículos","stand de automóveis"),
 ("oficinas mecânicas","oficinas auto"),
 ("oficina mecânica","oficina auto"),
 ("estética e salões","estética e salões de beleza"),
 ("do golpe","da burla"),
 ("um golpe","uma burla"),
 ("o golpe","a burla"),
 ("no golpe","na burla"),
 ("contabilidades","empresas de contabilidade"),
 ("faltas em consultas","faltas a consultas"),
 ("faltas em consulta","faltas a consultas"),
 ("lanchonetes","snack-bares"),
 ("lanchonete","snack-bar"),
 ("petshops","lojas de animais"),
 ("petshop","loja de animais"),
 ("academias","ginásios"),
 ("academia","ginásio"),
 ("autopeças","peças auto"),
 ("ópticas","óticas"),
 ("óptica","ótica"),
 ("buffets","bufetes"),
 ("buffet","bufete"),
 ("contadores","contabilistas"),
 ("contador","contabilista"),
 ("advocacia","advogados"),
 ("automatização","automatização"),
 ("automação","automatização"),
 ("omnichannel","omnicanal"),
 ("templates","modelos"),
 ("template","modelo"),
 ("usuários","utilizadores"),
 ("usuário","utilizador"),
 ("gerenciamento","gestão"),
 ("gerenciar","gerir"),
 ("atendimento ao cliente","apoio ao cliente"),
 ("atendimento ao clientes","apoio aos clientes"),
 ("atendimento","apoio ao cliente"),
 ("embarcado","integrado"),
 ("embarcada","integrada"),
 ("cardápio","ementa"),
 ("cardápios","ementas"),
 ("aplicativo","aplicação"),
 ("aplicativos","aplicações"),
 ("celulares","telemóveis"),
 ("celular","telemóvel"),
 ("equipes","equipas"),
 ("equipe","equipa"),
 ("treinamento","formação"),
 ("cadastramento","registo"),
 ("cadastro","registo"),
 ("cadastrar","registar"),
 ("golpes","burlas"),
 ("golpe","burla"),
 ("telas","ecrãs"),
 ("tela","ecrã"),
 (r"\btimes\b","equipas"),
 (r"\btime\b","equipa"),
 (r"\bPDV\b","POS"),
]

def fix(s):
    out = s
    for a,b in PAIRS:
        if "\\" in a:
            out = re.sub(a,b,out)
            continue
        pat = re.compile(re.escape(a), re.IGNORECASE)
        def rep(m, b=b, a=a):
            src = m.group(0)
            if src.isupper(): return b.upper()
            if src[0].isupper(): return b[0].upper()+b[1:]
            return b
        out = pat.sub(rep,out)
    return out

FIELDS = [
 (re.compile(r'<title>(.*?)</title>',re.S), '<title>%s</title>'),
 (re.compile(r'(<meta name="description" content=")(.*?)(")'), '%s%s%s'),
 (re.compile(r'(<meta property="og:title" content=")(.*?)(")'), '%s%s%s'),
 (re.compile(r'(<meta property="og:description" content=")(.*?)(")'), '%s%s%s'),
 (re.compile(r'(<meta name="twitter:title" content=")(.*?)(")'), '%s%s%s'),
 (re.compile(r'(<meta name="twitter:description" content=")(.*?)(")'), '%s%s%s'),
 (re.compile(r'(<h1[^>]*>)(.*?)(</h1>)',re.S), '%s%s%s'),
]

apply = "--apply" in sys.argv
roots = [r"F:\projetos_novos\sites\mavix\public\pt",
         r"F:\projetos_novos\sites\algoritmovivo\public\pt"]
changed=0; scanned=0
for root in roots:
    for dp,_,fns in os.walk(root):
        for fn in fns:
            if not fn.endswith(".html"): continue
            scanned+=1
            p=os.path.join(dp,fn)
            h=io.open(p,encoding="utf-8").read(); orig=h
            for rgx,fmt in FIELDS:
                def rf(m,fmt=fmt):
                    inner=m.group(2) if m.lastindex>=3 else m.group(1)
                    if m.lastindex>=3:
                        return fmt % (m.group(1), fix(m.group(2)), m.group(3))
                    return fmt % fix(m.group(1))
                h=rgx.sub(rf,h,count=1)
            if h!=orig:
                changed+=1
                rel=os.path.relpath(p,r"F:\projetos_novos\sites")
                t1=re.search(r'<title>(.*?)</title>',orig,re.S).group(1)
                t2=re.search(r'<title>(.*?)</title>',h,re.S).group(1)
                if t1!=t2: print(("FIX " if apply else "DIFF ")+rel[-60:]); print("   -",t1[:95]); print("   +",t2[:95])
                else: print(("FIX " if apply else "DIFF ")+rel[-60:]+"  (meta/h1 only)")
                if apply: io.open(p,"w",encoding="utf-8").write(h)
print("scanned",scanned,"| changed",changed,"| apply:",apply)
