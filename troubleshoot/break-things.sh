#!/usr/bin/env bash
set -u
IMG=localhost:5000/northwind/api:1.0.0
docker rm -f nw-report nw-batch nw-admin nw-worker >/dev/null 2>&1

echo "[1] deploying nw-report"
docker run -d --name nw-report --network northwind-net -e REDIS_HOST=redis-db "$IMG" >/dev/null

echo "[2] running nw-batch"
docker run -d --name nw-batch --memory 32m --memory-swap 32m python:3.12-slim \
  python -c "data = b'x' * (100 * 1024 * 1024); print('processed', len(data))" >/dev/null

echo "[3] deploying nw-admin"
docker run -d --name nw-admin --network northwind-net -e REDIS_HOST=redis \
  -p 127.0.0.1:8080:8000 "$IMG" >/dev/null 2>&1 || true

echo "[4] deploying nw-worker"
docker run -d --name nw-worker --network northwind-net -e REDIS_HOST=redis \
  "$IMG" gunicron -b 0.0.0.0:8000 app:app >/dev/null 2>&1 || true
echo "done"
