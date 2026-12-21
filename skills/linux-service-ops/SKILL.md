---
name: linux-service-ops
description: "Run and debug Linux services: systemd units, logs, ports, permissions, Docker/Kubernetes, Nix. Use when a service will not start, stay up, or be reached."
metadata:
  version: "1.0.0"
---

# Linux Service Ops

1. Reproduce first: exact command, exact error. Read the unit/compose/manifest before changing it.
2. Check in order: process running, listening port, logs (`journalctl -u`, container logs), permissions and ownership, disk/memory, DNS and firewall, config actually loaded.
3. Fix the cause, smallest change. Restart policy, health check, and resource limits set deliberately, not copied.
4. Secrets from environment or secret store, never in unit files or images. Run as a non-root user where possible.
5. Prove it: service up after restart, health endpoint answers, logs clean, survives reboot if it must.
