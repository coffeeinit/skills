---
name: fuzzing
description: "Add fuzzing and property tests for parsers, protocols, state machines, and codecs. Use when input is untrusted or the input space is too large for examples."
metadata:
  version: "1.0.0"
---

# Fuzzing

1. Pick the target: one pure entry point, untrusted bytes in, no network/disk side effects. Add a harness if none exists.
2. Seed corpus: valid examples plus known-bad inputs. Keep seeds small.
3. Properties to assert: never crash/hang, round-trip holds, output stays in bounds, errors are errors not panics.
4. Run short first (minutes), fix crashes, add each crash as a regression test. Then run longer in CI on a schedule, not every PR if slow.
5. Report: target, corpus size, run time, crashes found and fixed. A clean short run is evidence, not proof.
