# Security and Operations

Author: Tariq Hussain

## Security Controls

The API runs as UID 10001 with a read-only root
filesystem, dropped Linux capabilities, no new
privileges and bounded CPU, memory and PID resources.

The application build excludes synthetic secrets and
unnecessary debug files.

## Network Controls

Published application and registry ports bind to
loopback. Docker bridge networks provide separation.

The Compose backend is an internal network.

These controls demonstrate laboratory hardening.
They do not establish production-grade security or
replace authentication, TLS and vulnerability scanning.

## DNS Compatibility

The AWS host DNS search suffix caused short-name
resolution to fail in temporary Alpine containers.

An explicit Docker DNS search override was tested
before applying the daemon-level dns-search setting.

Live restore preserved running container processes.
Healthchecks recovered before final validation.

The daemon-wide setting may affect other workloads
and should not be applied blindly to shared hosts.

## Persistence

Redis uses named volumes and append-only persistence.

Backup restoration was verified using a separate volume.
The live and restored counter values both equaled 10.

## Incident Management

Four application incidents were diagnosed using
container inspection, logs, DNS tests, resource
metadata and published-port checks.

See troubleshoot/findings.md.

## Operational Limitations

The private registry is a local laboratory registry
without production authentication or TLS configuration.

The application is a demonstration counter service.

The pinned software versions reproduce the laboratory
requirements and are not a claim of current security
patch compliance.

## Evidence Privacy

Published execution evidence may contain redactions.
Raw evidence is retained separately on the lab host.

Intentional secret fixtures, personal credentials and
temporary debug dumps must not be published.
