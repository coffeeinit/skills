---
name: syseng-mode
description: "Router for the syseng plugin. Use at the start of a task to pick the smallest set of syseng skills that fits, instead of loading many. Manual only."
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

# SysEng Mode

`syseng-mode` routes. Pick the smallest set that fits: usually 1 skill, at most 3. Load a principle only when its trigger is present. Prove before done: run the check, show the result. Simple first, measure, no extra layers.

## Route by task

- Unclear / big task: `figure-it-out`. Explain code: `how`. Explain decision/history: `why`. Challenge a plan: `interrogate`. Compare options by building: `arena`. Parallel workers: `swarm`. Past chats: `recall`. Sharpen a prompt: `sharpen`. Personal style skill: `automate-me`. Learn from finished work: `reflect`. New skill: `create-skill`.
- Design code shape: `architect`. Design services/APIs/data: `system-design`. State machines: `statechart`. CLI design: `cli-for-agents`. TypeScript: `typescript-best-practices`.
- Build/fix: `debug`, `correct`, `tdd`, `testing-strategy`, `blast-radius` before risky change, `tech-debt`, `code-review` after. Speed: `benchmark-checklist`. CI red: `fix-ci`. Repo agent-ready: `check-agent-compatibility`. Clean prose: `unslop`, `no-prose`.
- Verify: `create-verification-skill`, `maintain-verification-skill`, `create-formal-verification-skill`, `maintain-formal-verification-skill`, `show-me-your-work`.
- Systems: `security-threat-model`, `fuzzing`, `observability`, `release-packaging`, `delivery`, `database-migrations`, `linux-service-ops`, `reverse-engineering`, `deploy-checklist`, `incident-response`.
- Docs/research: `research-synthesis`, `research-build-log`, `documentation`, `technical-writing`.
- Other: `in-your-own-words`, `create-plugin-scaffold`, `review-plugin-submission`.

- Design/UX: `accessibility-review`, `design-critique`, `design-handoff`, `design-system`, `ux-copy`, `banner-design`, `docs-canvas`.
- Product: `product-brainstorming`, `competitive-brief`, `metrics-review`, `roadmap-update`, `sprint-planning`, `stakeholder-update`, `user-research`, `write-spec`, `standup`.
- Prompting/learning: `bro`, `reframe`, `cook-mode`, `translator`, `teach`, `create-learning-path`, `run-learning-retrospective`, `html-to-fillable-pdf`.

## Principles, load on trigger only

`principle-boundary-discipline` `principle-experience-first` `principle-explain-the-number` `principle-foundational-thinking` `principle-laziness-protocol` `principle-make-operations-idempotent` `principle-model-the-domain` `principle-prove-it-works` `principle-redesign-from-first-principles` `principle-separate-before-serializing-shared-state` `principle-subtract-before-you-add` `principle-type-system-discipline` `principle-fix-root-causes` `principle-migrate-callers-then-delete-legacy-apis` `principle-sequence-verifiable-units` `principle-test-behavior-not-implementation`

## Subagents

Small lookup: cheap/fast model. Normal build: mid model. Hard design, review, or judgment: strongest model. Give each worker one bounded job, its files, and its done-check. Workers never share mutable state; separate first, merge after.
