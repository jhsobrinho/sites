import sys,io,os
sys.path.insert(0,r"F:\projetos_novos\sites\algoritmovivo\_dev\build")
from i18n_dict import HOME_T,POST_T
need=["CRM","Copilot","Fale com a gente","Início","Institucional","Privacidade","Calculadora","Termos de uso","Ferramentas",
"Gerador de link WhatsApp","Gerador de QR code","Mensagem de cobrança","Mensagens prontas","Confirmação de consulta","Calculadora de inadimplência",
"Plataforma de atendimento com IA e omnichannel para empresas que querem vender mais e atender melhor.",
"Usamos cookies para medir acessos e melhorar o site, em conformidade com a LGPD. Veja nossa","Política de Privacidade","Recusar","Aceitar",
"Todos os direitos reservados","Omnichannel","Telefonia VoIP","Integração ERP","Sistemas de clínicas",
"Funil de vendas dentro da Mavi","Todos os canais em um só lugar","Pedido direto","Lead em segundos","Agenda cheia",
"Atendimento em segundos","IA × custo de equipe","Operação protegida","Funil + follow-up","Cobrança automática","Retenção de aluno",
"A IA que opera no sistema","Agenda e paciente integrados","A conversa com dado real","Canais juntos","Balcão digital","Cadeira sem buraco",
"Conecta no sistema da clínica","A recepção que nunca dorme","O cenário completo no blog","A IA que atende a ligação","Ligação + mensagem na mesma fila","Cada ligação vira histórico",
"A mesma IA no WhatsApp","Voz + texto na mesma fila","O canal onde o cliente já está",
"Delivery","Revendas","Salões","Pizzarias",
"Falar no WhatsApp","Abrir menu"]
miss=[n for n in need if n not in HOME_T]
print("MISSING:",miss)
# slugs blog i18n existentes
print("POST_T slugs:",sorted(POST_T.keys()))
# quais posts linkados nas solucoes existem no POST_T
import re,glob
linked=set()
for f in glob.glob(r"F:\projetos_novos\sites\mavix\public\solucoes\*.html"):
    h=io.open(f,encoding="utf-8").read()
    linked.update(re.findall(r'\.\./blog/([a-z0-9-]+)\.html',h))
print("blog links nas solucoes:",sorted(linked))
print("com i18n:",sorted(linked&set(POST_T)))
print("sem i18n (-> blog index):",sorted(linked-set(POST_T)))
