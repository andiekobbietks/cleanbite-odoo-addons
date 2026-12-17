# CleanBite Odoo Addons

Private working repo for CleanBite greenfield Odoo addons and planning notes.

## Purpose
- Build a CleanBite prototype workflow on Odoo (waitlist -> CRM -> booking -> meeting -> follow-up).
- Keep custom CleanBite code separate from Odoo core and third-party code.
- Use synthetic (fake) data only during prototype/testing.

## Current status
- Repo created: 2026-12-16.
- No addon code yet. Planning/docs started.

## How the repos work together (orchestration)
This repo is the main place for CleanBite-specific work. The other forks are reference/source repos.

1. **`cleanbite-odoo-addons` (this repo)**
   - Runs/holds: CleanBite custom Odoo addon(s) (greenfield), config, docs, and demo setup files.
   - Role: the CleanBite workflow glue (branding, field mapping, flow rules, handover notes).

2. **`andiekobbietks/calendar` (fork of OCA/calendar)**
   - Runs/holds: open Odoo addons from OCA, mainly `resource_booking` (and `calendar_public_holiday` in the repo).
   - Role: booking/resource scheduling capability that Odoo can install as an addon.

3. **`andiekobbietks/bigbluebutton` (fork of BigBlueButton)**
   - Runs/holds: the BigBlueButton open-source video meeting platform source (server/web app/API), not an Odoo addon.
   - Role: optional separate video meeting service. Odoo would connect to it through its API/connector, only if Odoo Discuss is not enough.

## Modules planned to run in the Codespace demo (Odoo 19 prototype)
No AI/LLM model runs by default. The first demo is Odoo modules plus PostgreSQL.

| Module/service | Where it comes from | What it does in the demo |
|---|---|---|
| PostgreSQL | Container image | Stores Odoo data (synthetic demo data only). |
| Odoo core (`base`, `web`, `mail`) | Odoo Community | Core system, users, UI, messages/activity base. |
| `contacts` | Odoo Community | Stores people/organisation records (fake demo contacts). |
| `crm` | Odoo Community | Tracks waitlist leads and stages (new, contacted, booked). |
| `website` | Odoo Community | Public pages and web form support. |
| `survey` or website form | Odoo Community | Waitlist/intake questions (minimum data in early phase). |
| `calendar` | Odoo Community | Appointment/meeting records. |
| `im_livechat`/Discuss mail features (`mail`, Discuss) | Odoo Community | Internal chat and simple meeting/call workflow for demo. |
| `resource_booking` | OCA/calendar fork (open addon) | Booking and resource scheduling logic. |
| `cleanbite_waitlist` (planned) | This repo | CleanBite-specific fields, consent tags, form mapping, wording. |
| `cleanbite_branding` (planned) | This repo | CleanBite look and mobile-first demo tweaks. |

## Optional later (separate service, not in first Odoo-only demo)
| Component | Where it comes from | What it does |
|---|---|---|
| BigBlueButton server | BigBlueButton fork/reference + deployed BBB service | Video rooms, join links, moderator/attendee roles, recordings. |
| BBB Odoo connector addon | Open/paid connector chosen by version | Connects Odoo calendar/event to BBB API. |

## Boundaries
- No real patient data.
- No clinical go-live from this prototype.
- Clinical records/AI/special-category data = separate gated phase (human review, DPIA, access controls, audit log, Clinical Lead sign-off, Phil SRO go/no-go).
- Third-party/Odoo core components keep their own licences; track exact versions in SBOM.

## Before and after (BBB consultation flow)

Same flow, two views. First = generic OpenEduCat reference. Second = CleanBite version using an Odoo/OpenEduCat-style backend layout (faithful to the OpenEduCat/Odoo screenshots) with CleanBite branding and synthetic data (fake names/contact/notes). Synthetic data only.

### 1. Configure BBB server

**Before (generic OpenEduCat)**
![Generic BBB settings](docs/images/openeducat-bbb/bbb_setting.png)

**After (CleanBite, Odoo/OpenEduCat-style layout, synthetic)**
![CleanBite Odoo style settings](docs/images/cleanbite-bbb-ui-mock/11-oe-1-settings.png)

### 2. Open appointment and create meeting

**Before (generic OpenEduCat)**
![Generic session selection](docs/images/openeducat-bbb/bbb_session_meeting.png)

**After (CleanBite appointments list, Odoo/OpenEduCat-style layout, synthetic)**
![CleanBite Odoo style appointments](docs/images/cleanbite-bbb-ui-mock/12-oe-2-appointments.png)

**After (CleanBite appointment form, create meeting button, synthetic)**
![CleanBite Odoo style create meeting](docs/images/cleanbite-bbb-ui-mock/13-oe-3-create.png)

### 3. Meeting wizard

**Before (generic OpenEduCat)**
![Generic BBB wizard](docs/images/openeducat-bbb/bbb_wizard.png)

**After (CleanBite, Odoo/OpenEduCat-style layout, synthetic)**
![CleanBite Odoo style wizard](docs/images/cleanbite-bbb-ui-mock/14-oe-4-wizard.png)

### 4. Invitation links and email

**Before (generic OpenEduCat links)**
![Generic BBB attendee links](docs/images/openeducat-bbb/bbb_attendee.png)

**Before (generic OpenEduCat email)**
![Generic BBB email](docs/images/openeducat-bbb/bbb_email.png)

**After (CleanBite invitations + follow-up, Odoo/OpenEduCat-style layout, synthetic)**
![CleanBite Odoo style invitations and follow-up](docs/images/cleanbite-bbb-ui-mock/15-oe-5-followup.png)

### 5. Prototype mock (kept)

The earlier custom CleanBite prototype mock is kept for quick UI exploration:
- `docs/cleanbite-bbb-ui-mock/index.html` (custom prototype)
- `docs/cleanbite-bbb-ui-mock/openeducat-style.html` (Odoo/OpenEduCat-style layout prototype, synthetic)
- Screenshots: `docs/images/cleanbite-bbb-ui-mock/`

Full detail: `docs/cleanbite-bbb-ui-workflows-branded.md`

## Codespace setup (Odoo 19 demo, not local PC)

Use a GitHub Codespace so Odoo core is cloned in the cloud (local C: disk is tight).

Files:
- `.devcontainer/devcontainer.json` - Codespace config (port 8069, runs setup script).
- `scripts/setup_codespace.sh` - shallow sparse clone of Odoo 19 + OCA calendar inside Codespace.
- `docker-compose.yml` - PostgreSQL for Odoo.
- `odoo.conf` - local Odoo config (synthetic demo only).

After Codespace starts:
```bash
docker compose up -d db
. .codespace/venv/bin/activate
python .codespace/odoo/odoo-bin -c odoo.conf
```

Or use the one-command demo start (creates DB, installs CleanBite addon, starts fake BBB + Odoo):
```bash
bash scripts/start_demo.sh
```

Demo login (Odoo): `admin` / `admin` (local demo only, synthetic data).

Open forwarded port 8069.

## Working frontend dummy (fake BBB backend)

This is a local demo with a fake BBB-style API (not a real BBB server). It shows the workflow working end-to-end in the UI.

**Before create (working frontend, synthetic data)**
![Demo before create](docs/images/cleanbite-bbb-ui-mock/16-demo-before-create.png)

**After create (fake BBB API response + join links)**
![Demo after create](docs/images/cleanbite-bbb-ui-mock/17-demo-after-create.png)

**Fake join room page (role-specific link)**
![Demo join room](docs/images/cleanbite-bbb-ui-mock/18-demo-join-room-fake.png)

Run locally:
```bash
python demo/cleanbite-bbb-demo/fake_bbb_api.py
```

## Enterprise "Upgrade" apps hidden in this demo

Community Odoo lists Enterprise stub apps with a teal **Upgrade** button. They are not installed and not needed for this demo. The `cleanbite_bbb` addon hides all 20 of them (`application = False`) in `addons/cleanbite_bbb/data/hide_enterprise_upgrades.xml`.

Full list, measured in the demo database on 2026-12-17 (licence `OEEL-1`, `application = true` before hiding):

| Technical name | App name shown |
|---|---|
| `accountant` | Accounting |
| `appointment` | Appointments |
| `helpdesk` | Helpdesk |
| `hr_appraisal` | Appraisal |
| `industry_fsm` | Field Service |
| `knowledge` | Knowledge |
| `marketing_automation` | Marketing Automation |
| `mrp_plm` | Product Lifecycle Management (PLM) |
| `mrp_workorder` | MRP II |
| `planning` | Planning |
| `quality_control` | Quality |
| `sale_amazon` | Amazon Connector |
| `sale_subscription` | Subscriptions |
| `sign` | Sign |
| `social` | Social Marketing |
| `stock_barcode` | Barcode |
| `timesheet_grid` | Timesheets |
| `voip` | Phone |
| `web_mobile` | Android & iPhone |
| `web_studio` | Studio |

Count: 20 modules. Regenerate the list any time with `scripts/list_enterprise_stubs.py` inside the Codespace.

**Before hiding (Apps list with Upgrade buttons)**
![Apps list before hiding, scroll position 1](docs/images/odoo-enterprise-upgrade/before-01.png)
![Apps list before hiding, scroll position 2](docs/images/odoo-enterprise-upgrade/before-02.png)
![Apps list before hiding, scroll position 3](docs/images/odoo-enterprise-upgrade/before-03.png)
![Apps list before hiding, scroll position 4](docs/images/odoo-enterprise-upgrade/before-04.png)

**After hiding (same Apps list, no Upgrade cards)**
![Apps list after hiding, scroll position 1](docs/images/odoo-enterprise-upgrade/after-01.png)
![Apps list after hiding, scroll position 2](docs/images/odoo-enterprise-upgrade/after-02.png)

Note: hiding applies when `cleanbite_bbb` is installed or upgraded. A later base module upgrade or a full database rebuild can bring the stubs back, in which case re-running the `cleanbite_bbb` upgrade hides them again.

## CleanBite consultation flow in Odoo (live screenshots)

Real screenshots from the demo Codespace (Odoo 19, synthetic data only). Flow: open appointment, create BBB meeting, join links created, follow-up note, mark completed.

**Step 1: Open the synthetic appointment (CleanBite fields and header buttons)**
![Appointment form with CleanBite group](docs/images/cleanbite-consultation-flow/02-form-hash.png)

**Step 2: CleanBite client fields and follow-up section**
![Appointment form scrolled to CleanBite group](docs/images/cleanbite-consultation-flow/06-form-scrolled.png)

**Step 3: Create BBB Meeting wizard**
![Create BBB Meeting wizard](docs/images/cleanbite-consultation-flow/07-wizard.png)

**Step 4: Room ready, join links created, invite noted in chatter**
![Meeting created with moderator and attendee join links](docs/images/cleanbite-consultation-flow/08-after-create.png)

Note: join links point to `127.0.0.1:8765`, the fake BBB API running inside the Codespace. A real BBB server uses its public URL instead.

**Step 5: Follow-up note entered, then Mark Completed**
![Follow-up note entered after meeting creation](docs/images/cleanbite-consultation-flow/10-completed.png)

**Step 6: Attendee opens the attendee join link (fake BBB room)**
![Attendee join page on the fake BBB server](docs/images/cleanbite-consultation-flow/12-attendee-join.png)

**Step 7: Moderator opens the moderator join link (fake BBB room)**
![Moderator join page on the fake BBB server](docs/images/cleanbite-consultation-flow/13-moderator-join.png)

**Fake BBB demo home page (same demo server, port 8765)**
![Fake BBB demo home page](docs/images/cleanbite-consultation-flow/11-demo-root.png)

Note: Steps 6 and 7 are fake join pages served by `demo/cleanbite-bbb-demo/fake_bbb_api.py` inside the Codespace. They prove the role-specific link flow end to end. A real BigBlueButton server replaces this page with the live video room.

## Real BBB room (public test server, synthetic names only)

A real BigBlueButton meeting was created and joined on the public Blindside test server (the testing server published in the official Greenlight install script). Both roles joined the same live room. Screenshots below are from the real BBB web client.

Important limits: this public test server is for testing only, is open to anyone who knows the meeting ID, and must never be used for real consultations or real patient data. Production needs a dedicated BigBlueButton 4.0 server (Ubuntu 24.04, 8 cores, 16 GB RAM, own domain with TLS), then set its URL and secret in Odoo Settings under CleanBite BBB. The demo secret is not reproduced in this repo.

**Step 8: Moderator joins, audio settings prompt (real BBB client)**
![Real BBB audio settings prompt for moderator](docs/images/cleanbite-consultation-flow/14-real-bbb-moderator-stage1.png)

**Step 9: Moderator in the real room (presenter tools, joined audio)**
![Real BBB room from moderator view](docs/images/cleanbite-consultation-flow/15-real-bbb-moderator-room.png)

**Step 10: Attendee in the same real room (2 users listed)**
![Real BBB room from attendee view](docs/images/cleanbite-consultation-flow/15-real-bbb-attendee-room.png)

The default slide in these shots is the test server's own service notice. It is not CleanBite content.

## Contents
- `docs/odoo20-ai-clinical-gated-note.md` - Odoo 20 AI video transcript (cleaned) + CleanBite gated-phase interpretation.
- `docs/openeducat-bbb-ui-workflows.md` - OpenEduCat BBB UI workflow screenshots (attributed) mapped to CleanBite use.
- `docs/cleanbite-bbb-ui-workflows-branded.md` - Generic then CleanBite branded flow (synthetic data), with before/after mapping.
- `docs/cleanbite-bbb-ui-mock/index.html` - local HTML mock used to generate CleanBite branded screenshots.
- `demo/cleanbite-bbb-demo/` - working frontend dummy + fake BBB-style API backend (synthetic).
- `docs/images/openeducat-bbb/` - reference screenshots used by the BBB workflow doc.
- `docs/images/cleanbite-bbb-ui-mock/` - CleanBite branded synthetic UI screenshots.
- `docs/images/odoo-enterprise-upgrade/` - Apps list screenshots before and after hiding Enterprise Upgrade cards.
- `docs/images/cleanbite-consultation-flow/` - Live Odoo screenshots of the CleanBite consultation flow (synthetic data).
- `docs/blindside-test-server-specs.md` - Blindside BBB test server dossier: derived specs, age since 2011, hardening assessment, breach and advisory record.
- `docs/sources/external-links/` - Offline copies of external source pages linked from the docs, with manifest and index. CSS, JS and media are localised under `assets/` by `scripts/archive_offline.py` so static pages render offline. Demo secret redacted where present.
- `scripts/` - Reproducible helper scripts (capture, archive, replay, probes). Demo secret is read from the `BBB_DEMO_SECRET` environment variable only, never stored in the repo.
- `docs/openeducat-community-ui-reference/` - extracted OpenEduCat Community (LGPL) UI assets for reference (not BBB Enterprise module).
- `.github/workflows/docs-check.yml` - CI check for required docs and screenshot files.
