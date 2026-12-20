# Open-Source License Gate (original ToolJet skill)

Use before cloning, forking, embedding, or "upgrading" any external
repository into a ToolJet Hub repository, website, or client service.
Written from our 2026-12-21 review of OpenClaw, OpenShorts, Chatwoot,
Dify and Twenty; no upstream code or text is copied here.

## Gate (all steps, in order)
1. **Read the actual LICENSE file** in the repo root — and any
   subfolder licenses (`enterprise/`, `cloud/`, `@license Enterprise`
   file headers). A GitHub sidebar label alone is not enough.
2. **Classify**: permissive (MIT/Apache) / copyleft (AGPL) /
   source-available commercial (enterprise folders, modified Apache
   with multi-tenant or logo clauses).
3. **Decide the route**:
   - Permissive: reuse allowed with copyright + license notice kept,
     attribution in README, never claim authorship.
   - Copyleft: modified network service must offer source; prefer
     learning the pattern and building our own, or use public APIs
     where an application exception applies.
   - Source-available: ideas only; production use needs the vendor's
     paid license or written authorization. Do not copy the code.
4. **Security check before install**: CVEs, credential scope, what
   data it can reach, sandbox/isolated test first, never production
   keys in a first run. Autonomous agents get least privilege.
5. **Record it**: project, license, date checked, what was reused vs
   learned, attribution location. Re-check on every major upgrade —
   licenses can change between releases.
6. **Service selling rule**: sell setup/support/maintenance and our
   own added value; never resell restricted code, never promise
   earnings, disclose open-source components to clients.

## Red flags — stop and report
- "Free" repo with a commercial subfolder you were about to copy.
- Multi-tenant / logo-removal / seat-count clauses.
- Trademark use implying endorsement.
- Install scripts asking for broad account credentials.
