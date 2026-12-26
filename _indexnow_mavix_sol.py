# -*- coding: utf-8 -*-
import json, urllib.request
KEY='f99b15cff599f495ed6a94b3ce4d4925'; host='mavix-ai.com.br'
SLUGS=["whatsapp-chatbot","agente-de-ia","crm-embarcado","plataforma-omnichannel",
       "integracao-erp","sistemas-clinicas","telefonia-voip","voicebot"]
urls=['https://%s/solucoes/%s.html'%(host,s) for s in SLUGS]
for loc in ('en','es','it','pt','fr'):
    urls+=['https://%s/%s/solucoes/%s.html'%(host,loc,s) for s in SLUGS]
urls.append('https://%s/sitemap.xml'%host)
payload={'host':host,'key':KEY,'keyLocation':'https://%s/%s.txt'%(host,KEY),'urlList':urls}
req=urllib.request.Request('https://api.indexnow.org/indexnow',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
print(len(urls),'urls ->',urllib.request.urlopen(req,timeout=30).status)
