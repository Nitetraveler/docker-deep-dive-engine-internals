# Northwind Incident Investigation

**Author: Tariq Hussain**

| Container | Symptom | Evidence (command + key output) | Root cause | Fix |
|---|---|---|---|---|
| nw-report | HTTP 503 despite healthy liveness | wget returned 503; docker inspect showed REDIS_HOST=redis-db | Incorrect Redis service hostname | Recreate with REDIS_HOST=redis |
| nw-batch | Process terminated | docker inspect: exit=137, oom=true, memory=33554432 | 32 MiB memory limit insufficient for 100 MiB allocation | Increase memory and memory-swap to 256 MiB |
| nw-admin | Container startup failure | docker inspect reported bind conflict; ss confirmed port 8080 occupied | Existing proxy already owns port 8080 | Publish on 127.0.0.1:8082 |
| nw-worker | Container startup failure | docker inspect reported gunicron executable error | Typographical error in command override | Remove override and use image default CMD |

## Evidence

Original diagnostic output is retained in evidence/task8-incident-diagnostics.txt.
Broken container metadata is retained in evidence/task8-broken-containers.json.
Recovery verification is retained in evidence/task8b-final.log.
