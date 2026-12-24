#!/bin/bash
# Drip diario do VoipSimples Blog: +1 post por dia (publish_count.txt),
# rebuild do site eixo eixo e IndexNow do slug novo.
set -e
cd /opt/stacks/voipsimples/build
N=$(cat publish_count.txt)
TOTAL=$(python3 -c "
from _voipdata import POSTS
from _voipdata2 import POSTS2
from _voipdata3 import POSTS3
from _voipdata4 import POSTS4
from _voipdata5 import POSTS5
print(len(POSTS+POSTS2+POSTS3+POSTS4+POSTS5))")
if [ "$N" -ge "$TOTAL" ]; then echo "drip completo ($N/$TOTAL)"; exit 0; fi
N=$((N+1))
echo "$N" > publish_count.txt
SLUG=$(python3 -c "
from _voipdata import POSTS
from _voipdata2 import POSTS2
from _voipdata3 import POSTS3
from _voipdata4 import POSTS4
from _voipdata5 import POSTS5
ALL=POSTS+POSTS2+POSTS3+POSTS4+POSTS5
print(ALL[$N-1]['slug'])")
export VOIP_PUBLIC=/opt/stacks/voipsimples/public
python3 _voip_build.py >/dev/null 2>&1
CODE=$(curl -s -o /dev/null -w '%{http_code}' "https://api.indexnow.org/indexnow?url=https://noticias.voipsimples.com.br/artigos/${SLUG}.html&key=b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94")
echo "post $N/$TOTAL publicado: $SLUG (indexnow: $CODE)"
