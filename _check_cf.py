# -*- coding: utf-8 -*-
import urllib.request, ssl, socket, json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120'}

for dom in ['algoritmovivo.com.br', 'mavix-ai.com.br']:
    print('=' * 10, dom)
    # DNS: resolve pra IP Cloudflare?
    ips = sorted({ai[4][0] for ai in socket.getaddrinfo(dom, 443)})
    cf = any(ip.startswith(('104.', '172.6', '172.7', '198.41', '162.15', '188.114', '141.101', '108.162', '190.93', '197.234', '173.245')) for ip in ips)
    print('DNS ->', ', '.join(ips), '| Cloudflare:', cf)
    r = urllib.request.urlopen(urllib.request.Request('https://%s/' % dom, headers=UA), timeout=20)
    h = dict(r.headers)
    print('  status:', r.status, '| server:', h.get('server'), '| cf-ray:', h.get('cf-ray'))
    print('  h3:', h.get('alt-svc'), '| cache:', h.get('cf-cache-status'))
    # robots (sem prepend CF)
    rb = urllib.request.urlopen(urllib.request.Request('https://%s/robots.txt' % dom, headers=UA), timeout=15).read().decode()
    print('  robots: Content-Signal=', 'Content-Signal' in rb, '| BEGIN CF Managed=', 'BEGIN Cloudflare Managed' in rb)
    # www redirect
    r2 = urllib.request.urlopen(urllib.request.Request('https://www.%s/' % dom, headers=UA), timeout=15)
    print('  www ->', r2.geturl())
    # http->https
    try:
        r3 = urllib.request.urlopen(urllib.request.Request('http://%s/' % dom, headers=UA), timeout=15)
        print('  http ->', r3.status, r3.geturl())
    except Exception as e:
        print('  http ERR', e)
    # TLS version
    ctx = ssl.create_default_context()
    with socket.create_connection((dom, 443), timeout=10) as s:
        with ctx.wrap_socket(s, server_hostname=dom) as ss:
            print('  TLS:', ss.version(), '| cert CN:', dict(x[0] for x in ss.getpeercert()['subject'])['commonName'])
    # security.txt / header hardening
    print('  headers: hsts=', h.get('strict-transport-security'), '| cf-cache bg=', h.get('cf-cache-status'))
