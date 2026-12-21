---
name: reverse-engineering
description: "Reverse engineer a binary or protocol: identify, map behavior, recover formats and logic, verify findings. Use for unknown binaries, file formats, and interoperability."
metadata:
  version: "1.0.0"
---

# Reverse Engineering

1. Identify first: file type, architecture, compiler, strings, imports, entry points. Work on a copy, in a sandbox if untrusted.
2. Static map: functions, call graph, key data structures, protocol/format fields. Rename as you learn; notes beside addresses.
3. Dynamic check: run under debugger/tracer, breakpoint the interesting path, compare inputs to outputs. Static guesses must survive a run.
4. Recover the minimum needed: format spec, algorithm, or patch point. Write it as a spec others can implement from.
5. Verify: reimplement or replay against the original on fresh inputs. State what is proven vs guessed. Only analyze binaries you own or may legally inspect.
