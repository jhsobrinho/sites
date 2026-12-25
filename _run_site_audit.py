# -*- coding: utf-8 -*-
import subprocess, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
SCRIPT = r'C:\Users\monit\.agents\skills\seo-suite\scripts\site_audit.py'
site = sys.argv[1]          # algo|mavix
urls_file = sys.argv[2]
out_json = sys.argv[3]
export_dir = sys.argv[4]
urls = [l.strip() for l in open(urls_file, encoding='utf-8') if l.strip() and not l.startswith('#')]
r = subprocess.run(['python', SCRIPT] + urls + ['--json', '--export-dir', export_dir],
                   capture_output=True, text=True, encoding='utf-8', errors='replace')
open(out_json, 'w', encoding='utf-8').write(r.stdout)
sys.stderr.write(r.stderr[-3000:])
print(site, 'exit', r.returncode, '| json bytes:', len(r.stdout))
