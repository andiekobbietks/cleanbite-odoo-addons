# Production SOPs (Placeholder)

These SOPs are for the future production BBB addon (separate from demo evidence).

## To create before production deploy

1. **PROD-SOP-01 Secrets & config** - `.env`/vault, no secrets in repo.
2. **PROD-SOP-02 BBB production setup** - self-hosted BBB, TLS, private secret, no recording by default.
3. **PROD-SOP-03 Deploy (Elestio/OCI)** - image/tag deploy, DNS, backups, rollback.
4. **PROD-SOP-04 Access & RBAC** - MFA, least privilege, revoke access.
5. **PROD-SOP-05 Monitoring & incidents** - logs, alerts, outage/breach response.
6. **PROD-SOP-06 Data retention & deletion** - no real data in demo; gated rules for production.
7. **PROD-SOP-07 Release & change control** - version tag, release note, tested artifact only.  
   - Runbook: `docs/prod/PROD-SOP-07-release-deploy-runbook.md`

## Rule
Do not copy demo evidence or synthetic demo data into the production repo as real data.