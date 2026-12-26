import io,re,sys
f=r"F:\projetos_novos\sites\mavix\public\llms-full.txt"
lf=io.open(f,encoding="utf-8").read()
i=lf.find("Source: https://mavix-ai.com.br/blog/automacao-whatsapp-como-funciona.html")
sys.stdout.reconfigure(encoding="utf-8")
print(repr(lf[i-500:i+120]))
