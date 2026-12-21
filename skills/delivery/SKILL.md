---
name: delivery
description: "Deliver code changes in the right format: patch against a named branch, git bundle with full history, or full branch zip. Use when handing over work the user must apply, rotate, run, or push themselves, especially with no local repo or no GitHub access."
metadata:
  version: "1.0.0"
---

# Delivery

Pick the format by what the user actually has. Ask once if unknown; never assume a local clone, a branch checkout, or push access.

## Formats

1. **Git bundle** (`.bundle`): whole branch + full commit history in one file, portable repo. Default when user has no local repo or history matters.
   ```bash
   git bundle create <name>-<branch>.bundle <branch>
   git bundle verify <name>-<branch>.bundle   # must say complete history
   # user side, offline, no GitHub download:
   git clone <name>-<branch>.bundle -b <branch> <folder>
   ```
2. **Patch file** (`.patch`): user already has the repo on the base branch. `git diff <base> > name.patch`, user `git apply name.patch`. No history. Applies on clean branch only — over an already-patched folder it clashes; for rotation give bundle or incremental patch.
3. **Full branch zip**: user only needs to run it. Whole tree, change applied, no `.git`/`vendor/`/`node_modules/`/`.env`; run files (Dockerfile, compose) inside.
4. **Format-patch**: commits reviewed one by one, `git format-patch <base>..<branch>`, user `git am *.patch`.
5. **Changed-files zip**: review only, never the only deliverable to run.

State every time: repo, branch, base/top commit, files changed, size, and which format this is.

## Rules

- Commit before bundling, clear message, named branch. Never bundle/zip secrets or `.env`.
- Verify before handing over: bundle verify passes, or `git apply --check` on a fresh clone, or zip listing shows changed files.
- One command block to clone/apply and run. No script files unless asked; a patch is not a script.
- Unlock before delete: container-created files are root-owned. Unlock via throwaway container (`docker run --rm -v "$PWD/app:/app" alpine chown -R "$(id -u):$(id -g)" /app`), no sudo. Prevent it: compose `user: "${HOST_UID:-1000}:${HOST_GID:-1000}"`.
- Never claim pushed/committed/tested when only packaged. Say what is proven and what the user's run must prove.
- Push only when asked, normal push; force only with explicit history-rewrite approval.
