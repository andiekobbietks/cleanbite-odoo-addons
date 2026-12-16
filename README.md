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

Same flow, two views. First = generic OpenEduCat reference. Second = CleanBite branded mock with synthetic data (fake names/contact/notes). Synthetic data only.

### 1. Configure BBB server

**Before (generic OpenEduCat)**
![Generic BBB settings](docs/images/openeducat-bbb/bbb_setting.png)

**After (CleanBite branded mock, synthetic)**
![CleanBite BBB settings](docs/images/cleanbite-bbb-ui-mock/01-cb-1-settings-focus.png)

**After (saved state)**
![CleanBite BBB settings saved](docs/images/cleanbite-bbb-ui-mock/03-cb-3-settings-saved.png)

### 2. Open appointment and create meeting

**Before (generic OpenEduCat)**
![Generic session selection](docs/images/openeducat-bbb/bbb_session_meeting.png)

**After (CleanBite branded mock, synthetic)**
![CleanBite appointments](docs/images/cleanbite-bbb-ui-mock/04-cb-4-appointments.png)

**After (appointment detail, create meeting button)**
![CleanBite create meeting](docs/images/cleanbite-bbb-ui-mock/05-cb-5-create-button.png)

### 3. Meeting wizard

**Before (generic OpenEduCat)**
![Generic BBB wizard](docs/images/openeducat-bbb/bbb_wizard.png)

**After (CleanBite branded mock, synthetic)**
![CleanBite BBB wizard](docs/images/cleanbite-bbb-ui-mock/06-cb-6-wizard.png)

### 4. Invitation links and email

**Before (generic OpenEduCat links)**
![Generic BBB attendee links](docs/images/openeducat-bbb/bbb_attendee.png)

**After (CleanBite branded mock, synthetic links)**
![CleanBite BBB invitations](docs/images/cleanbite-bbb-ui-mock/07-cb-7-invitations.png)

**Before (generic OpenEduCat email)**
![Generic BBB email](docs/images/openeducat-bbb/bbb_email.png)

**After (CleanBite branded mock, synthetic email)**
![CleanBite BBB email](docs/images/cleanbite-bbb-ui-mock/08-cb-8-email.png)

### 5. Live consultation and follow-up

**Before (generic):** OpenEduCat docs show create/join flow; live room/follow-up captured as CleanBite mock states below.

**After (CleanBite branded mock, live room, synthetic)**
![CleanBite live consultation](docs/images/cleanbite-bbb-ui-mock/09-cb-9-live.png)

**After (CleanBite branded mock, follow-up note, synthetic)**
![CleanBite follow-up](docs/images/cleanbite-bbb-ui-mock/10-cb-10-followup.png)

Full detail: `docs/cleanbite-bbb-ui-workflows-branded.md`

## Contents
- `docs/odoo20-ai-clinical-gated-note.md` - Odoo 20 AI video transcript (cleaned) + CleanBite gated-phase interpretation.
- `docs/openeducat-bbb-ui-workflows.md` - OpenEduCat BBB UI workflow screenshots (attributed) mapped to CleanBite use.
- `docs/cleanbite-bbb-ui-workflows-branded.md` - Generic then CleanBite branded flow (synthetic data), with before/after mapping.
- `docs/cleanbite-bbb-ui-mock/index.html` - local HTML mock used to generate CleanBite branded screenshots.
- `docs/images/openeducat-bbb/` - reference screenshots used by the BBB workflow doc.
- `docs/images/cleanbite-bbb-ui-mock/` - CleanBite branded synthetic UI screenshots.
- `.github/workflows/docs-check.yml` - CI check for required docs and screenshot files.
