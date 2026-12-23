<p align="center">
  <a href="https://github.com/coffeeinit/skills/actions">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/github/ci/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=dark">
      <source media="(prefers-color-scheme: light)" srcset="https://shieldcn.dev/github/ci/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=light">
      <img alt="CI status" src="https://shieldcn.dev/github/ci/coffeeinit/skills.svg?variant=secondary&size=sm">
    </picture>
  </a>
  <a href="https://github.com/coffeeinit/skills/releases">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/github/release/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=dark">
      <source media="(prefers-color-scheme: light)" srcset="https://shieldcn.dev/github/release/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=light">
      <img alt="Latest release" src="https://shieldcn.dev/github/release/coffeeinit/skills.svg?variant=secondary&size=sm">
    </picture>
  </a>
  <a href="https://github.com/coffeeinit/skills">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/github/license/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=dark">
      <source media="(prefers-color-scheme: light)" srcset="https://shieldcn.dev/github/license/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=light">
      <img alt="License" src="https://shieldcn.dev/github/license/coffeeinit/skills.svg?variant=secondary&size=sm">
    </picture>
  </a>
  <a href="https://github.com/coffeeinit/skills/stargazers">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/github/stars/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=dark">
      <source media="(prefers-color-scheme: light)" srcset="https://shieldcn.dev/github/stars/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=light">
      <img alt="Stars" src="https://shieldcn.dev/github/stars/coffeeinit/skills.svg?variant=secondary&size=sm">
    </picture>
  </a>
  <a href="https://github.com/coffeeinit/skills/commits">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://shieldcn.dev/github/last-commit/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=dark">
      <source media="(prefers-color-scheme: light)" srcset="https://shieldcn.dev/github/last-commit/coffeeinit/skills.svg?variant=secondary&size=sm&amp;mode=light">
      <img alt="Last commit" src="https://shieldcn.dev/github/last-commit/coffeeinit/skills.svg?variant=secondary&size=sm">
    </picture>
  </a>
</p>

<h1 align="center">skills</h1>

<p align="center">
  A hand-curated collection of 103 agent skills for systems engineering, research, and agent workflows.
</p>

---

## What is this?

A personal skill library by [Janarthanan S](https://www.linkedin.com/in/blacklovertech) (Black Lover Tech). Each skill is a folder with a `SKILL.md` (YAML frontmatter plus instructions) that an agent loads when the task matches. Skills work in Claude Code, Cowork and Cursor-style agents that read the `SKILL.md` format.

## Install

This repo is both a skill collection and a plugin package. The 103 skills live in `skills/`; plugin manifests only wrap them for agent tools that install plugins as one unit.

**Claude Code (plugin):**

```text
/plugin marketplace add coffeeinit/skills
/plugin install syseng@coffeeinit
```

Plugin skills are namespaced, for example `/syseng:code-review`.

**Cursor (plugin):** install from the marketplace entry in `.cursor-plugin/marketplace.json`, or add this repo as a plugin source. The Cursor manifest is `.cursor-plugin/plugin.json`.

**Plain skills (no plugin):**

```bash
git clone https://github.com/coffeeinit/skills.git
```

Copy the skills you want into your agent's skills folder:

```bash
# Claude Code (all projects)
cp -r skills/skills/* ~/.claude/skills/

# Claude Code (one project)
cp -r skills/skills/code-review .claude/skills/
```

Skills tagged **manual** set `disable-model-invocation: true`: the agent never triggers them on its own, you call them by name (for example `/swarm`).

## Skills

Each skill keeps its version in its frontmatter as `metadata.version`. The tables show the version of each skill.

### Engineering

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`check-agent-compatibility`](skills/check-agent-compatibility/SKILL.md) | Repo compatibility pass: startup, validation, docs reliability | Auto-trigger | 1.0.0 |
| [`code-review`](skills/code-review/SKILL.md) | Review a PR or diff for security, performance, correctness and error handling. | `/code-review <PR URL, diff, or file path>` | 1.0.0 |
| [`create-skill`](skills/create-skill/SKILL.md) | Create or revise a skill: tight trigger, lean detail, tested | Auto-trigger | 1.0.0 |
| [`database-migrations`](skills/database-migrations/SKILL.md) | Expand-migrate-contract, backfill, rollback | Auto-trigger | 1.0.0 |
| [`debug`](skills/debug/SKILL.md) | Structured debugging: reproduce, isolate, diagnose, fix. | `/debug <error message or problem description>` | 1.0.0 |
| [`deploy-checklist`](skills/deploy-checklist/SKILL.md) | Pre-deployment checklist covering CI, migrations, flags and rollback triggers. | `/deploy-checklist [service or release name]` | 1.0.0 |
| [`documentation`](skills/documentation/SKILL.md) | Write READMEs, API docs, runbooks and onboarding guides. | `/documentation` or auto | 1.0.0 |
| [`fix-ci`](skills/fix-ci/SKILL.md) | Find failing PR checks, inspect logs, apply focused fixes | Auto-trigger | 1.0.0 |
| [`fuzzing`](skills/fuzzing/SKILL.md) | Fuzzing and property tests for parsers and protocols | Auto-trigger | 1.0.0 |
| [`incident-response`](skills/incident-response/SKILL.md) | Triage an incident, draft status updates, write a blameless postmortem. | `/incident-response <incident description or alert>` | 1.0.0 |
| [`linux-service-ops`](skills/linux-service-ops/SKILL.md) | systemd, logs, ports, permissions, containers | Auto-trigger | 1.0.0 |
| [`no-prose`](skills/no-prose/SKILL.md) | Replace enforceable prose rules with code, types, lints, tests | `/no-prose` (manual) | 1.0.0 |
| [`observability`](skills/observability/SKILL.md) | Logs, metrics, traces that answer production questions | Auto-trigger | 1.0.0 |
| [`principle-fix-root-causes`](skills/principle-fix-root-causes/SKILL.md) | Fix the first place the system went wrong, not the symptom | `/principle-fix-root-causes` (manual) | 1.0.0 |
| [`principle-migrate-callers-then-delete-legacy-apis`](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Migrate callers and delete the old API in the same wave | `/principle-migrate-callers-then-delete-legacy-apis` (manual) | 1.0.0 |
| [`principle-sequence-verifiable-units`](skills/principle-sequence-verifiable-units/SKILL.md) | Small units, each ending in a verifiable state | `/principle-sequence-verifiable-units` (manual) | 1.0.0 |
| [`principle-test-behavior-not-implementation`](skills/principle-test-behavior-not-implementation/SKILL.md) | Assert observable behavior, not internals | `/principle-test-behavior-not-implementation` (manual) | 1.0.0 |
| [`reflect`](skills/reflect/SKILL.md) | Mine finished work for durable skill improvements | `/reflect` (manual) | 1.0.0 |
| [`release-packaging`](skills/release-packaging/SKILL.md) | Version, changelog, publish, verify fresh install | Auto-trigger | 1.0.0 |
| [`delivery`](skills/delivery/SKILL.md) | Deliver as bundle, patch, or full zip — right format for what user has | Auto-trigger | 1.0.0 |
| [`research-build-log`](skills/research-build-log/SKILL.md) | Honest public build log: claim, evidence, what is not yet | Auto-trigger | 1.0.0 |
| [`reverse-engineering`](skills/reverse-engineering/SKILL.md) | Identify, map, and verify binary/protocol behavior | Auto-trigger | 1.0.0 |
| [`security-threat-model`](skills/security-threat-model/SKILL.md) | Assets, boundaries, attackers, abuse cases, mitigations | Auto-trigger | 1.0.0 |
| [`syseng-mode`](skills/syseng-mode/SKILL.md) | Router: picks the smallest set of syseng skills for a task | `/syseng-mode` (manual) | 1.0.0 |
| [`system-design`](skills/system-design/SKILL.md) | Design or evaluate a system, API or data model, and record decisions as ADRs (merged with the old `architecture` skill). | `/system-design <system, decision, or proposal>` or auto | 1.0.0 |
| [`tech-debt`](skills/tech-debt/SKILL.md) | Identify, categorize and prioritize technical debt. | `/tech-debt` or auto | 1.0.0 |
| [`testing-strategy`](skills/testing-strategy/SKILL.md) | Design test strategies and test plans across the testing pyramid. | `/testing-strategy` or auto | 1.0.0 |
| [`cli-for-agents`](skills/cli-for-agents/SKILL.md) | Design or review CLIs agents can run reliably: flags, layered `--help` with examples, pipelines, dry-run, idempotency. | `/cli-for-agents` or auto | 1.0.0 |
| [`tdd`](skills/tdd/SKILL.md) | Failing test first, then the fix, when there is a cheap local test target. | `/tdd` (manual) | 1.0.0 |
| [`typescript-best-practices`](skills/typescript-best-practices/SKILL.md) | TypeScript patterns for `.ts` / `.tsx` work, with a patterns reference. | `/typescript-best-practices` (manual) | 1.0.0 |
| [`standup`](skills/standup/SKILL.md) | Turn recent commits, PRs and tickets into a yesterday/today/blockers update. | `/standup [yesterday \| today \| blockers]` | 1.0.0 |
| [`code-mode`](skills/code-mode/SKILL.md) | Run all tests and checks from one script. | `/code-mode` or auto | 1.0.0 |

### Systems Design

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`allocation-race-common-sense`](skills/allocation-race-common-sense/SKILL.md) | Prevent races when many users claim one resource. | `/allocation-race-common-sense` or auto | 2.1.0 |
| [`graphql-api-hardening`](skills/graphql-api-hardening/SKILL.md) | Set limits, authorization and safe caching for GraphQL APIs. | `/graphql-api-hardening` or auto | 1.0.0 |
| [`rules-without-dsl`](skills/rules-without-dsl/SKILL.md) | Write business rules without a new DSL. | `/rules-without-dsl` or auto | 1.0.0 |
| [`scale-with-common-sense`](skills/scale-with-common-sense/SKILL.md) | Add infrastructure only when measurements show the need. | `/scale-with-common-sense` or auto | 1.1.0 |
| [`sharded-embedded-store`](skills/sharded-embedded-store/SKILL.md) | Divide an SQLite store into shards, not a distributed database. | `/sharded-embedded-store` or auto | 1.0.0 |
| [`typed-config-files`](skills/typed-config-files/SKILL.md) | Keep configuration in typed files, not in environment variables. | `/typed-config-files` or auto | 2.0.0 |

### Judgment Methods

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`karpathy-ai-engineering`](skills/karpathy-ai-engineering/SKILL.md) | Andrej Karpathy method for AI work. | `/karpathy-ai-engineering` or auto | 5.0.0 |
| [`linus-review-common-sense`](skills/linus-review-common-sense/SKILL.md) | Linus Torvalds method for code and design review. | `/linus-review-common-sense` or auto | 2.0.0 |
| [`musk-first-principles`](skills/musk-first-principles/SKILL.md) | Elon Musk method for engineering problems. | `/musk-first-principles` or auto | 2.0.0 |
| [`paul-graham-startup`](skills/paul-graham-startup/SKILL.md) | Paul Graham method for startup and writing decisions. | `/paul-graham-startup` or auto | 1.0.0 |
| [`zerodha-product-pattern`](skills/zerodha-product-pattern/SLILLS.md) | Zerodha method for self-hosted products. **Does not load: the file name is `SLILLS.md`, not `SKILL.md`.** | Not available | 1.0.0 |

### Design & UX

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`accessibility-review`](skills/accessibility-review/SKILL.md) | WCAG 2.1 AA audit: contrast, keyboard, touch targets, screen readers. | `/accessibility-review <Figma URL, URL, or description>` | 1.0.0 |
| [`design-critique`](skills/design-critique/SKILL.md) | Structured feedback on usability, hierarchy and consistency. | `/design-critique <Figma URL, screenshot, or description>` | 1.0.0 |
| [`design-handoff`](skills/design-handoff/SKILL.md) | Developer handoff spec: tokens, props, states, breakpoints, edge cases. | `/design-handoff <Figma URL or design description>` | 1.0.0 |
| [`design-system`](skills/design-system/SKILL.md) | Audit, document or extend a design system. | `/design-system [audit \| document \| extend] <component or system>` | 1.0.0 |
| [`ux-copy`](skills/ux-copy/SKILL.md) | Write or review microcopy, error messages, empty states and CTAs. | `/ux-copy <context or copy to review>` | 1.0.0 |
| [`banner-design`](skills/banner-design/SKILL.md) | Clean banner SVGs for READMEs, social images and Open Graph, light and dark. | `/banner-design` or auto | 1.0.0 |
| [`docs-canvas`](skills/docs-canvas/SKILL.md) | Render documentation as a navigable Cursor Canvas. | `/docs-canvas` or auto | 1.0.0 |

### Product & Research

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`research-synthesis`](skills/research-synthesis/SKILL.md) | Distill interviews, surveys and tickets into ranked findings and recommendations (merged with the old `synthesize-research`). | `/research-synthesis <research data, transcripts, or survey results>` | 1.0.0 |
| [`competitive-brief`](skills/competitive-brief/SKILL.md) | Competitive analysis brief or battle card for competitors or a feature area. | `/competitive-brief <competitor or feature area>` | 1.0.0 |
| [`metrics-review`](skills/metrics-review/SKILL.md) | Analyze product metrics, trends and spikes into a scorecard with actions. | `/metrics-review <time period or metric focus>` | 1.0.0 |
| [`product-brainstorming`](skills/product-brainstorming/SKILL.md) | Opinionated thinking partner for product ideas and problem spaces. | `/product-brainstorming` or auto | 1.0.0 |
| [`roadmap-update`](skills/roadmap-update/SKILL.md) | Create, update or reprioritize a roadmap (Now/Next/Later). | `/roadmap-update <update description>` | 1.0.0 |
| [`sprint-planning`](skills/sprint-planning/SKILL.md) | Scope a sprint, estimate capacity, set goals, plan carryover. | `/sprint-planning [sprint name or date range]` | 1.0.0 |
| [`stakeholder-update`](skills/stakeholder-update/SKILL.md) | Status update tailored to audience and cadence. | `/stakeholder-update <update type and audience>` | 1.0.0 |
| [`user-research`](skills/user-research/SKILL.md) | Plan studies, interview guides, usability tests and surveys. | `/user-research` or auto | 1.0.0 |
| [`write-spec`](skills/write-spec/SKILL.md) | Write a feature spec or PRD from a problem statement. | `/write-spec <feature or problem statement>` | 1.0.0 |

### Agent Workflow

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`architect`](skills/architect/SKILL.md) | Sketch types, signatures and module structure before writing code. | `/architect` (manual) | 1.0.0 |
| [`automate-me`](skills/automate-me/SKILL.md) | Capture your working style as a personal `-mode` skill. | `/automate-me` (manual) | 1.0.0 |
| [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | Vet a performance measurement before reporting or acting on it. | `/benchmark-checklist` (manual) | 1.0.0 |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Find what a change could break elsewhere, proven by running code. | `/blast-radius` (manual) | 1.0.0 |
| [`figure-it-out`](skills/figure-it-out/SKILL.md) | Design an auditable playbook for large or unfamiliar work. | `/figure-it-out` (manual) | 1.0.0 |
| [`interrogate`](skills/interrogate/SKILL.md) | Adversarial review where only run-proven findings survive. | `/interrogate` (manual) | 1.0.0 |
| [`recall`](skills/recall/SKILL.md) | Rebuild recent working context into a current-state brief. | `/recall` (manual) | 1.0.0 |
| [`show-me-your-work`](skills/show-me-your-work/SKILL.md) | Keep a TSV decision log for long or unattended runs. | `/show-me-your-work` (manual) | 1.0.0 |
| [`swarm`](skills/swarm/SKILL.md) | Fan out parallel workers and return one merged report. | `/swarm` (manual) | 1.0.0 |
| [`why`](skills/why/SKILL.md) | Cited design rationale from commits and PR history. | `/why` (manual) | 1.0.0 |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | Generate a project-local skill that drives the real app and captures evidence. | `/create-verification-skill` (manual) | 1.0.0 |
| [`create-formal-verification-skill`](skills/create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies critical code. | `/create-formal-verification-skill` (manual) | 1.0.0 |
| [`how`](skills/how/SKILL.md) | Explain how a subsystem works: architecture, runtime flow, ownership and layering. Pair with `why` for motivation. | `/how` (manual) | 1.0.0 |
| [`statechart`](skills/statechart/SKILL.md) | Check a TLA+ model with TLC or a Lean 4 proof and draw it as a Mermaid statechart. Runtime scripts bundled. | `/statechart` (manual) | 1.0.0 |
| [`arena`](skills/arena/SKILL.md) | Spawn N parallel candidates at one task, pick a base, graft the strongest parts of the rest. | `/arena` (manual) | 1.0.0 |
| [`correct`](skills/correct/SKILL.md) | Make a repeated agent mistake impossible: architecture, types, lint, test, docs last. | `/correct` (manual) | 1.0.0 |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest. | `/maintain-verification-skill` (manual) | 1.0.0 |
| [`maintain-formal-verification-skill`](skills/maintain-formal-verification-skill/SKILL.md) | Bring formal verification back in line with the code after changes. | `/maintain-formal-verification-skill` (manual) | 1.0.0 |

### Engineering Principles

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`principle-experience-first`](skills/principle-experience-first/SKILL.md) | Choose user delight over implementation convenience. | `/principle-experience-first` (manual) | 1.0.0 |
| [`principle-foundational-thinking`](skills/principle-foundational-thinking/SKILL.md) | Get data structures right before writing logic. | `/principle-foundational-thinking` (manual) | 1.0.0 |
| [`principle-laziness-protocol`](skills/principle-laziness-protocol/SKILL.md) | Smallest diff that solves the problem; bias toward deletion. | `/principle-laziness-protocol` (manual) | 1.0.0 |
| [`principle-model-the-domain`](skills/principle-model-the-domain/SKILL.md) | Encode the domain in types and state machines, not conditionals. | `/principle-model-the-domain` (manual) | 1.0.0 |
| [`principle-prove-it-works`](skills/principle-prove-it-works/SKILL.md) | Verify against the real artifact before declaring done. | `/principle-prove-it-works` (manual) | 1.0.0 |
| [`principle-redesign-from-first-principles`](skills/principle-redesign-from-first-principles/SKILL.md) | Redesign for a new requirement instead of bolting it on. | `/principle-redesign-from-first-principles` (manual) | 1.0.0 |
| [`principle-subtract-before-you-add`](skills/principle-subtract-before-you-add/SKILL.md) | Remove dead code first, then build on the simpler base. | `/principle-subtract-before-you-add` (manual) | 1.0.0 |
| [`principle-make-operations-idempotent`](skills/principle-make-operations-idempotent/SKILL.md) | Converge to the same end state after crashes, restarts and retries. | `/principle-make-operations-idempotent` (manual) | 1.0.0 |
| [`principle-boundary-discipline`](skills/principle-boundary-discipline/SKILL.md) | Concentrate guards at system boundaries; trust internal types. | `/principle-boundary-discipline` (manual) | 1.0.0 |
| [`principle-separate-before-serializing-shared-state`](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Eliminate shared writing first; serialize only when one writer is a real invariant. | `/principle-separate-before-serializing-shared-state` (manual) | 1.0.0 |
| [`principle-type-system-discipline`](skills/principle-type-system-discipline/SKILL.md) | Make illegal states unrepresentable; parse external data at boundaries. | `/principle-type-system-discipline` (manual) | 1.0.0 |
| [`principle-explain-the-number`](skills/principle-explain-the-number/SKILL.md) | Find what limits a measured number before trusting or reporting it. | `/principle-explain-the-number` (manual) | 1.0.0 |

### Prompting & Thinking

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`in-your-own-words`](skills/in-your-own-words/SKILL.md) | Restate the user's goals and problem in Claude's own words. | `/in-your-own-words` (manual) | 1.0.0 |
| [`sharpen`](skills/sharpen/SKILL.md) | Make a task deeper, not bigger, then rewrite the prompt. | `/sharpen` (manual) | 1.0.0 |
| [`unslop`](skills/unslop/SKILL.md) | Cut AI tells from any writing. | `/unslop` (manual) | 1.0.0 |
| [`bro`](skills/bro/SKILL.md) | Restate the last message in plain, jargon-free language. | `/bro` (manual) | 1.0.0 |
| [`reframe`](skills/reframe/SKILL.md) | Teach the expert vocabulary for what you are building. | `/reframe` (manual) | 1.0.0 |
| [`cook-mode`](skills/cook-mode/SKILL.md) | Fast build loop: smallest version first, expand zone by zone, revert freely. | `/cook-mode` or auto | 1.0.0 |
| [`translator`](skills/translator/SKILL.md) | Decode vague "slop prompts" into crisp domain-expert prompts. | `/translator` or auto | 1.0.0 |

### Learning & Writing

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`technical-writing`](skills/technical-writing/SKILL.md) | Diátaxis, Google style and STE rules for docs, RFCs and commit messages. | `/technical-writing` (manual) | 1.0.0 |
| [`teach`](skills/teach/SKILL.md) | Plain explanation of what something is, how it works and why. | `/teach` (manual) | 1.0.0 |
| [`create-learning-path`](skills/create-learning-path/SKILL.md) | Personalized learning roadmap with milestones and checkpoints. | `/create-learning-path` or auto | 1.0.0 |
| [`run-learning-retrospective`](skills/run-learning-retrospective/SKILL.md) | Review learning progress, blockers and plan adjustments. | `/run-learning-retrospective` or auto | 1.0.0 |

### Plugins & Tooling

| Skill | Description | Usage | Version |
|---|---|---|---|
| [`create-plugin-scaffold`](skills/create-plugin-scaffold/SKILL.md) | Scaffold a Cursor plugin with manifest and marketplace wiring. | `/create-plugin-scaffold` or auto | 1.0.0 |
| [`review-plugin-submission`](skills/review-plugin-submission/SKILL.md) | Audit a Cursor plugin for marketplace readiness. | `/review-plugin-submission` or auto | 1.0.0 |
| [`html-to-fillable-pdf`](skills/html-to-fillable-pdf/SKILL.md) | Build fillable AcroForm PDFs from a short JSON spec. | `/html-to-fillable-pdf` or auto | 1.0.0 |
| [`readme-header`](skills/readme-header/SKILL.md) | Add a banner and a badge row to a GitHub README. | `/readme-header` or auto | none |

## Recently added

- **After v2.4.0:** `allocation-race-common-sense`, `code-mode`, `graphql-api-hardening`, `karpathy-ai-engineering`, `linus-review-common-sense`, `musk-first-principles`, `paul-graham-startup`, `readme-header`, `rules-without-dsl`, `scale-with-common-sense`, `sharded-embedded-store`, `typed-config-files`, `zerodha-product-pattern`.
- **91 skills (v2.4.0)**: `delivery` — patch + bundle combined into one skill.
- **91 skills (v2.2.0)**: added `deliver-as-patch`.
- **90 skills (v2.1.0)**: restored the 24 product/design/lifestyle skills removed in v2.0.0.

- **66 skills (v2.0.0)**: removed 24 generic product/design/lifestyle skills. Only really useful engineering, systems, verification, principles, and research skills stay.

- **66 skills**: added `research-build-log`. Generic `react-nextjs`, `embedded-iot`, and `sovereign-infra` were removed; only really useful skills stay.

- **66 skills**: added `syseng-mode` router over all skills, `create-skill`, 4 principles (fix-root-causes, migrate-callers, sequence-verifiable-units, test-behavior), `no-prose`, `reflect`, `fix-ci`, `check-agent-compatibility`, and 7 systems skills: `security-threat-model`, `fuzzing`, `observability`, `release-packaging`, `database-migrations`, `linux-service-ops`, `reverse-engineering`. Stale `poteto-mode` references now point to `syseng-mode`.

- **From pstack:** `arena` (the missing dependency of `interrogate`, `architect`, `figure-it-out` and `blast-radius`), `correct`, `tdd`, `typescript-best-practices`, `maintain-verification-skill`, `maintain-formal-verification-skill`, and five principles: `principle-make-operations-idempotent`, `principle-boundary-discipline`, `principle-separate-before-serializing-shared-state`, `principle-type-system-discipline`, `principle-explain-the-number`.
- **From cli-for-agent:** `cli-for-agents`, for CLIs that agents and scripts can run reliably. Note `arena` lives in pstack, not in cli-for-agent.
- **`how`** (complete): explains how a subsystem works and where code should live, completing the `how` / `why` / `teach` set. `automate-me` was already in the collection.
- **`statechart`** (now complete): TLA+ / Lean 4 checking drawn as Mermaid, with its runtime scripts and `references/render.md` bundled. Upstream test corpus is not included. `create-verification-skill` also gained its missing `references/feature-map-example/`.
- **Merges:** `synthesize-research` merged into `research-synthesis`; `architecture` (ADR) merged into `system-design`. `architect` stays separate: it is code-level types and module shape, while `system-design` is services, APIs and decisions.

## Notes

- **Skills that need others.** `arena` and both `maintain-*` skills now ship here, so `interrogate`, `architect`, `figure-it-out`, `blast-radius` and the `create-*verification*` skills have their partners. `automate-me` still uses Cursor's built-in `create-skill`, and several skills refer to `poteto-mode` for subagent and principle routing, which does not ship here.
- **Cursor-specific skills.** `docs-canvas`, `create-plugin-scaffold`, `review-plugin-submission`, `create-verification-skill`, `recall`, `swarm`, `show-me-your-work` and `automate-me` refer to Cursor features (Canvas, `.cursor/skills/`, agent transcripts). They are usable elsewhere only with adaptation.
- **Overlap.** The old duplicates are merged (see Recently added). `architect` (code shape) and `system-design` (systems and ADRs) are different levels, so both stay.
- **Connectors.** Placeholders like `~~project tracker` are explained in [CONNECTORS.md](CONNECTORS.md).
- **Bundled files.** `html-to-fillable-pdf` ships `scripts/make_fillable.py` and an example spec. `show-me-your-work` ships `scripts/log.sh` and a TSV template. `product-brainstorming` includes a `brainstorm.md` slash command. `typescript-best-practices` includes `references/patterns.md`. `statechart` bundles its runtime scripts. `code-mode` includes `scripts/run-all.py`.

## Repository layout

```text
.
├── .claude-plugin/
│   ├── plugin.json              # Claude Code plugin manifest
│   └── marketplace.json         # Claude Code marketplace entry
├── .cursor-plugin/
│   ├── plugin.json              # Cursor plugin manifest
│   └── marketplace.json         # Cursor marketplace entry
├── plugin.json                  # Agent Plugins manifest
├── README.md
├── CHANGELOG.md
├── LICENSE
├── CONNECTORS.md
├── scripts/validate.py          # checks frontmatter, name == folder, version, links
├── .github/workflows/validate.yml
└── skills/
    └── <skill-name>/
        ├── SKILL.md
        └── (scripts/, assets/, references/ when needed)
```

## Validate

```bash
pip install pyyaml
python scripts/validate.py
```

CI runs the same check on every pull request.

## Adding a skill

1. Create `skills/<name>/SKILL.md` with `name` (must equal the folder), `description` and `metadata.version`.
2. Add a row to the table above.
3. Run `python scripts/validate.py`.

## License

MIT. See [LICENSE](LICENSE)
