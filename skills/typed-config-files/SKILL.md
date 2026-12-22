---
name: typed-config-files
description: "Configuration as typed file (Dhall/TOML/CUE/YAML), not env vars or flags. Use designing app/service/CLI config, choosing config format, reviewing .env sprawl, Dhall/Nix-style deployment config."
metadata:
  version: "2.0.0"
---

# Typed Config Files, Not Env

Config is a typed, versioned, reviewable file. Env vars are untyped strings scattered across shell, compose, CI, docs: no schema, no structure, no diff, typo fails at runtime deep in code. AI defaults to env + flags; refuse that default.

## Rule
1. **One config file per service/app**, in repo, reviewed like code. Whole shape visible in one place: server, DB, limits, features, paths. Same file shape dev/staging/prod, values differ.
2. **Env keeps only three jobs:** path to config file, secret injection (or secret file path), deployment identity the platform assigns (port/hostname it owns). Nothing else. If a value needs a default, validation, or documentation, it belongs in file, not env.
3. **Secrets never in config file in repo.** Config references secret by name/path; secret store / mounted file / env supplies value at runtime. Config shows structure, secret store holds value. Never log resolved config with secrets.
4. **Validate whole config at startup, fail fast.** Unknown key = error, missing required = error, wrong type/range/enum = error with field path. No silent default for dangerous values, no partial start. Print effective config (secrets redacted) on boot or via show-config command.
5. **No flag-per-setting CLI.** Flags select file/profile/action; settings live in file. Flag overrides, if any, are few, documented, and shown in effective config.

## Choose format by need, smallest first
Reference points: Zerodha Go services ship `config.sample.toml` -> `config.toml` (TOML only, boring). NammaYatri/Juspay use Dhall for large typed service config. Neither is fashion; each matches config size/computation.

**Tier 1 static, human-edited (default here)**
- **TOML:** app/service config default. Typed scalars, tables, comments, no indentation traps.
- **INI / properties:** tiny flat legacy config only. No nesting/types; outgrow fast.
- **KDL:** node/document config, structured, schema-able; niche tooling.
- **RON:** Rust-native config, enum/option faithful; Rust-only audience.
- **EDN:** Clojure data config; keywords/sets, Clojure-only audience.
- **HOCON:** JVM/Akka config, includes + substitution; JVM-only, env substitution creep risk.
- **JSONC/JSON5/HJSON:** JSON plus comments/trailing commas for editor/tool config. Still no schema.

**Tier 2 ecosystem-mandated (use when platform owns format)**
- **YAML:** Compose/K8s/existing schema same-to-same. Strict decode, unknown keys error, beware implicit typing (yes/no/on, octal).
- **JSON:** machine-generated interchange, not hand-edited. No comments.
- **XML / plist:** legacy/Apple/platform mandated only.
- **HCL:** HashiCorp infra (Terraform/Nomad/Consul/Vault). Blocks + expressions for infrastructure, not app config.

**Tier 3 programmable typed (config computed/shared/validated at scale)**
- **Dhall:** functional, total, no side effects, imports with integrity, renders JSON/YAML. Large multi-service config. Cost: syntax/tooling, compile time.
- **CUE:** types-as-values, constraints/unification, validates existing YAML/JSON, renders Compose/K8s. Steep, powerful.
- **Pkl (Apple):** classes/templates/constraints, codegen many languages, renders JSON/YAML/plist/properties. Familiar syntax, JVM heritage.
- **Nickel:** gradual typing + contracts + record merging, Nix-adjacent. Programmable and validated.
- **KCL:** Python-like, cloud-native/K8s, schema + OCI packages.
- **Jsonnet:** templating/generation (Google, Grafana Tanka), no types. Generation without validation is half a solution; pair with schema check.
- **Starlark:** Bazel build config, deterministic Python-like, frozen. Build rules, not runtime config.
- **Nix:** whole system/deployment reproducible expression. Heaviest, strongest.
- **Lua/JS/TS config:** full programming language as config = code execution, arbitrary side effects. Only inside sandboxed plugin systems with limits, never plain service config.

**Render rule:** Tier 3 source renders to Tier 1/2 target (JSON/YAML/TOML) in CI; rendered output diff reviewed, runtime reads simple format. Never make production boot depend on exotic evaluator when rendered file suffices.
- **.env:** local dev secret convenience only. Never production config system, never committed, never architecture.

## Shape common sense
- Group by subsystem, name units in field (timeoutSeconds, sizeBytes), enums not booleans-soup, durations/sizes parsed typed not bare numbers guessed.
- Defaults in code/schema documented once; example config in repo always valid and tested in CI (parse example + prod-shape fixture).
- Config change = code review + restart/reload semantics stated. Hot reload only if designed: validate new whole file, swap atomically, keep old on error.
- Per-environment files or overlays: base + small override, diff readable. No copying 500-line file per env to change 3 values.
- Dynamic runtime state (feature flags flipped live, tenant settings) is data in DB/admin, not config file. Config is deploy-time truth.

## Done check
- [ ] Fresh clone: one example config, app starts, effective config printed redacted
- [ ] Typo/unknown/missing/out-of-range: startup fails naming field, before serving
- [ ] Grep env usage: only config path, secrets, platform identity remain
- [ ] Secret rotation needs no config commit; config diff shows no secret
