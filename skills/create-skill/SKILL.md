---
name: create-skill
description: "Create or revise an agent skill: one folder, one SKILL.md, tight trigger description, lean necessary detail. Use when asked to make, add, or fix a skill."
metadata:
  version: "1.0.0"
---

# Create Skill

1. One job per skill. If it needs "and also", split it or route via `syseng-mode`.
2. Frontmatter: `name` = folder name, `description` says when to use it with real trigger words, `metadata.version`. Manual-only skills set `disable-model-invocation: true`.
3. Body: only necessary detail. Steps an agent can follow, exact commands, done-check. No background essay, no repeated rules from other skills; link the sibling skill instead.
4. Bundle scripts/references only if the skill runs them. Every mentioned file must exist.
5. Test: one real prompt that should trigger it, one that should not. Run its commands once.
6. Update the collection README row and count. Validate before done.
