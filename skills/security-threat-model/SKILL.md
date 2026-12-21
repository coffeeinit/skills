---
name: security-threat-model
description: "Threat-model a system or change: assets, trust boundaries, attackers, abuse cases, mitigations. Use for auth, isolation, sandboxes, secrets, exposed data, or new external surface."
metadata:
  version: "1.0.0"
---

# Security Threat Model

1. Assets: data, credentials, compute, money, reputation. Name where each lives.
2. Boundaries: every place untrusted input or a lower-privilege actor crosses in: network, files, IPC, plugins, DB, admin UI.
3. Attackers and abuse: who, what they gain, cheapest path. Include accidents: leaked DB file, key in repo, debug endpoint.
4. For each path: existing control, gap, fix. Prefer removing surface over adding checks. Least privilege, fail closed, secrets never in repo/logs.
5. Verify: try the abuse case or write the test that proves it blocked. List residual risk plainly.
