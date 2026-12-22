---
name: code-mode
description: "Run all tests/checks/functions as ONE script in code, not one tool call per test. Use for test suites, separate subsystem checks, benchmarks, audits, any many-call verification: write script, run, read summary+failures only, fix, rerun same script until green."
metadata:
  version: "1.0.0"
---

# Code Mode

Anthropic Claude Code method: programmatic tool calling. Agent writes code; code does the many calls. Model sees only summary + failures. Never one tool call per test/check/file.

## Loop (exact)

1. **Write ONE script** covering everything: all tests, subsystems, checks. Independent checks run parallel inside script; dependent stay ordered. Loop/filter/aggregate in code, not in chat.
2. **Run it once**, wait for finish. Do not poll per test, do not narrate each.
3. **Read only**: JSON summary line + failure slices (name, exit, last ~30 lines). Passing output never enters context.
4. **Fail?** Fix root cause in code, rerun **same script** (or `--only <failed-names>` for fast loop, then full run before done). Repeat fix → rerun → wait until green.
5. **Done only when** full script exits 0. Report table: name, pass/fail, ms. No "probably passes".

## Script rules

- Copy `scripts/run-all.py` template, edit `CHECKS` list: `(name, command, timeout_s)`. Bash checks fine: `["bash","scripts/test-x.sh"]`.
- Each check: fresh state where needed (temp dir/store/port), own timeout, captured output, tail only on fail.
- Parallel: `--jobs N` for independent; default sequential if shared state/port/store.
- Exit codes: `0` all pass, `1` any fail, `2` script/config error. Always print final JSON: `{"pass":n,"fail":n,"failed":[...],"ms":n}`.
- `--only a,b` rerun subset; `--list` show checks without running.
- Deterministic: sort results by name, seed fixed, no sleep-guessing — poll condition with deadline in code.

## Safety

- Script = code execution. No destructive commands (rm -rf outside temp, push, deploy, publish, DB drop) inside script without explicit user approval for that action. Test scripts use temp dirs, test ports, test buckets only.
- Secrets: read from env, never print; redact in failure tails.
- Cap: per-check timeout + total timeout; kill child tree on timeout, report as fail, never hang waiting.

## When NOT use

Single check, interactive debugging needing eyes on live output, destructive/irreversible action, or check needing human judgment per item. Then run directly / ask.

## Example (nestd)

```bash
python3 scripts/run-all.py --jobs 1   # CHECKS: make test, parity, test-cmds, prod-check, bench
# fail: fix, then
python3 scripts/run-all.py --only parity
python3 scripts/run-all.py            # full green = done
```
