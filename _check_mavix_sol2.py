import io,re,glob,os
f=r"F:\projetos_novos\sites\mavix\public\es\solucoes\whatsapp-chatbot.html"
h=io.open(f,encoding="utf-8").read()
print("=== nav links ===")
for m in re.finditer(r'nav__link[^>]*>([^<]*)<|dropdown__item" href="([^"]+)"',h): print(m.group(0)[:110])
print("=== hreflang ===")
print(len(re.findall(r'rel="alternate" hreflang',h)))
print("=== canonical ==="); print(re.search(r'rel="canonical"[^>]+',h).group(0))
print("=== h1/crumb ===")
print(re.search(r'<h1>([^<]+)</h1>',h).group(1))
print("=== hrefs ===")
for m in sorted(set(re.findall(r'href="([^"]+)"',h))):
    if 'solucoes' in m or 'blog' in m or 'live' in m or m.startswith('../') or m.startswith('/es') or m=='/': print(m)
print("=== leftover pt nodes ===")
for m in re.finditer(r'>([^<>]{12,})<',h):
    t=m.group(1).strip()
    if any(w in t for w in ("atendimento","você","seu ","sua ","empresa","cliente")): print("?",t[:90])
