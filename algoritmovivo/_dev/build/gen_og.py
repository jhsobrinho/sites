#!/usr/bin/env python3
# Gera og-images 1200x630 no estilo da marca (gradiente + título + domínio).
# Uso: docker run --rm -v <og_dir>:/out -v /tmp/gen_og.py:/gen_og.py python:3.12-slim sh -c "pip -q install pillow && apt-get -qq update && apt-get -qq -y install fonts-dejavu-core && python /gen_og.py <algo|mavix>"
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = "/out"
W, H = 1200, 630
SITE = sys.argv[1] if len(sys.argv) > 1 else "algo"

SETS = {
    "algo": {
        "domain": "algoritmovivo.com.br",
        "c2": (14, 169, 222),
        "accent": (126, 231, 255),
        "pages": {
            "blog-ia-para-clinicas.png": ("IA para clínicas:", "performance de atendimento", "Resposta em segundos, agenda cheia"),
            "blog-ia-na-contabilidade.png": ("IA na contabilidade:", "cobra e responde sozinha", "Documentos e prazos no automático"),
            "blog-ia-para-revendas-de-veiculos.png": ("IA para revendas", "de veículos", "Responda o lead antes do concorrente"),
            "blog-ia-para-lanchonetes-pizzarias.png": ("IA para lanchonetes", "e pizzarias", "Pedido direto no WhatsApp"),
            "blog-ia-reducao-custos-funcionarios.png": ("Reduza o custo", "com atendimento", "IA no volume, gente no que converte"),
            "blog-escala-6x1-custos-pessoal.png": ("Fim da escala 6x1:", "como se preparar", "Custos com pessoal sob controle"),
            "blog-ia-para-estetica-e-saloes.png": ("IA para estética", "e salões", "Agenda cheia sem tocar no celular"),
            "blog-ia-para-petshops.png": ("IA para", "petshops", "Banho, tosa e recompra no automático"),
            "blog-ia-para-dentistas.png": ("IA para", "dentistas", "Cadeira sem buraco na agenda"),
            "blog-ia-para-academias.png": ("IA para", "academias", "Matrícula, renovação e resgate"),
            "blog-ia-para-autopecas.png": ("IA para", "autopeças", "\"Tem a peça?\" em segundos"),
            "blog-atender-leads-olx-revendas.png": ("Lead da OLX morre", "em 5 minutos", "Responda antes do concorrente"),
            "blog-omnichannel-na-pratica.png": ("Omnichannel", "na prática", "WhatsApp, IG, OLX e LinkedIn numa caixa"),
            "live.png": ("Mavix Live:", "dados de TikTok LIVE", "Rankings, doadores e vendas ao vivo"),
            "calculadora.png": ("Calculadora:", "IA × custo de equipe", "Simule a economia por mês"),
        },
    },
    "mavix": {
        "domain": "mavix-ai.com.br",
        "c2": (32, 174, 132),
        "accent": (126, 240, 200),
        "pages": {
            "blog.png": ("Blog Mavi:", "IA no atendimento", "Guias por setor e por custo"),
            "blog-ia-para-clinicas.png": ("IA para clínicas:", "atendimento em segundos", "Agenda cheia com a Mavi"),
            "blog-ia-na-contabilidade.png": ("IA na contabilidade:", "cobra e responde sozinha", "A Mavi cuida dos prazos"),
            "blog-ia-para-revendas-de-veiculos.png": ("IA para revendas", "de veículos", "Lead respondido em segundos"),
            "blog-ia-para-lanchonetes-pizzarias.png": ("IA para lanchonetes", "e pizzarias", "Pedido direto no WhatsApp"),
            "blog-ia-reducao-custos-funcionarios.png": ("Redução de custos", "com atendimento", "Volume com a IA, custo fixo"),
            "blog-escala-6x1-custos-pessoal.png": ("Escala 6x1:", "custo com pessoal", "A Mavi protege sua operação"),
            "blog-ia-para-estetica-e-saloes.png": ("IA para estética", "e salões", "A Mavi enche a agenda"),
            "blog-ia-para-petshops.png": ("IA para", "petshops", "Agenda e recompra automáticas"),
            "blog-ia-para-dentistas.png": ("IA para", "dentistas", "Cadeira sem buraco"),
            "blog-ia-para-academias.png": ("IA para", "academias", "Capta, resgata e renova"),
            "blog-ia-para-autopecas.png": ("IA para", "autopeças", "\"Tem a peça?\" em segundos"),
            "blog-atender-leads-olx-revendas.png": ("Lead da OLX morre", "em 5 minutos", "A Mavi responde em segundos"),
            "blog-omnichannel-na-pratica.png": ("Omnichannel", "na prática", "Todos os canais numa caixa só"),
            "live.png": ("Mavix Live:", "dados de TikTok LIVE", "Rankings, doadores e vendas ao vivo"),
            "calculadora.png": ("Calculadora:", "economia com a Mavi", "Simule sua operação em números"),
        },
    },
}

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def gradient(w, h, c2, c1=(7, 21, 38)):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for x in range(w):
        c = lerp(c1, c2, x / w)
        for y in range(h):
            px[x, y] = c
    return img

def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def accents(w, h):
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse([w - 420, -180, w + 180, 420], fill=(255, 255, 255, 14))
    od.ellipse([w - 260, 300, w + 120, 680], fill=(255, 255, 255, 10))
    return ov

cfg = SETS[SITE]
os.makedirs(OUT, exist_ok=True)
fb = font(64)
fs = font(30)
fd = font(24)

for name, (l1, l2, sub) in cfg["pages"].items():
    img = gradient(W, H, cfg["c2"]).convert("RGBA")
    img.alpha_composite(accents(W, H))
    d = ImageDraw.Draw(img)
    x, y = 80, 200
    d.text((x, y), l1, font=fb, fill=(255, 255, 255))
    y += 80
    d.text((x, y), l2, font=fb, fill=cfg["accent"])
    y += 110
    d.text((x, y), sub, font=fs, fill=(200, 220, 235))
    d.text((x, H - 90), cfg["domain"], font=fd, fill=(150, 200, 220))
    img.convert("RGB").save(os.path.join(OUT, name), "PNG", optimize=True)
    print(name)
print("ok")
