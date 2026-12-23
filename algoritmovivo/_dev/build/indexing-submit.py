#!/usr/bin/env python3
# indexing-submit.py — notifica URLs ao Google via Indexing API
# (oficialmente p/ JobPosting/BroadcastEvent; p/ paginas comuns pode ser ignorado — sem custo tentar)
#
# Uso:
#   python indexing-submit.py https://site.com/pagina.html [outra.html ...]
#   python indexing-submit.py --from-file urls.txt          (uma URL por linha)
#   python indexing-submit.py --from-sitemap algoritmovivo/public/sitemap.xml
#
# Pre-req: conta de servico GCP com a Web Search Indexing API ativada e
# adicionada como PROPRIETARIA no Search Console de cada dominio.
# JSON da chave em: F:\projetos_novos\sites\.secrets\gcp-indexing.json
# (ou aponte com --key caminho.json)

import base64, io, json, re, sys, time, urllib.request, urllib.error
from pathlib import Path

DEFAULT_KEY = Path(r'F:\projetos_novos\sites\.secrets\gcp-indexing.json')
SCOPE = 'https://www.googleapis.com/auth/indexing'
TOKEN_URI = 'https://oauth2.googleapis.com/token'
API = 'https://indexing.googleapis.com/v3/urlNotifications:publish'
DELAY = 0.4  # seg entre requests (quota default: 200/dia)


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode()


def get_token(sa: dict) -> str:
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding
    now = int(time.time())
    header = {'alg': 'RS256', 'typ': 'JWT'}
    claim = {
        'iss': sa['client_email'],
        'scope': SCOPE,
        'aud': TOKEN_URI,
        'iat': now,
        'exp': now + 3600,
    }
    signing_input = b64url(json.dumps(header).encode()) + '.' + b64url(json.dumps(claim).encode())
    key = serialization.load_pem_private_key(sa['private_key'].encode(), password=None)
    sig = key.sign(signing_input.encode(), padding.PKCS1v15(), hashes.SHA256())
    jwt = signing_input + '.' + b64url(sig)
    body = ('grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer&assertion=' + jwt).encode()
    r = urllib.request.urlopen(urllib.request.Request(TOKEN_URI, data=body))
    return json.loads(r.read())['access_token']


def publish(token: str, url: str, ntype: str = 'URL_UPDATED') -> tuple:
    req = urllib.request.Request(
        API,
        data=json.dumps({'url': url, 'type': ntype}).encode(),
        headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'},
        method='POST',
    )
    try:
        r = urllib.request.urlopen(req)
        return r.status, r.read().decode()[:200]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]


def collect_urls(argv):
    urls = []
    if '--from-file' in argv:
        f = argv[argv.index('--from-file') + 1]
        urls += [l.strip() for l in io.open(f, encoding='utf-8') if l.strip().startswith('http')]
    if '--from-sitemap' in argv:
        f = argv[argv.index('--from-sitemap') + 1]
        urls += re.findall(r'<loc>(.*?)</loc>', io.open(f, encoding='utf-8').read())
    urls += [a for a in argv if a.startswith('http')]
    return urls


def main():
    argv = sys.argv[1:]
    key_path = argv[argv.index('--key') + 1] if '--key' in argv else DEFAULT_KEY
    urls = collect_urls(argv)
    if not urls:
        print('Nenhuma URL. Uso: indexing-submit.py <urls...|--from-file|--from-sitemap>')
        sys.exit(1)
    sa = json.loads(io.open(key_path, encoding='utf-8').read())
    token = get_token(sa)
    ok = fail = 0
    for u in urls:
        code, resp = publish(token, u)
        tag = 'OK ' if code == 200 else 'ERR'
        print(f'[{code}] {tag} {u}  {resp if code != 200 else ""}')
        ok += code == 200
        fail += code != 200
        time.sleep(DELAY)
        if code == 429:
            print('Quota esgotada — retente amanha.')
            break
    print(f'\n{ok} ok / {fail} erro(s) de {len(urls)} URLs')


if __name__ == '__main__':
    main()
