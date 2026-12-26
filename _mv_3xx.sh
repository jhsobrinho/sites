echo "=== 301 ==="
docker logs mavix --since 24h 2>/dev/null | grep ' 301 ' | tail -n 10
echo "=== bots 404 (ultimos) ==="
docker logs mavix --since 24h 2>/dev/null | grep ' 404 ' | tail -n 15
