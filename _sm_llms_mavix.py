# -*- coding: utf-8 -*-
import io,re,os,sys,json
sys.path.insert(0,r"F:\projetos_novos\sites\algoritmovivo\_dev\build")
import gen_mavix_i18n as G
from mavix_i18n_p_solucoes import S_META
PUB=r"F:\projetos_novos\sites\mavix\public"; SITE="https://mavix-ai.com.br"
SLUGS=["whatsapp-chatbot","agente-de-ia","crm-embarcado","plataforma-omnichannel",
       "integracao-erp","sistemas-clinicas","telefonia-voip","voicebot"]
LOCS=list(G.LOCALES)
def alt_block(slug,loc=""):
    out=['<xhtml:link rel="alternate" hreflang="pt-BR" href="%s/solucoes/%s.html"/>'%(SITE,slug)]
    for l in LOCS:
        out.append('<xhtml:link rel="alternate" hreflang="%s" href="%s/%s/solucoes/%s.html"/>'%(G.LOCALES[l]["lang"],SITE,l,slug))
    out.append('<xhtml:link rel="alternate" hreflang="x-default" href="%s/solucoes/%s.html"/>'%(SITE,slug))
    return "\n".join(out)

# ---------- sitemap ----------
f=os.path.join(PUB,"sitemap.xml"); sm=io.open(f,encoding="utf-8").read()
today="2025-12-27"
added=0
for slug in SLUGS:
    # add alternates to existing pt-BR entry if missing
    pat='<url><loc>%s/solucoes/%s.html</loc><lastmod>%s</lastmod>\n</url>'%(SITE,slug,"2025-12-24")
    if pat in sm:
        sm=sm.replace(pat,'<url><loc>%s/solucoes/%s.html</loc><lastmod>%s</lastmod>\n%s\n</url>'%(SITE,slug,"2025-12-24",alt_block(slug)),1); added+=1
    for loc in LOCS:
        u='%s/%s/solucoes/%s.html'%(SITE,loc,slug)
        if '<loc>%s</loc>'%u not in sm:
            entry='<url><loc>%s</loc><lastmod>%s</lastmod>\n%s\n</url>'%(u,today,alt_block(slug))
            sm=sm.replace('</url>\n</urlset>','</url>\n'+entry+'\n</urlset>',1)
            if entry not in sm: sm=sm.replace('</urlset>',entry+'\n</urlset>',1)
            added+=1
io.open(f,"w",encoding="utf-8").write(sm)
print("sitemap entries touched:",added,"total urls:",sm.count("<url>"))

# ---------- llms.txt ----------
LT=os.path.join(PUB,"llms.txt"); t=io.open(LT,encoding="utf-8").read()
SEC_LABEL={"en":"Solutions","es":"Soluciones","it":"Soluzioni","pt":"Soluções","fr":"Solutions"}
sec_names={"en":"English — en/","es":"Español — es/","it":"Italiano — it/","pt":"Português-PT — pt/","fr":"Français — fr/"}
for loc in LOCS:
    if '/%s/solucoes/whatsapp-chatbot.html'%(loc) in t: continue
    label=SEC_LABEL[loc]
    bullets="".join('- [%s](%s/%s/solucoes/%s.html): %s\n'%(S_META[s]["name"][loc],SITE,loc,s,S_META[s]["ogdesc"][loc]) for s in SLUGS)
    block='- **%s**:\n%s'%(label,bullets)
    # acha fim da secao ### deste locale = proximo "### " ou "## "
    si=t.index('### '+sec_names[loc])
    nxt=t.find('### ',si+5); nxt2=t.find('\n## ',si+5)
    end=min(x for x in (nxt,nxt2) if x>0)
    t=t[:end]+block+t[end:]
io.open(LT,"w",encoding="utf-8").write(t)
print("llms.txt done")

# ---------- llms-full.txt ----------
LF=os.path.join(PUB,"llms-full.txt")
lf=io.open(LF,encoding="utf-8").read() if os.path.exists(LF) else ""
def page_text(path):
    h=io.open(path,encoding="utf-8").read()
    art=re.search(r'<article class="servico-prose">(.*?)</article>',h,re.S)
    body=art.group(1) if art else ""
    body=re.sub(r'<aside.*?</aside>','',body,flags=re.S)
    body=re.sub(r'<[^>]+>','\n',body)
    body="\n".join(l.strip() for l in body.splitlines() if l.strip())
    return body
out=[]
for loc in LOCS:
    for slug in SLUGS:
        p=os.path.join(PUB,loc,"solucoes",slug+".html")
        h=io.open(p,encoding="utf-8").read()
        title=re.sub(r'<title>([^<]*)</title>',r'\1',re.search(r'<title>[^<]*</title>',h).group(0))
        h1=re.search(r'<h1>([^<]+)</h1>',h).group(1)
        out.append("---\n\n## %s\nSource: %s/%s/solucoes/%s.html\n\n# %s\n\n%s\n"%(title,SITE,loc,slug,h1,page_text(p)))
add="".join(out)
if '/en/solucoes/whatsapp-chatbot.html' not in lf:
    lf=lf.rstrip()+"\n\n"+add+"\n"
    io.open(LF,"w",encoding="utf-8").write(lf)
    print("llms-full +%d secoes"%len(out))
else: print("llms-full ja tinha")
