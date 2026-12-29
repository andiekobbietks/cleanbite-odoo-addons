# PROD-SOP-07 Release and Deploy Runbook (CleanBite)

Status: draft runbook (demo-safe baseline)  
Applies to: CleanBite Odoo addon stack (`cleanbite-odoo-addons`)  
Rule: synthetic data only in demo/cohort. No real patient data.

## Purpose

Deploy a known, tested version the same way every time (Codespaces test first, then Elestio/OCI by config). This is the CleanBite equivalent of a desktop "check for updates / install and restart" flow.

## Roles

- **Builder/Operator:** runs tests, tags release, deploys.
- **Reviewer/Owner:** approves release and production deploy.

## Inputs (must exist before deploy)

- Git commit on `main` (or approved release branch).
- Version tag (example: `v0.1.5`).
- Release note (what changed, what was tested).
- Config/env values ready (no secrets in git).
- Backup confirmed (for any non-demo environment with real data; demo uses synthetic only).

## Version check (equivalent of "Check for updates")

1. Check running version:
   - Git tag/commit deployed (record in deploy log).
   - Odoo addon version in `addons/cleanbite_bbb/__manifest__.py` (when used).
2. Check latest approved release:
   - GitHub tags/releases in `andiekobbietks/cleanbite-odoo-addons`.
3. Decision:
   - If same: no action.
   - If newer approved tag exists: schedule deploy.
   - If untagged changes: do not deploy to production.

## Pre-deploy checks (CI / manual)

1. `git status` is clean.
2. Required docs present (CI: docs-check workflow).
3. Archive/WACZ checks pass if source archive changed (CI: wacz-check workflow).
4. Codespace/demo smoke test passes:
   - start demo (`scripts/start_demo.sh` or Codespace flow)
   - open Odoo
   - create fake appointment (synthetic data)
   - create BBB meeting
   - join/copy link flow works
5. Record evidence (screenshot/log/link) in issue/PR.

## Deploy flow (Codespaces -> Elestio/OCI)

### A) Codespaces (test/staging)
1. Pull latest `main` or checkout release tag.
2. Set env/config (demo values only).
3. Start/restart services.
4. Run smoke test.
5. If pass, mark tag as "deployable".

### B) Elestio/OCI (controlled deploy)
1. Confirm approved tag + release note.
2. Backup DB/files first.
3. Set/update config only (no code edits on server):
   - Odoo DB settings
   - BBB URL/secret
   - domain/TLS settings
   - admin credentials via secret store
4. Deploy the tagged version (pull image/code at tag).
5. Run Odoo upgrade for addon if needed (`-u cleanbite_bbb` or planned upgrade command).
6. Restart service.
7. Run smoke test with synthetic data.
8. Record deploy log (who, when, tag, result).

## Rollback (equivalent of safe recovery)

1. Stop deploy if smoke test fails.
2. Restore previous tagged version.
3. Restore DB backup if schema/data changed.
4. Restart service.
5. Confirm previous version works.
6. Log incident and cause.

## Deploy log template

```text
Date/time:
Environment: Codespaces / Elestio / OCI
Version/tag:
Commit:
Deployed by:
Approved by:
Config changed (names only, no secrets):
Backup taken: yes/no
Smoke test: pass/fail
Evidence link:
Rollback needed: yes/no
Notes:
```

## Safety rules

- No secrets in git, screenshots, or chat logs.
- No real patient data in demo/Codespaces.
- No auto-update to production without tested tag + approval.
- If unsure, stop and ask.