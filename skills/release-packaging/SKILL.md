---
name: release-packaging
description: "Cut a release: version bump, changelog, package registry publish, tags, and install verification. Use for crates, PyPI/npm packages, binaries, and plugin releases."
metadata:
  version: "1.0.0"
---

# Release Packaging

1. Decide version from changes: breaking = major, feature = minor, fix = patch. One version everywhere: manifest, tag, changelog.
2. Changelog: user-visible changes only, grouped Added/Changed/Fixed. No commit dump.
3. Clean tree, tests and CI green, build from the tagged commit. Check package contents before publish: no secrets, no junk files, license included.
4. Publish, then verify as a user: fresh install from the registry, run the smoke command, check the version it reports.
5. If publish fails halfway, fix forward with a new patch version. Never move a published tag.
