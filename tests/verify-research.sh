#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
fail=0
for f in docs/research-tricks-tips.md docs/backlinks-legitimate.md skills/article-structure-design/SKILL.md skills/website-structure-design/SKILL.md; do
  [ -s "$f" ] || { echo "MISSING $f"; fail=1; }
done
for kw in "40" "keyword stuffing" "one primary keyword" "never buy" "Aggarwal" "Google Search Central"; do
  grep -qi "$kw" docs/research-tricks-tips.md || { echo "research doc missing $kw"; fail=1; }
done
if grep -RInE "(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)" skills docs roles README.md CHANGELOG.md; then
  echo "SECRET-SHAPED VALUE FOUND"; fail=1
fi
[ "$fail" -eq 0 ] && echo "ALL CHECKS PASS"
exit "$fail"
