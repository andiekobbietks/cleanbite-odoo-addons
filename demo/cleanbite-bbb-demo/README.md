# CleanBite BBB workflow demo (frontend + fake backend)

Purpose: show a working CleanBite BBB workflow demo without a real BBB server.

## What this is
- Frontend: `index.html` (CleanBite-branded Odoo/OpenEduCat-style workflow screen).
- Fake backend: `fake_bbb_api.py` (local Python server).
- Data: synthetic only (fake names, email, phone, meeting).

## Fake BBB API endpoints (BBB-style)
The fake backend mimics the shape of common BBB API calls:
- `GET /bigbluebutton/api/create?...` returns BBB-style XML (`SUCCESS`, meetingID, passwords, createTime).
- `GET /bigbluebutton/api/join?...` returns a fake join page (role/name/meeting).
- `GET /bigbluebutton/api/isMeetingRunning?...` returns BBB-style XML.
- `GET /bigbluebutton/api/getMeetingInfo?...` returns BBB-style XML.

For production, replace base URL + checksum with a real BBB server.

## Run locally
```bash
python demo/cleanbite-bbb-demo/fake_bbb_api.py
```
Open: `http://127.0.0.1:8765/`

## Evidence screenshots
- `docs/images/cleanbite-bbb-ui-mock/16-demo-before-create.png`
- `docs/images/cleanbite-bbb-ui-mock/17-demo-after-create.png`
- `docs/images/cleanbite-bbb-ui-mock/18-demo-join-room-fake.png`
