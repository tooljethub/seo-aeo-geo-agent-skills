#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
for f in assets/social-preview.png assets/demo-plugin-dashboard.png assets/demo-audit-report.png assets/case-study-tooljethub.png docs/social-preview-and-demos.md .github/ISSUE_TEMPLATE/bug_report.yml .github/ISSUE_TEMPLATE/feature_request.yml .github/ISSUE_TEMPLATE/config.yml; do test -s "$f" && echo "OK $f"; done
python3 -c "from PIL import Image; im=Image.open('assets/social-preview.png'); assert im.size==(1280,640), im.size; print('social-preview 1280x640 OK')"
echo "ALL CHECKS PASS"
