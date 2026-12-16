#!/usr/bin/env bash
set -e
for f in docs/popularity-discoverability.md docs/social-launch-plan.md RELEASE_NOTES.md assets/README.md CONTRIBUTING.md; do test -s "$f"; done
grep -q "img.shields.io" README.md
grep -q "never fake" README.md docs/popularity-discoverability.md
grep -qi "awesome" docs/popularity-discoverability.md
echo "ALL CHECKS PASS"
