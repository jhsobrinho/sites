import urllib.request,json,sys
sys.stdout.reconfigure(encoding="utf-8")
slugs="saas-para-advocacia saas-para-imobiliarias saas-para-contabilidade saas-para-distribuidoras reativacao-de-clientes etiquetas-funil-whatsapp quando-saas-nao-resolve custo-api-whatsapp voz-e-texto-integrados seguranca-conta-whatsapp validar-ideia-microsaas".split()
urls=["https://noticias.voipsimples.com.br/artigos/%s.html"%s for s in slugs]+["https://noticias.voipsimples.com.br/artigos/","https://noticias.voipsimples.com.br/","https://noticias.voipsimples.com.br/sitemap.xml"]
body=json.dumps({"host":"noticias.voipsimples.com.br","key":"b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94","keyLocation":"https://noticias.voipsimples.com.br/b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94.txt","urlList":urls}).encode()
r=urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow",data=body,headers={"Content-Type":"application/json"}),timeout=30)
print("indexnow:",r.status,"|",len(urls),"urls")
