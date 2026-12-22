---
name: karpathy-ai-engineering
description: "Karpathy method for AI work: build small from scratch, data-first training, Software 1.0/2.0/3.0 split, context engineering, search routing, partial autonomy, eval before trust. Use LLM/agent/training/product/learning tasks."
metadata:
  version: "5.0.0"
---

# Karpathy AI Engineering

## Coding behaviour, four principles
Problems: wrong assumptions run unchecked, confusion/tradeoffs hidden, overcomplicated bloated abstraction, orthogonal edits to code/comments not understood.

1. **Think before coding.** State assumptions explicitly; uncertain = ask, not guess. Ambiguity = present interpretations, do not pick silently. Simpler approach exists = push back. Confused = stop, name unclear point, clarify.
2. **Simplicity first.** Minimum code solving problem, nothing speculative: no unasked features, single-use abstraction, unrequested flexibility/configurability, impossible-scenario error handling. 200 lines could be 50 = rewrite. Senior engineer overcomplicated? Simplify.
3. **Surgical changes.** Touch only must: no adjacent improve/refactor/format, match existing style, unrelated dead code mention not delete. Own orphans remove (imports/vars/functions your change unused); pre-existing dead code leave unless asked. Every changed line traces to request.
4. **Goal-driven execution.** Verifiable success criteria, loop until verified: validation -> invalid-input tests pass; bug -> reproducer test then pass; refactor -> tests pass before+after. Multi-step plan each step -> verify check. Weak make-it-work criteria forbidden.


## Decide layer first
- Deterministic invariant -> code (1.0). Perception/pattern -> trained model/data (2.0). Flexible language/reasoning -> LLM prompt/context (3.0). State split before building; do not LLM what code proves, do not hand-code what data learns.

## Build to understand
- Make smallest from-scratch version (autograd/tokenizer/GPT/agent loop) or verify reference line by line. Intuition/example first, formalism after, one abstraction at a time. Then use framework knowing what it hides.

## Train / tune
1. Inspect raw data first: samples, distribution, leakage, label errors.
2. End-to-end skeleton + dummy baseline; sane loss at init.
3. Overfit single batch; fail = bug, stop.
4. Honest splits, visualise predictions/activations/gradients, not only loss.
5. Tune LR/schedule, change one thing, log, then scale data/model.

## Context engineering
- Context window = RAM, prompt = program: version, diff, eval-test prompt/context/model changes. Examples beat adjectives.
- Fresh context per topic; retrieve/compress/evict deliberately; upload source then question it; transcribe image before reasoning on it.
- Jagged intelligence: eval on your distribution, name failure cases, never trust demo/benchmark alone.

## Search routing
- Stable common: model memory. Recent/niche/version/price: cited search + primary source. Deep: deep-research draft, verify citations. Human experience: forum/HN/X dissent. Exact: official docs/repo matched version.
- Council for hard call: same question multiple models, read disagreement.
- Compile repeated sources into LLM-maintained markdown wiki (ingest/query/lint); publish llm.txt/clean markdown for agents.

## Autonomy
- Iron Man suit, not robot: small verifiable chunks, diff/evidence UI, human approval irreversible, autonomy slider earned by eval + guardrails + rollback.
- Vibe code prototype/learning; agentic engineering product: spec, plan, tests, permissions, worktree isolation, security review.
- Run code for math/data; generate disposable artifact for one-off need; voice/camera for low-friction capture, verify consequential output.

## Done check
- [ ] Layer split stated; small version understood/reference verified
- [ ] Data inspected, single-batch overfit or eval set with failures shown
- [ ] Context/prompt versioned; search claims primary-sourced
- [ ] Autonomy justified by eval, verification + rollback present
