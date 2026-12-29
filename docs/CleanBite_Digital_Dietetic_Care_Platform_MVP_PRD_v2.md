# CleanBite Digital Dietetic Care Platform - MVP PRD (v2.0)

## Document control

| Version | Date | Status | Author / owner | Change summary | Source / reference |
|---|---|---|---|---|---|
| 0.1 | 2026-12-02 | Draft | CleanBite product/CTO working draft | Initial MVP PRD created (marketing/waitlist then gated clinical pilot). | `Cleanbite Digital Dietetic Care Platform _ MVP PRD.md` (original) |
| 1.0 | 2026-12-02 | Draft baseline | CleanBite product/CTO working draft | Baseline PRD circulated for review; scope framed as low-data front door + clinical readiness. | Original PRD + `Cleanbite_Meeting_Minutes_and_Transcript_09Dec2026.pdf` |
| 1.1 | 2026-12-09 | Reviewed in meeting | Founder/CTO | Minutes/transcript captured; priorities and readiness dependencies clarified. | `Cleanbite_Meeting_Minutes_09Dec2026.pdf`, `Cleanbite_Meeting_Minutes_and_Transcript_09Dec2026.pdf` |
| 2.0 | 2026-12-29 | Draft for sign-off | Andrea Enning (Fractional CTO), for Philip Dogo (Founder/CSO) review | Upgraded to match Niyo She Builds v5 sprint brief, Dec 8/10 Niyo calls, delivery RACI, MoSCoW, acceptance/sign-off SOP, PR classes/evidence automation, clinical safety controls, and release gating. | `Niyo_SheBuilds_Project_Brief_CleanBite_v5.pdf`, Fathom calls 2026-12-08/2026-12-10, GitHub Project #16 |

**Current version:** 2.0 (Draft for sign-off)  
**Supersedes:** `Cleanbite Digital Dietetic Care Platform _ MVP PRD.md` (v1.0 baseline content retained and upgraded below)  
**Named approvers:** Philip Dogo (Founder/CSO) = clinical/business acceptance; Andrea Enning (Fractional CTO) = technical/security/ops acceptance.

---

### TL;DR

CleanBite is moving from a manual waitlist/food-service model to a clinically led digital nutrition service. This PRD defines the MVP as a **safe, synthetic-data-only staging/demo build** for the Niyo She Builds sprint, then a gated clinical pilot only after clinical, privacy, security, and regulatory readiness gates are met.

The sprint MVP uses pre-provisioned Odoo 19 Community and approved open-source/cloud services where practical. No live patient data, no live production WordPress changes, and no autonomous clinical advice are in scope for the sprint.

---

## Goals

### Business Goals

* Validate demand by measuring the funnel from visit to waitlist registration, qualified interest, and paid-care intent; numeric targets are TBD and must be measured.
* Deliver a working CleanBite demo/staging workspace for Niyo Cohort 1 sprint delivery (Pre-sprint to 8 Apr 2027 demo).
* Test the proposed package journey (including �0 15-min Clinical Fit Call and paid package pathways) in test/synthetic mode only.
* Establish an operationally safe foundation for clinician onboarding and controlled pilot launch after sign-off.

### User Goals

* Prospective patient: understand the service, submit interest safely, and know what happens next.
* Prospective patient: see clear pricing, eligibility, service limits, and human-review boundaries.
* Patient (post-gate): complete secure intake, booking, consultation, plan, and follow-up.
* Dietitian: verified role access, clear referral/human-review criteria, and access only to assigned cases.
* Founder/ops: see pipeline status, sprint progress, and evidence without manual chasing.
* Clinical lead/CSO: review governed, auditable workflows before any live clinical use.

### Non-Goals

* No live patient or special-category health data in the sprint.
* No autonomous diagnosis, triage, or unreviewed clinical advice.
* No live production WordPress modification (`cleanbite.co.uk`) during sprint.
* No live Stripe billing activation during sprint (test mode only).
* No custom native app, full NHS integration, overseas rollout, or ongoing BAU support in this sprint.
* No replacement of NHS services or emergency care.

---

## Delivery model and RACI (Niyo + CleanBite)

| Area | Niyo | CleanBite (SME) | Andrea Enning (Fractional CTO) | Philip Dogo (Founder/CSO) |
|---|---|---|---|---|
| Sprint team | Provides 5 learners + mentor/tutor/PM structure and programme process | Provides challenge and feedback | Technical lead/contact; prepares workspace and scope | Business owner; clinical decisions |
| Systems/access/licences | No promise to handle SME internal tech setup | Provides systems/access and pays required software/licences | Sets up CleanBite-owned demo stack and access | Approves business/tool decisions |
| Scope/roadmap/checklist | Touch points to align scope/roadmap/requirements | Confirms priorities | Drafts roadmap, checklist, acceptance criteria | Confirms business/clinical priorities |
| Delivery | Team delivers against agreed brief | Reviews outputs | Guides, reviews PRs/evidence, signs technical acceptance | Reviews clinical/business acceptance |
| Sign-off | Delivery/process confirmation | Final business owner | Technical/security/ops sign-off | Clinical/business sign-off |

**Touch points (from Niyo calls):** planned alignment check-ins before sprint (scope, roadmap, requirements, acceptance criteria, named contact). Touch points are not internal tech setup.

---

## Scope (MoSCoW)

### Must have (sprint)
* Odoo 19 demo/staging in CleanBite-owned environment (demo.cleanbite.co.uk target).
* MFA/RBAC, named access, synthetic test accounts (`@example.test`).
* Two-sided intake (Patient + CleanBite Clinical Academy) using synthetic data.
* Human-review stop for diabetes, severe allergy, medication (including GLP-1), eating disorder.
* AI notes `draft_unverified` only; HCPC dietitian sign-off required before clinical use.
* Backup/restore test, basic runbook, evidence pack.
* Weekly review and sign-off record.

### Should have
* GitHub Projects to Odoo sync.
* CEO plain-English sprint dashboard/explainer.
* BBB toggle/config option alongside Odoo Discuss.
* Save-session + nudge flow in test mode.

### Could have
* Extra dashboard polish.
* Additional synthetic scenarios.
* Storyboard/demo capture automation.

### Won't have (this sprint)
* Live patient data or real bookings.
* Live WordPress production changes.
* Live Stripe billing.
* Full production cutover, on-call SLA, NHS live deployment.

---

## User Stories

* As a prospective patient, I want to understand the service and submit interest safely so I can register without sharing real health data in the sprint.
* As a prospective patient, I want clear pricing, eligibility, and limits so I can make an informed decision.
* As a patient (post-gate), I want secure intake, booking, consultation, and follow-up.
* As a dietitian/CSO reviewer, I want human-review stops and draft-only AI notes so clinical risk is controlled.
* As an operations/admin user, I want to manage synthetic leads and see status with consent/logging.
* As the CTO, I want reproducible staging, access controls, and evidence so delivery is safe.
* As the founder, I want plain-English progress and acceptance evidence.

---

## Functional Requirements

* **Public/demo intake (P0):** explain service, boundaries, pricing, and next steps. Collect minimum fields. No diagnosis/medication/NHS number in public waitlist form. Synthetic data only in sprint.
* **Two-sided Odoo intake (P0):** route Patient and Clinical Academy applicants into separate pipelines.
* **Human review (P0):** flag and stop automated advice/booking for defined risk cases.
* **Access control (P0):** MFA, RBAC, least privilege, named accounts, remove temporary access at handover.
* **Booking/consultation (P1, test mode):** Odoo Appointments + test mode; configurable video provider (Odoo Discuss / BigBlueButton).
* **AI assistance (P1, gated):** admin assistance only; clinical notes remain `draft_unverified` until HCPC sign-off.
* **Evidence/dashboard (P1):** sprint status visible in Odoo/GitHub project; CEO plain-English summary.
* **Data room (P1):** DCB0129/0160 draft pack, hazard log, AI split, OSS inventory, config baseline.

---

## Acceptance criteria and sign-off SOP (brief + ticket)

### Brief level (Niyo-facing)
Use simple deliverables + success measures + checklist.

Example:
- **Deliverable:** Two-sided intake on staging with synthetic data.
- **Success measure:** Patient and Academy forms submit with `@example.test` personas and route correctly; no real patient data used.
- **Checklist:** [ ] Patient form [ ] Academy form [ ] Correct routing [ ] Synthetic-only confirmed [ ] CTO review [ ] CSO wording review

### Ticket/spec level (internal)
Use Given/When/Then acceptance criteria.

Format:
`Given [synthetic context], when [action], then [result]. Evidence: [screenshot/log/PR/demo].`

### Definition of Done
- [ ] Acceptance criteria met
- [ ] Evidence attached (screenshot/log/PR/demo link)
- [ ] No secrets/real patient data; synthetic data only
- [ ] Docs/runbook updated where needed
- [ ] CTO review done; CSO review done when clinical/business impact exists

### Sign-off record (minimum)
`Deliverable | Evidence link | CTO sign-off (name/date) | CSO sign-off (name/date) | Status (Accepted/Rejected/Deferred)`

### Workflow
`Backlog -> Ready -> In Progress -> In Review -> Accepted/Rejected -> Done` (map to GitHub Project Status / Odoo stage).

---

## Release safety / PR classes / evidence automation

This section defines how evidence is captured and which PRs can be auto-processed.

### PR class definition (working definition)
A PR class is a category of pull requests with similar risk and shape, where the same automation, guardrails, and approval rules are safe.

### Safe auto-evidence class (demo/staging)
Allowed for auto capture/check + artifact attach (human review still possible):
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

### Evidence automation
- Capture: Playwright before/after screenshots/video in clean demo environment.
- Narration/mux (optional): Presenter SDK TTS + ffmpeg mux/validation.
- Required evidence bundle: build SHA, environment, synthetic dataset ID, test result, logs, screenshots/video links, pass/fail assertions.
- Rule: video is supporting evidence, not proof alone. "Worked" means acceptance criteria met + evidence attached + sign-off recorded.

---

## Clinical safety, data, and security controls

* **Clinical safety:** DCB0129/0160 artefacts (CRMP, CRMS, CSCR, hazard log HZ-01-07), human-review stops, no autonomous clinical advice.
* **AI governance:** 30% admin AI / 70% HCPC clinician; AI notes `draft_unverified` until sign-off.
* **Data:** synthetic/anonymised only in sprint. No real patient data. No special-category health data in public forms.
* **Privacy/security:** UK GDPR/DPIA path, NCSC Cyber Essentials baseline, MFA, RBAC, audit logs where available, secrets not in git/logs/screenshots.
* **Release control:** Clinical Academy workflow may be built in staging but hidden/disabled in production until justified trial quarter, go-live gate, monitoring, and sign-off.
* **Monitoring:** uptime/error logs/alerts + UX analytics where appropriate (e.g. Clarity) with masking/consent; no health-data replay capture.

---

## User Experience (sprint demo)

**Entry:** demo landing/intake -> synthetic sign-in -> patient or academy form -> human-review check -> booking/test mode or review queue -> dashboard/evidence view.

**Edge cases:** missing required fields, invalid file type, risky clinical keyword, duplicate submission, failed sync, unavailable video provider, failed backup/restore test.

**UI notes:** clear "not medical advice / not emergency care / synthetic demo" labels; plain English; accessible forms.

---

## Milestones & Sequencing

| Phase | Target | Key deliverables | Gate |
|---|---|---|---|
| Pre-sprint | Jan-Feb 2027 | Staging Odoo, CDE, MFA/RBAC, synthetic accounts, backup/restore, project board | CTO setup complete |
| Sprint 1 | Early Mar 2027 (Week 8) | Onboarding, synthetic personas, two-sided intake, initial playbooks | Week 1 review |
| Sprint 2 | Mid Mar 2027 (Week 9) | CRM, appointments test mode, nudges, human-review stops | Week 2 review |
| Sprint 3 | Late Mar 2027 (Week 10) | Draft AI notes, safe uploads, GitHub-Odoo sync, dashboard | Week 3 review |
| Sprint 4 | Late Mar/Early Apr 2027 (Week 11) | Data room, handover, access revoke, demo readiness | Week 4 review |
| Demo & Hire | 8 Apr 2027 | Demo evidence and acceptance record | CTO + CSO sign-off |
| Post-sprint (gated) | TBD | Pilot/prod hardening, monitoring, DCB0160 deployment evidence | Formal go-live gate |

---

## Success measures (initial)

| Measure | Target (TBD where noted) | Evidence |
|---|---|---|
| Two-sided intake works | Pass with synthetic personas | Demo video/screenshots/logs |
| Human-review stops work | 100% of defined risk test cases flagged | Test cases + audit log |
| Backup/restore | 1 successful restore test | Restore log |
| Access control | MFA/RBAC verified; temp access removed | Access matrix/log |
| Sprint visibility | Founder can view status dashboard | Screenshot/demo |
| Safety | 0 real patient data records in sprint | Repo/data review |

---

## Narrative

A new joiner or learner opens the CleanBite demo workspace, signs in with a synthetic test account, and sees exactly what to do: pick a Ready ticket, follow acceptance criteria, run the flow in staging, attach evidence, and request review. The founder sees plain-English progress. The CSO sees safety controls. The CTO sees reproducible setup and sign-off. That is the MVP: safe, visible, and ready for controlled next steps.
