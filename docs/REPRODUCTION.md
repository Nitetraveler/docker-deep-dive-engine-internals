# Laboratory Reproduction Guide

Author: Tariq Hussain

## Prerequisites

- Dedicated Ubuntu 24.04 LTS instance
- Docker Engine 27.5.1
- Docker Compose plugin
- Git, curl, jq and Python 3
- Sufficient memory and disk space
- Available local application and registry ports

Use a disposable laboratory host. Several demonstrations
intentionally create failing containers and resource
exhaustion conditions.

## Task 1: Engine

Inspect Docker versions, REST API, containerd, runtime
processes and Overlay2 storage.

Configure live restore and json-file log rotation.

The validated daemon configuration is documented in
evidence/daemon-after-dns.json.

## Task 2: Images

Build the image layer demonstration:

    docker build -t layer-demo:1 layers

Inspect image history and filesystem changes.

Load the preserved image archive if required:

    docker load -i layers/layer-demo.tar

## Task 3: Isolation

Inspect PID, network and UTS namespaces and cgroup v2.

Demonstrate CPU, memory and PID limits on disposable
containers. The OOM test intentionally exceeds its
configured memory limit.

Review the Task 3 execution evidence before reproducing
resource exhaustion tests.

## Task 4: Application Build

Build the hardened application:

    docker build --build-arg APP_VERSION=1.0.0 \
      -t northwind/api:1.0.0 app

    docker build --build-arg APP_VERSION=1.1.0 \
      -t northwind/api:1.1.0 app

The intentionally insecure Dockerfile is included for
educational comparison. Do not use it in production.

The original synthetic secret and 50 MiB debug dump
are excluded from the published repository.

## Task 5: Registry

Create a persistent local registry:

    docker volume create registry-data

    docker run -d --name registry \
      --restart unless-stopped \
      -p 127.0.0.1:5000:5000 \
      -v registry-data:/var/lib/registry \
      registry:2.8.3

Tag and push both application versions:

    for VERSION in 1.0.0 1.1.0
    do
      docker tag northwind/api:$VERSION \
        localhost:5000/northwind/api:$VERSION
      docker push localhost:5000/northwind/api:$VERSION
    done

## Tasks 6 and 7: Deployment

The scripts/deploy-platform.sh helper recreates the
main application platform on a clean laboratory host.

Verify that the selected subnets and ports do not
conflict with existing infrastructure.

    bash scripts/deploy-platform.sh

Verify application connectivity:

    curl --noproxy '*' http://127.0.0.1:8080/

## Task 8: Troubleshooting

Review troubleshoot/break-things.sh and findings.md.

The incident script intentionally introduces failures.
Run it only on the dedicated laboratory deployment.

## Compose Challenge

After building and pushing the registry images:

    docker compose -f compose/compose.yaml up -d --wait

    curl --noproxy '*' http://127.0.0.1:9080/

Verify service isolation and persistent Redis data.

Remove the challenge deployment when finished:

    docker compose -f compose/compose.yaml down -v

The -v option deletes the challenge volumes.

## Final Validation

    ./validate.sh

The full validator additionally requires the specific
isolation, backup and troubleshooting demonstration
containers and artifacts described in the execution
evidence.

The deployment helper alone is not a replacement for
all eight laboratory tasks.

## Graphics Regeneration

Install python3-matplotlib and python3-pil, then run:

    python3 portfolio/source/generate_graphics.py
