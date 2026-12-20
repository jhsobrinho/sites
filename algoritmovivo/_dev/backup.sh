#!/bin/bash
# Backup diário dos sites estáticos — retenção de 30 dias
ts=$(date +%Y%m%d-%H%M)
for site in algoritmovivo mavix mavi; do
  [ -d /opt/stacks/$site/public ] && tar -czf /opt/backups/$site-$ts.tgz -C /opt/stacks/$site public
done
find /opt/backups -name "*.tgz" -mtime +30 -delete
