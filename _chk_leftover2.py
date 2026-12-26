import io,re,glob
bad=[]
for f in glob.glob(r"F:\projetos_novos\sites\mavix\public\*\solucoes\*.html"):
    loc=f.split("mavix")[1].split("\\")[2]
    h=io.open(f,encoding="utf-8").read()
    for m in re.finditer(r'>([^<>]{8,})<',h):
        t=m.group(1).strip()
        if loc=="en" and re.search(r'\b(você|atendimento|negócio|histórico|conversão|fila de espera|rela|demon|por que|quem|com o|para o)\b',t): bad.append((loc,f.split("\\")[-1],t[:70]))
        if loc=="es" and re.search(r'\b(você|atendimento|negócio|histórico)\b',t): bad.append((loc,f.split("\\")[-1],t[:70]))
        if loc=="it" and re.search(r'\b(você|atendimento|negócio|histórico)\b',t): bad.append((loc,f.split("\\")[-1],t[:70]))
        if loc=="fr" and re.search(r'\b(você|atendimento|negócio|histórico)\b',t): bad.append((loc,f.split("\\")[-1],t[:70]))
        if loc=="pt" and re.search(r'\b(você|celular|equipe\b|ligação|ligações)\b',t): bad.append((loc,f.split("\\")[-1],t[:70]))
print(len(bad))
for b in bad[:40]: print(b)
