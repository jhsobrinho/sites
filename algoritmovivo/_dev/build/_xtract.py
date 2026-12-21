import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
h = open(r'F:\projetos_novos\sites\mavix\public\index.html',encoding='utf-8').read()
h2 = re.sub(r'<script.*?</script>','',h,flags=re.S)
h2 = re.sub(r'<style.*?</style>','',h2,flags=re.S)
texts = re.findall(r'>([^<>{]+)<', h2)
texts = [t.strip() for t in texts if t.strip() and not t.strip().startswith('{')]
print(len(texts))
for t in texts[:80]: print(repr(t[:80]))
