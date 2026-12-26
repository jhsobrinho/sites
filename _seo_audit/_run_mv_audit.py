import subprocess,sys
urls=[l.strip() for l in open(r"F:\projetos_novos\sites\_seo_audit\mavix_urls.txt",encoding="utf-8") if l.strip()]
r=subprocess.run([sys.executable,r"C:\Users\monit\.agents\skills\seo-suite\scripts\site_audit.py","--json"]+urls,capture_output=True)
open(r"F:\projetos_novos\sites\_seo_audit\mavix_audit.json","wb").write(r.stdout)
sys.stderr.write(r.stderr.decode("utf-8","replace")[-3000:])
print("done",len(urls))
