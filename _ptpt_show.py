import io,re,sys
sys.stdout.reconfigure(encoding="utf-8")
src=open(r"F:\projetos_novos\sites\_ptpt_meta.py",encoding="utf-8-sig").read()
ns={}; exec(src.split("FIELDS =")[0],ns)
fix=ns["fix"]
for p in [r"F:\projetos_novos\sites\mavix\public\pt\blog\ia-portugues-do-cliente.html",
          r"F:\projetos_novos\sites\algoritmovivo\public\pt\blog\ia-na-contabilidade.html",
          r"F:\projetos_novos\sites\mavix\public\pt\solucoes\whatsapp-chatbot.html",
          r"F:\projetos_novos\sites\algoritmovivo\public\pt\index.html",
          r"F:\projetos_novos\sites\mavix\public\pt\blog\envios-em-massa-whatsapp.html"]:
    h=io.open(p,encoding="utf-8").read()
    print("="*20,p[-55:])
    for pat in [r'<meta name="description" content="(.*?)"',r'<h1[^>]*>(.*?)</h1>',r'<title>(.*?)</title>']:
        m=re.search(pat,h,re.S)
        if m:
            t=m.group(1); n=fix(t)
            if t!=n: print(" -",t[:140]); print(" +",n[:140])
