# -*- coding: utf-8 -*-
# GSC sitemaps.submit via SA — reenvia sitemap.xml de cada dominio pro Search Console
import json, time, urllib.request, urllib.parse, sys, io
import jwt
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = json.load(open(r'F:\projetos_novos\sites\.secrets\gcp-indexing.json'))
SCOPES = 'https://www.googleapis.com/auth/webmasters'   # full (sitemaps PUT exige)

def token():
    now = int(time.time())
    claims = {'iss': KEY['client_email'], 'scope': SCOPES, 'aud': KEY['token_uri'],
              'iat': now, 'exp': now + 3600}
    j = jwt.encode(claims, KEY['private_key'], algorithm='RS256')
    data = urllib.parse.urlencode({'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer',
                                   'assertion': j}).encode()
    r = urllib.request.urlopen(KEY['token_uri'], data=data, timeout=20)
    return json.loads(r.read())['access_token']

def call(tok, method, path):
    req = urllib.request.Request('https://www.googleapis.com/webmasters/v3' + path,
                                 method=method, headers={'Authorization': 'Bearer ' + tok})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read().decode()[:300]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]

tok = token(); print('token ok (scope=webmasters full)')
for dom in ['noticias.voipsimples.com.br', 'mavix-ai.com.br', 'algoritmovivo.com.br']:
    site = urllib.parse.quote('https://%s/' % dom, safe='')
    sm = urllib.parse.quote('https://%s/sitemap.xml' % dom, safe='')
    print('\n==', dom)
    # lista sitemaps conhecidos (GET) depois submete (PUT)
    print('  GET sitemaps:', call(tok, 'GET', '/sites/%s/sitemaps' % site))
    print('  PUT submit:', call(tok, 'PUT', '/sites/%s/sitemaps/%s' % (site, sm)))
