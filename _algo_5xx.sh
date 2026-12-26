docker logs algoritmovivo --since 24h 2>/dev/null | grep -oE '"[^"]*" [0-9]{3}' | awk '{print $NF}' | sort | uniq -c | sort -rn | head -8
