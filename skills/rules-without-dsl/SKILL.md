---
name: rules-without-dsl
description: "Business rules without inventing a DSL: operator-written rules in a real simple language, framework, explainable outcomes, tests, dashboard. Use for pricing/eligibility/risk/fulfilment rules, rules engines, expression evaluators, DSL proposals."
metadata:
  version: "1.0.0"
---

# Rules Without DSL

Zerodha Veto lesson: custom DSLs become human-usability bottlenecks. Excel-like expressions feel easy, then complexity makes them unreadable, unreviewable, undebuggable. AI invents DSL/rules-engine by default; refuse.

## Common sense
1. **First: config + code.** Few rules, developer-changed: typed config (see typed-config-files) + tested code. No engine.
2. **Operators must change rules often:** teach them a real, simple language already in stack (Go/Python/Lua subset) instead of custom DSL. Real language gives variables, branching, early return, custom error messages, tooling, hiring pool. Trust non-tech operators to learn simple language over bespoke syntax.
3. **Framework, not language.** Provide rule interface: typed inputs, outcome + explanation/reason, early-return, registered functions/variables with docs. Adding function must not require rebuilding engine core / defeating dynamic loading.
4. **Every rule testable before publish.** Representative cases, dry-run against historical/sample data, diff of outcomes old vs new, approval by reviewer who can actually read it. Unreadable rule = unpublished rule.
5. **Operator dashboard is part of system.** Who changed what, when, why; current version, rollback, audit, outcome explanation per decision. No dashboard = no operator rules in prod.
6. **Boolean-only is a trap.** Rules need outcome + reason + custom message. Expression evaluator returning true/false forces chunked sub-rules and loses why.
7. **Sandbox real language.** No filesystem/network/arbitrary imports, execution/memory limits, versioned rules, deterministic inputs. Rules decide eligibility/pricing display, never auth/payment/inventory truth without core invariants rechecked in code.

## DSL only if
Grammar is tiny and stable, users are many and non-programmer, tooling/editor/errors/tests funded long-term, and real-language option measured worse. Record decision; DSL is a product, not a feature.

## Done check
- [ ] Operator writes, reviewer reads, test proves outcome + explanation
- [ ] Publish needs representative tests + approval; rollback one action
- [ ] New function/variable added without engine rebuild
- [ ] Rule cannot escape sandbox or override core invariants
