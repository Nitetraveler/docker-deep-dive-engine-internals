#!/usr/bin/env bash
set -euo pipefail

LAB="$(cd "$(dirname "$0")/.." && pwd)"
IMG=localhost:5000/northwind/api:1.0.0

docker image inspect "$IMG" >/dev/null

docker network create \
    --subnet 172.30.0.0/24 \
    --gateway 172.30.0.1 northwind-net

docker network create \
    --subnet 172.31.0.0/24 \
    --gateway 172.31.0.1 mgmt-net

docker volume create redis-data

docker run -d \
    --name redis \
    --hostname redis \
    --network northwind-net \
    --restart unless-stopped \
    --memory 256m \
    --memory-swap 256m \
    -v redis-data:/data \
    redis:7.2-alpine \
    redis-server --appendonly yes

for NAME in api1 api2
do
    docker run -d \
        --name "$NAME" \
        --hostname "$NAME" \
        --network northwind-net \
        --network-alias api \
        -e REDIS_HOST=redis \
        --read-only \
        --tmpfs /tmp:rw,noexec,nosuid,size=16m \
        --cap-drop ALL \
        --security-opt no-new-privileges:true \
        --memory 256m \
        --memory-swap 256m \
        --cpus .5 \
        --pids-limit 100 \
        --restart unless-stopped \
        "$IMG"
done

docker run -d \
    --name proxy \
    --network northwind-net \
    --restart unless-stopped \
    -p 127.0.0.1:8080:80 \
    -v "$LAB/proxy/conf.d:/etc/nginx/conf.d:ro" \
    nginx:1.27-alpine

docker run -d \
    --name toolbox \
    --network mgmt-net \
    alpine:3.20 sleep infinity

docker network connect northwind-net toolbox

echo "Main application platform deployed."
echo "Verify healthchecks before running validation."
