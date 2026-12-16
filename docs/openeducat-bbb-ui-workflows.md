# OpenEduCat BBB Integration: UI Workflows and CleanBite Mapping

Date: 2026-12-16
Repo: https://github.com/andiekobbietks/cleanbite-odoo-addons

## Source (evidence)
- OpenEduCat docs page (Odoo 18): https://doc.openeducat.org/18.0/applications/Bigbluebutton/bbb-configure.html
- OpenEduCat BBB integration overview: https://openeducat.org/integrations/bigbluebutton/
- OpenEduCat BBB new docs: https://newdocs.openeducat.org/integrations/bigbluebutton/
- Screenshots below were downloaded from OpenEduCat docs (`/_images/bbb_*.png`) on 2026-12-16 for reference and attribution. They are OpenEduCat screenshots, not CleanBite screenshots.

## Capture rule (for future CleanBite prototype screenshots)
For each CleanBite capture pass:
- Use synthetic data only.
- Show cursor clearly on the clicked control.
- Add a red highlight box around the active field/button.
- Capture before click, during modal/form state, after save/result.
- Name files: `YYYY-MM-DD_HHMM_flow-step_state_device.png`.

## Workflow 1: Configure BBB server in Odoo settings

### UI flow (OpenEduCat)
1. Admin opens **Settings -> Online Tools Integration**.
2. Admin enters **BigBlueButton Secret Key** and **BigBlueButton URL**.
3. Admin clicks **Save**.

### Screenshots (source: OpenEduCat docs)

![BBB settings fields](images/openeducat-bbb/bbb_setting.png)
*Attribution: OpenEduCat docs screenshot (`bbb_setting.png`). Shows BBB URL/secret fields in settings.*

![BBB settings saved](images/openeducat-bbb/bbb_setting_save.png)
*Attribution: OpenEduCat docs screenshot (`bbb_setting_save.png`). Shows settings after save action.*

### Microinteractions to capture in CleanBite pass
- Cursor on Settings menu item.
- Cursor entering BBB URL field (focus state).
- Cursor entering secret field (masked input state).
- Cursor on Save button (hover/pressed state).
- Success/confirmation state after save.

### CleanBite use
- CleanBite admin sets the BBB server once (`meet.cleanbite...` URL + shared secret).
- Only admin role can see/edit this.
- In CleanBite, add a test-connection status (green/red) and audit log entry for changes.

## Workflow 2: Open a booked session and start online meeting

### UI flow (OpenEduCat)
1. Staff opens **Time Table -> Timetable -> Sessions**.
2. Staff selects the session.
3. Staff clicks **Online Meetings**.
4. Calendar/session details open.

### Screenshots (source: OpenEduCat docs)

![Session selected](images/openeducat-bbb/bbb_session_meeting.png)
*Attribution: OpenEduCat docs screenshot (`bbb_session_meeting.png`). Shows session selection with online meeting action.*

![Create BigBlueButton meeting button](images/openeducat-bbb/bbb_create_bbb.png)
*Attribution: OpenEduCat docs screenshot (`bbb_create_bbb.png`). Shows calendar/details with Create BigBlueButton Meeting button.*

### Microinteractions to capture in CleanBite pass
- Cursor selecting the correct appointment/session row.
- Cursor on "Online Meetings" button.
- Calendar modal opening (state change).
- Cursor on "Create BigBlueButton Meeting".
- Disabled/loading state while meeting is created.

### CleanBite use
- Replace "timetable session" with "dietitian appointment".
- Dietitian/admin opens a booked consultation and creates a BBB room from the appointment.
- CleanBite should auto-fill appointment title, time, dietitian (moderator), client (attendee).

## Workflow 3: Configure meeting options (wizard)

### UI flow (OpenEduCat)
1. Wizard opens after clicking **Create BigBlueButton Meeting**.
2. Staff sets options: invite via email, attendee password, moderator password, welcome string.
3. Staff clicks **Create Meeting**.

### Screenshot (source: OpenEduCat docs)

![Create meeting wizard](images/openeducat-bbb/bbb_wizard.png)
*Attribution: OpenEduCat docs screenshot (`bbb_wizard.png`). Shows meeting creation wizard/options.*

### Microinteractions to capture in CleanBite pass
- Cursor toggling "Invite via Email".
- Cursor entering welcome text.
- Password field focus/masked state.
- Cursor on "Create Meeting".
- Validation error state (missing required field) and success state.

### CleanBite use
- Defaults for CleanBite 1-to-1 consult: moderator = dietitian, attendee = client, invite by email on.
- Welcome text should be plain and clinical-safe (no diagnosis claims).
- Recording should be off by default for pilot; if on, require explicit consent and retention rule.
- Add "waiting room/moderator approval" option when available.

## Workflow 4: Invitation links and attendee access

### UI flow (OpenEduCat)
1. After meeting creation, invitation/attendee links are shown in an Invitations tab.
2. Attendee receives email with join link.

### Screenshots (source: OpenEduCat docs)

![Attendee invitation links](images/openeducat-bbb/bbb_attendee.png)
*Attribution: OpenEduCat docs screenshot (`bbb_attendee.png`). Shows attendee invitation links/tab.*

![Invitation email](images/openeducat-bbb/bbb_email.png)
*Attribution: OpenEduCat docs screenshot (`bbb_email.png`). Shows invitation email with join link.*

### Microinteractions to capture in CleanBite pass
- Cursor copying join link.
- "Copied" confirmation state.
- Email preview before send.
- Sent state / delivery error state.
- Mobile email view and mobile join-link tap.

### CleanBite use
- Client gets a clear "Join consultation" link (email/SMS/portal as agreed).
- Dietitian gets moderator link.
- Links should be time-bound and role-specific.
- CleanBite should show "Join now" button inside Odoo appointment for staff.

## Workflow 5: Live session and follow-up (to capture in CleanBite prototype)

No OpenEduCat screenshot was captured in this pass for the in-room BBB session or post-session follow-up. This must be captured in the CleanBite prototype when BBB is connected.

### States to capture
- Dietitian joins as moderator (cursor on Join).
- Client joins as attendee (mobile screen).
- Mic/camera permission prompt.
- Waiting/room ready state.
- Screen share active.
- Shared notes/chat active.
- End meeting confirmation.
- Post-meeting follow-up note saved in Odoo (synthetic data).

### CleanBite use
- 1-to-1 dietitian consultation: video/audio/chat/screen share.
- Group class later: breakout rooms/polls (only if needed).
- After call: Odoo stores appointment status, attendance, and follow-up note. No clinical auto-write without human review.

## CI/CD (repo)

- Workflow: `.github/workflows/docs-check.yml`
- What it checks on push/PR: required docs exist, referenced image files exist, basic markdown link/path scan.
- Purpose: keep documentation and screenshot evidence from breaking as the repo grows.

## Notes
- This document maps OpenEduCat's BBB flow to CleanBite. It does not claim OpenEduCat Enterprise code is reusable in CleanBite.
- For CleanBite, build integration code in this repo and follow licence/SBOM rules.
