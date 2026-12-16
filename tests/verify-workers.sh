#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
fail=0
for f in skills/free-api-workers/SKILL.md skills/preflight-error-prevention/SKILL.md skills/credit-saving/SKILL.md docs/workers-system.md roles/api-worker.md; do
  [ -s "$f" ] || { echo "MISSING $f"; fail=1; }
done
grep -qi "circuit breaker" skills/free-api-workers/SKILL.md || { echo "no circuit breaker"; fail=1; }
grep -qi "429" skills/free-api-workers/SKILL.md || { echo "no 429 stop"; fail=1; }
grep -qi "backup" skills/preflight-error-prevention/SKILL.md || { echo "no backup preflight"; fail=1; }
grep -qi "one writer" skills/preflight-error-prevention/SKILL.md || { echo "no one-writer"; fail=1; }
for kw in cache dedupe batch "small-model" "token budget" "stop rules"; do
  grep -qi "$kw" skills/credit-saving/SKILL.md || { echo "credit-saving missing $kw"; fail=1; }
done
# secret scan: credential-shaped values only (guardrail wording allowed)
if grep -RInE "(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)" skills docs roles README.md CHANGELOG.md; then
  echo "SECRET-SHAPED VALUE FOUND"; fail=1
fi
[ "$fail" -eq 0 ] && echo "ALL CHECKS PASS"
exit "$fail"
