# CleanBite Delivery Handbook (Sprint / Demo)

**Purpose:** How CleanBite sprint/demo work is planned, built, checked, measured, and signed off.  
**Use with:** `CleanBite_Digital_Dietetic_Care_Platform_MVP_PRD_v2.md` (PRD = what/why/success gates; this handbook = how we run and prove it).  
**Scope:** Niyo She Builds sprint and CleanBite staging/demo delivery. Synthetic data only.

## 1) Safety and data rules (non-negotiable)

- No real patient or special-category health data in sprint/demo.
- Use synthetic personas/accounts only (example: `founder.test@example.test`).
- Do not put secrets, passwords, tokens, or personal data in git, screenshots, logs, or tickets.
- No autonomous clinical advice. AI clinical notes are `draft_unverified` until HCPC dietitian sign-off.
- High-risk cases (diabetes, severe allergy, medication including GLP-1, eating disorder) must stop for human review.
- Production changes are gated; Clinical Academy can be built in staging but stays hidden/disabled in production until the agreed trial/go-live gate and sign-off.

## 2) Workflow statuses

Use this status flow on the project board:

`Backlog -> Ready -> In Progress -> In Review -> Accepted/Rejected -> Done`

- **Backlog:** idea/ticket captured.
- **Ready:** acceptance criteria, owner, and evidence needs are clear.
- **In Progress:** work started.
- **In Review:** evidence attached; waiting for review/sign-off.
- **Accepted/Rejected:** reviewer decision recorded.
- **Done:** accepted and evidence/sign-off complete.

## 3) Definition of Done (DoD)

A ticket is Done only when all are true:

- [ ] Acceptance criteria met (Given/When/Then).
- [ ] Evidence attached (screenshot/log/PR/demo link).
- [ ] No secrets or real patient data; synthetic data only.
- [ ] Docs/runbook updated where needed.
- [ ] CTO review done (technical/security/ops).
- [ ] CSO review done when there is clinical/business impact.
- [ ] Sign-off record updated.

## 4) Acceptance criteria format

### Ticket/spec level (internal)
Use Given/When/Then:

`Given [synthetic context], when [action], then [result]. Evidence: [screenshot/log/PR/demo].`

### Brief level (Niyo/simple)
Use deliverable + success measure + checklist.

## 5) Sign-off record (minimum)

Record this for each deliverable:

| Deliverable | Evidence link | CTO sign-off (name/date) | CSO sign-off (name/date) | Status (Accepted/Rejected/Deferred) | Notes |
|---|---|---|---|---|---|

## 6) PR classes (release safety)

A PR class is a category of pull requests with similar risk and shape, where the same automation, guardrails, and approval rules are safe.

### Safe auto-evidence class (demo/staging only)
Allowed for automated capture/check + artifact attach (human review still possible):
- docs/SOP/runbook/storyboard updates
- demo UI non-clinical copy/layout
- tests, Playwright scripts, capture scripts
- CI/non-prod tooling
- issue templates/labels/project metadata

Controls: synthetic data only, staging/demo only, reversible, no secrets.

### Gated class (human sign-off required)
- clinical rules/triage/human-review logic
- AI note/sign-off behaviour
- auth/MFA/RBAC, secrets, data handling
- uploads/moderation/PHI paths
- payments/booking production flows
- infra/production deploy/backups/restore
- DCB safety artefacts and controlled policy docs

Approval: CTO required; CSO required for clinical/business impact.

## 7) Evidence rules

- Video is supporting evidence, not proof alone.
- "Worked" means: acceptance criteria met + evidence attached + sign-off recorded.
- Evidence bundle should include: build/commit SHA, environment, synthetic dataset ID, test result, logs, screenshots/video links, pass/fail assertions.
- Prefer a clean demo/staging environment and scripted capture (Playwright) for repeatability.

## 8) Success measures (what to measure)

"Denominator" means the total counted (the number you measure against).

| Measure | Target | Denominator (total counted) | Evidence source |
|---|---|---|---|
| PRD problem/market claims with primary-source link + direct quote/text fragment | 100% of claims used | All problem/market claims cited in PRD | PRD + evidence links file + source URLs/JSONs |
| Stories with Given/When/Then + evidence link + named sign-off owner before Done | 100% | All stories moved to Done | GitHub Project issue fields/body + links + sign-off record |
| Real patient-data records in sprint/demo | 0 | All person records in demo/staging DB/forms/uploads | Odoo staging DB export/query + form/upload review |
| Demo/test accounts using `@example.test` | 100% | All user accounts in demo/staging | Odoo Users list/export |
| Defined high-risk test cases routed to human review | 100% | All defined high-risk test cases | Test cases + Odoo logs/screenshots showing stop/alert |
| AI clinical notes published without HCPC sign-off | 0 | All AI-generated clinical notes in scope | Odoo note status (`draft_unverified`/approved) + sign-off log |
| Backup restore test passes | 1 | 1 planned restore test | Restore runbook/log + timestamp + restored-environment check |
| Named users with MFA + correct role; temp access removed at handover | 100% compliant / 0 leftover temp access | All active users at handover | Access matrix + Odoo/GCP/GitHub/CISO Assistant user lists + MFA evidence |
| Tickets with status, owner, acceptance criteria, evidence field | 100% | All tickets in sprint project board | GitHub Project board export/view |

## 9) Access and handover checklist

- [ ] Named accounts only (no shared logins).
- [ ] MFA enabled where supported.
- [ ] Least-privilege roles assigned.
- [ ] Temporary access removed at handover.
- [ ] Access matrix updated (who has access to what).
- [ ] Synthetic test accounts retired/managed as agreed.

## 10) Change control

- Scope or safety changes must be written down.
- Record: what changed, why, risk, approver, date, evidence.
- No production/live-data scope creep during sprint without written agreement and required sign-off.
