import re, json, os, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = r'F:\projetos_novos\sites\mavix\public'
files = []
for loc in ['en','es','it','pt']:
    for dp,_,fns in os.walk(os.path.join(base,loc)):
        files += [os.path.join(dp,fn) for fn in fns if fn.endswith('.html')]
files.append(os.path.join(base,'index.html'))
ok=0; err=[]
for f in files:
    h=open(f,encoding='utf-8').read()
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(m); ok+=1
        except Exception as e: err.append((f.split(chr(92))[-1],str(e)[:80]))
print('files:',len(files),'| jsonld ok:',ok,'| erros:',err[:5])
# count hreflang no head do en (deve ser 6)
h=open(os.path.join(base,'en','index.html'),encoding='utf-8').read()
head=h.split('</head>')[0]
print('head hreflang no /en/:', head.count('rel="alternate" hreflang'))
