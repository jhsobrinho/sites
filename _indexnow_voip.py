# -*- coding: utf-8 -*-
# IndexNow bulk voipsimples + BWT AddSite/VerifySite
import json, urllib.request, urllib.parse, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0'}
DOM = 'noticias.voipsimples.com.br'
KEY = 'b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94'

sm = urllib.request.urlopen(urllib.request.Request(f'https://{DOM}/sitemap.xml', headers=UA)).read().decode()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
body = json.dumps({'host': DOM, 'key': KEY,
                   'keyLocation': f'https://{DOM}/{KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                             headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    r = urllib.request.urlopen(req)
    print('IndexNow %d URLs -> %d' % (len(urls), r.status))
except urllib.error.HTTPError as e:
    print('IndexNow ->', e.code, e.read()[:200])

# BWT: AddSite + VerifySite
BWT = open(r'F:\projetos_novos\sites\.secrets\bwt-apikey.txt').read().strip()
def call(method, path, params=None, body=None):
    q = {'apikey': BWT}
    if params: q.update(params)
    req = urllib.request.Request('https://ssl.bing.com/webmaster/api.svc/json/%s?%s' % (path, urllib.parse.urlencode(q)),
                                 data=json.dumps(body).encode() if body else None,
                                 headers={'Content-Type': 'application/json'}, method=method)
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        return {'_http': e.code, '_body': e.read().decode()[:200]}

site = f'https://{DOM}/'
print('AddSite:', json.dumps(call('POST', 'AddSite', body={'siteUrl': site}), ensure_ascii=False)[:200])
print('VerifySite:', json.dumps(call('POST', 'VerifySite', body={'siteUrl': site}), ensure_ascii=False)[:200])
for s in call('GET', 'GetUserSites').get('d', []):
    print('  site:', s['Url'], '| verified:', s['IsVerified'])
print('quota:', json.dumps(call('GET', 'GetUrlSubmissionQuota', {'siteUrl': site}), ensure_ascii=False)[:200])
