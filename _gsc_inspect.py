# -*- coding: utf-8 -*-
# GSC URL Inspection via SA (teste-jambonz-tts, owner) — census de indexacao
import json, time, urllib.request, urllib.parse, re, sys, io, os
import concurrent.futures as cf
import jwt

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = json.load(open(r'F:\projetos_novos\sites\.secrets\gcp-indexing.json'))
SCOPES = 'https://www.googleapis.com/auth/webmasters.readonly'
UA = {'User-Agent': 'Mozilla/5.0'}

def token():
    now = int(time.time())
    claims = {'iss': KEY['client_email'], 'scope': SCOPES, 'aud': KEY['token_uri'],
              'iat': now, 'exp': now + 3600}
    j = jwt.encode(claims, KEY['private_key'], algorithm='RS256')
    data = urllib.parse.urlencode({'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer',
                                   'assertion': j}).encode()
    r = urllib.request.urlopen(KEY['token_uri'], data=data, timeout=20)
    return json.loads(r.read())['access_token']

def inspect(tok, url, site):
    body = json.dumps({'inspectionUrl': url, 'siteUrl': site, 'languageCode': 'pt-BR'}).encode()
    req = urllib.request.Request('https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',
                                 data=body, headers={'Authorization': 'Bearer ' + tok,
                                                     'Content-Type': 'application/json'})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        d = json.loads(r.read())
        res = d.get('inspectionResult', {}).get('indexStatusResult', {})
        return url, res.get('verdict', '?'), res.get('coverageState', '?'), res.get('lastCrawlTime', '')
    except urllib.error.HTTPError as e:
        return url, 'HTTP%d' % e.code, e.read().decode()[:200], ''
    except Exception as e:
        return url, 'ERR', str(e)[:120], ''

def sitemap_urls(dom):
    xml = urllib.request.urlopen(urllib.request.Request('https://%s/sitemap.xml' % dom, headers=UA), timeout=20).read().decode()
    return re.findall(r'<loc>(https?://[^<]+)</loc>', xml)

if __name__ == '__main__':
    tok = token()
    print('token ok')
    for dom in ['algoritmovivo.com.br', 'mavix-ai.com.br']:
        site = 'https://%s/' % dom
        urls = sitemap_urls(dom)
        res = []
        with cf.ThreadPoolExecutor(8) as ex:
            for out in ex.map(lambda u: inspect(tok, u, site), urls):
                res.append(out)
        cnt = {}
        for u, v, c, t in res:
            cnt[v] = cnt.get(v, 0) + 1
        print('\n== %s: %d URLs ==' % (dom, len(urls)), cnt)
        notok = [r for r in res if r[1] != 'PASS']
        for u, v, c, t in notok[:40]:
            print('   ', v, '|', c[:90], '|', u.replace('https://%s' % dom, ''))
        out = '_seo-audit/gsc-inspect-%s.json' % ('algo' if 'algoritmo' in dom else 'mavix')
        json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('   ->', out)
