# Docker Deep Dive I

## Engine Internals, Images, Networking, Storage and Operations

- **Author:** Tariq Hussain
- **Completion date:** 2 December 2026
- **Platform:** Ubuntu 24.04 LTS
- **Docker Engine:** 27.5.1
- **Technical validation:** 37/37 passed (100%)
- **Additional challenge:** PASS

![Executive Dashboard](portfolio/summary/25-executive-dashboard.png)

## Project Overview

This hands-on DevOps engineering project implements a
containerized Northwind Analytics application while exploring
Docker engine internals, OCI runtimes, Linux isolation,
image optimization, private registries, networking,
persistent storage, runtime security and operational
troubleshooting.

The project includes an imperative Docker deployment and
a declarative Docker Compose implementation.

## Application Architecture

![Application Architecture](portfolio/architecture/06-network.png)

The application consists of:

- Nginx reverse proxy
- Two Flask and Gunicorn API replicas
- Redis shared counter with persistent storage
- Local Docker image registry
- Isolated Docker bridge networks
- Hardened container runtime configurations

## Technical Validation

| Task | Technical domain | Passed | Failed |
|---|---|---:|---:|
| 1 | Docker engine internals | 4 | 0 |
| 2 | Images and layers | 2 | 0 |
| 3 | Namespaces and cgroups | 3 | 0 |
| 4 | Image building and hardening | 5 | 0 |
| 5 | Private registry | 2 | 0 |
| 6 | Docker networking | 3 | 0 |
| 7 | Storage and runtime hardening | 13 | 0 |
| 8 | Operations and troubleshooting | 5 | 0 |
| Total | Original validator | 37 | 0 |

![Validation Results](portfolio/analytics/09-validation.png)

The additional Docker Compose challenge was also completed
successfully.

## Docker Engine Internals

![Engine Architecture](portfolio/architecture/01-engine.png)

The laboratory demonstrates Docker CLI communication,
Docker Engine, containerd, OCI runtime components,
Overlay2 storage and live restore.

## Image Engineering

![Image Engineering](portfolio/architecture/04-build.png)

The application uses a multi-stage Docker build with
isolated Python dependencies, a non-root runtime user,
filtered build context and an HTTP healthcheck.

![Image Sizes](portfolio/analytics/10-image-sizes.png)

The hardened image is approximately 139 MB and meets
the original requirement of less than 250 MB.

The final naive image measurement reflects a rebuild
after the introduction of .dockerignore. Original
insecure-build evidence is retained separately.

## Container Security

![Runtime Security](portfolio/security/17-runtime-hardening.png)

Implemented API runtime controls include:

- Non-root UID 10001
- Read-only root filesystem
- All Linux capabilities dropped
- No new privileges
- Temporary writable filesystem
- 256 MiB memory limit
- 0.5 CPU quota
- PID limit
- Application healthchecks

## Private Registry

![Registry Workflow](portfolio/architecture/05-registry.png)

Two versioned application images were pushed to the local
registry. Immutable digest-based deployment was verified.

![Registry Layer Reuse](portfolio/analytics/11-registry-layers.png)

Both versions contained eight layers, with four shared
layers observed during comparison.

## Networking

![Network Security](portfolio/security/20-network-security.png)

The laboratory demonstrates Docker embedded DNS,
network aliases, network isolation, multi-network
containers and loopback-bound published ports.

An AWS DNS search-domain compatibility issue was resolved
through Docker daemon configuration without modifying
the original validator.

## Persistent Storage and Recovery

![Backup Restoration](portfolio/analytics/12-backup-restore.png)

Redis persistence was verified across container
recreation. A backup archive was restored into a
separate named volume and the restored counter matched
the original value exactly.

## Operational Troubleshooting

![Incident Response](portfolio/security/23-incidents.png)

Four intentionally introduced incidents were diagnosed
and resolved:

| Incident | Root cause | Resolution |
|---|---|---|
| nw-report | Incorrect Redis hostname | Corrected DNS name |
| nw-batch | Insufficient memory | Increased memory limit |
| nw-admin | Published port conflict | Changed port to 8082 |
| nw-worker | Incorrect executable name | Restored valid command |

Detailed findings are available in
[troubleshoot/findings.md](troubleshoot/findings.md).

## Docker Compose Challenge

![Compose Architecture](portfolio/architecture/08-compose.png)

The Compose implementation provides two API replicas,
frontend and internal backend networks, Redis persistence,
health-based startup dependencies and hardened API services.

![Compose Persistence](portfolio/analytics/13-compose-persistence.png)

The Redis counter remained at six after deployment
recreation and incremented to seven on the next request.

## Repository Structure

| Directory | Purpose |
|---|---|
| app/ | Application source and Dockerfiles |
| layers/ | Image layer demonstrations and saved archive |
| proxy/ | Nginx configuration |
| compose/ | Declarative Compose challenge |
| backup/ | Redis backup archive |
| bin/ | Operational helper scripts |
| troubleshoot/ | Incident reproduction and findings |
| evidence/ | Sanitized execution evidence |
| reports/ | Actual measured JSON reports |
| docs/ | Reproduction and operational documentation |
| scripts/ | Reproduction helpers |
| portfolio/ | 30 professional graphics and generator |

## Documentation

- [Reproduction Guide](docs/REPRODUCTION.md)
- [Security and Operations](docs/SECURITY-OPERATIONS.md)
- [Validation and Evidence](docs/VALIDATION.md)
- [Portfolio Gallery](portfolio/README.md)

## Validation

The original validator is preserved as validate.sh.

Run it against the fully deployed imperative lab:

    ./validate.sh

Recorded final result:

    Result: 37 passed, 0 failed

The validator requires the running lab environment.
Historical evidence remains available after cleanup.

## Author

**Tariq Hussain**

This repository documents practical laboratory work.
The completion record is a self-authored portfolio
record, not an externally issued certification.

![Completion Record](portfolio/summary/30-completion-certificate.png)
