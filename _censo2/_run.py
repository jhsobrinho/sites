import subprocess,sys
S=r"C:\Users\monit\.agents\skills\seo-suite\scripts"
D="F:/projetos_novos/sites/_censo2/"
site=sys.argv[1]
urls=[l.strip() for l in open(D+site+"_urls.txt",encoding="utf-8") if l.strip()]
r=subprocess.run([sys.executable,S+r"\site_audit.py","--json"]+urls,capture_output=True)
open(D+site+"_audit.json","wb").write(r.stdout)
sys.stderr.write(r.stderr.decode("utf-8","replace")[-1500:])
print("audited",len(urls))
