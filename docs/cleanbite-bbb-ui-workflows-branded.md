# CleanBite BBB UI Workflows (Generic then CleanBite branded)

Date: 2026-12-16  
Repo: https://github.com/andiekobbietks/cleanbite-odoo-addons

## What this is
- A scrollable view: **generic OpenEduCat BBB flow first**, then **CleanBite branded version**.
- Purpose: show how the same flow looks before and after CleanBite branding and wording.
- Data rule: **synthetic data only** (fake names, fake emails, fake phone numbers, fake notes).

## Sources used
- OpenEduCat BBB guide (screenshots/source): https://doc.openeducat.org/18.0/applications/Bigbluebutton/bbb-configure.html
- CleanBite logo/brand files (local): `C:\Users\Admin\Desktop\Cleanbite\01 Brand Kit\` (main logo, brand CSS, capture).
- CleanBite waitlist form evidence (local): `C:\Users\Admin\Desktop\Cleanbite-Jotform-Evidence\jotform-public.html` (Jotform 263317370896062, fields: name, email, phone, primary health goal).
- BBB platform: https://docs.bigbluebutton.org/4.0/administration/install/

## Synthetic data used (applies to all flows below)
| Field | Synthetic value |
|---|---|
| Dietitian (moderator) | Amina Okafor |
| Client (attendee) | Jordan Mensah |
| Client email | jordan.mensah@example.test |
| Client phone | +44 7700 900123 |
| Primary health goal (from waitlist) | Type 2 diabetes support |
| Appointment | Tue 22 Dec 2026, 10:00-10:45 (UK) |
| Appointment title | Initial dietitian consultation (synthetic) |
| BBB server URL | https://meet.cleanbite.example.test/bigbluebutton/ |
| BBB secret | masked (`********`) |
| Moderator join link | https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=moderator |
| Attendee join link | https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=attendee |

No real patient data. No real clinical record.

---

# Part A: Generic OpenEduCat flow (reference)

These screenshots are OpenEduCat docs screenshots (attributed). They show the real OpenEduCat BBB UI pattern. The synthetic data above is the CleanBite mapping for the same steps.

## A1. Configure BBB server (generic)

OpenEduCat UI: Settings -> Online Tools Integration -> enter BBB Secret Key and BBB URL -> Save.

Synthetic CleanBite mapping for this same step:
- BBB URL = `https://meet.cleanbite.example.test/bigbluebutton/`
- BBB Secret Key = stored by admin only (masked)
- User = CleanBite admin

![Generic BBB settings fields](images/openeducat-bbb/bbb_setting.png)
*Attribution: OpenEduCat docs (`bbb_setting.png`).*

![Generic BBB settings saved](images/openeducat-bbb/bbb_setting_save.png)
*Attribution: OpenEduCat docs (`bbb_setting_save.png`).*

## A2. Open session and create online meeting (generic)

OpenEduCat UI: Time Table -> Timetable -> Sessions -> select session -> Online Meetings -> Create Bigbluebutton Meeting.

Synthetic CleanBite mapping:
- Session = "Initial dietitian consultation (synthetic)"
- Client = Jordan Mensah
- Dietitian = Amina Okafor

![Generic session selection](images/openeducat-bbb/bbb_session_meeting.png)
*Attribution: OpenEduCat docs (`bbb_session_meeting.png`).*

![Generic create BigBlueButton meeting button](images/openeducat-bbb/bbb_create_bbb.png)
*Attribution: OpenEduCat docs (`bbb_create_bbb.png`).*

## A3. Meeting wizard (generic)

OpenEduCat UI: set invite by email, attendee password, moderator password, welcome string -> Create Meeting.

Synthetic CleanBite mapping:
- Invite via email = on (to jordan.mensah@example.test)
- Moderator = Amina Okafor
- Attendee = Jordan Mensah
- Welcome = "Welcome to your CleanBite consultation. Your dietitian will admit you shortly."
- Recording = off by default for pilot

![Generic BBB meeting wizard](images/openeducat-bbb/bbb_wizard.png)
*Attribution: OpenEduCat docs (`bbb_wizard.png`).*

## A4. Invitation links and email (generic)

OpenEduCat UI: meeting created, invitation URLs shown, attendee receives email.

Synthetic CleanBite mapping:
- Moderator link goes to Amina Okafor
- Attendee link goes to Jordan Mensah
- Email subject: "Your CleanBite consultation link (Tue 22 Dec 2026, 10:00-10:45 UK)"

![Generic attendee invitation links](images/openeducat-bbb/bbb_attendee.png)
*Attribution: OpenEduCat docs (`bbb_attendee.png`).*

![Generic invitation email](images/openeducat-bbb/bbb_email.png)
*Attribution: OpenEduCat docs (`bbb_email.png`).*

## A5. Live session and follow-up (generic mapping)

OpenEduCat docs show the create/join flow; the live room and post-session follow-up need CleanBite prototype capture when connected.

Synthetic CleanBite mapping:
- Moderator joins BBB room, admits client.
- Client joins from email link.
- Shared notes/screen share used for diet plan discussion.
- After call: Odoo appointment marked completed, human-entered follow-up note saved.

---

# Part B: CleanBite branded version (same flow, synthetic data)

These screenshots are CleanBite-branded UI mockups generated from a local HTML mock (`docs/cleanbite-bbb-ui-mock/index.html`) using Playwright and Chrome. They show the intended CleanBite look and the same flow states. Red box = active area. Black cursor = click target.

## B1. Settings: enter BBB URL (cursor on active field)

![CleanBite settings focus](images/cleanbite-bbb-ui-mock/01-cb-1-settings-focus.png)

What changed for CleanBite: CleanBite logo, green brand colours, "CleanBite Workspace" name, CleanBite meeting server URL (`meet.cleanbite.example.test`).

## B2. Settings: save connection (cursor on Save)

![CleanBite settings save](images/cleanbite-bbb-ui-mock/02-cb-2-settings-save.png)

State change: BBB URL and masked secret are filled; cursor moves to Save.

## B3. Settings: saved confirmation

![CleanBite settings saved](images/cleanbite-bbb-ui-mock/03-cb-3-settings-saved.png)

State change: confirmation banner appears with synthetic save time and admin name.

## B4. Appointments: select booking (cursor on Online Meeting)

![CleanBite appointments list](images/cleanbite-bbb-ui-mock/04-cb-4-appointments.png)

What changed for CleanBite: appointments are dietitian consultations (not school sessions). Synthetic clients come from waitlist-style data (Jordan Mensah, Type 2 diabetes support, contact details).

## B5. Appointment detail: create BBB meeting (cursor on button)

![CleanBite appointment detail](images/cleanbite-bbb-ui-mock/05-cb-5-create-button.png)

What changed for CleanBite: consultation title, client contact details, health goal, dietitian name, and "No room created yet" status.

## B6. Wizard: meeting options (cursor on Create Meeting)

![CleanBite meeting wizard](images/cleanbite-bbb-ui-mock/06-cb-6-wizard.png)

State change: modal opens. CleanBite defaults shown: moderator dietitian, attendee client, invite by email, welcome text, recording off by default.

## B7. Meeting created: invitation links (cursor on Copy link)

![CleanBite invitations](images/cleanbite-bbb-ui-mock/07-cb-7-invitations.png)

State change: room is ready. Moderator and attendee links are separated. Copy-link action is highlighted.

## B8. Client email invite (cursor on Join consultation)

![CleanBite email invite](images/cleanbite-bbb-ui-mock/08-cb-8-email.png)

What changed for CleanBite: branded sender, plain language, consultation time, join button, synthetic contact details.

## B9. Live consultation room (cursor on End)

![CleanBite live consultation](images/cleanbite-bbb-ui-mock/09-cb-9-live.png)

State change: live meeting with moderator/attendee labels and shared notes. Recording is off. This is a branded mock of the in-room context; real BBB room UI will come from BBB server.

## B10. Post-session follow-up (cursor on Save note)

![CleanBite follow-up](images/cleanbite-bbb-ui-mock/10-cb-10-followup.png)

State change: meeting ended, attendance marked, dietitian enters follow-up note manually. No automatic clinical record write.

## How CleanBite can leverage each flow

| Flow | CleanBite use | Microinteraction/state to test |
|---|---|---|
| Settings | Connect one BBB server for consultations | Field focus, masked secret, save, saved banner, error state |
| Appointments list | See booked consults from waitlist/CRM flow | Row select, status badge, Online Meeting button hover/press |
| Appointment detail | Confirm who/when/goal before creating room | Create button disabled/loading/ready, missing-data warning |
| Wizard | Set moderator/attendee/message safely | Toggle invite, validation, password visibility, create loading |
| Invitations | Send correct role-specific links | Copy confirmation, email queued/sent/failed, mobile link tap |
| Email | Clear client join experience | Join button, mobile layout, expired-link message |
| Live room | Run 1-to-1 telehealth consult | Mic/camera permission, waiting room, share screen, end confirm |
| Follow-up | Capture admin outcome safely | Completed status, attendance, manual note save, audit trail |

## Part C: Odoo/OpenEduCat-style layout mock (CleanBite branded, synthetic)

This version keeps the same flow but uses an Odoo/OpenEduCat-style backend layout (top bar, settings form, list view, form view, wizard modal, invitations/follow-up) so it sits closer to the real OpenEduCat/Odoo UI shown in the generic screenshots. It is still a static HTML mock (not a running Odoo instance).

- Mock HTML: `docs/cleanbite-bbb-ui-mock/openeducat-style.html`
- Screenshots:
  - `docs/images/cleanbite-bbb-ui-mock/11-oe-1-settings.png`
  - `docs/images/cleanbite-bbb-ui-mock/12-oe-2-appointments.png`
  - `docs/images/cleanbite-bbb-ui-mock/13-oe-3-create.png`
  - `docs/images/cleanbite-bbb-ui-mock/14-oe-4-wizard.png`
  - `docs/images/cleanbite-bbb-ui-mock/15-oe-5-followup.png`

## Notes / limits
- Generic Part A images are OpenEduCat screenshots (reference only).
- CleanBite Part B/C images are mockups, not a live Odoo/BBB deployment.
- The Odoo/OpenEduCat-style mock follows the observed layout pattern from OpenEduCat/Odoo backend screenshots; it is not copied OpenEduCat Enterprise code.
- Real cursor position in a live app should be captured with OS/browser screenshot tooling during a real demo run; these mockups include a visible cursor overlay to show intended click targets.
- OpenEduCat Enterprise code is not copied into this repo. CleanBite implementation should be built in `cleanbite-odoo-addons` and checked for licence/SBOM.
