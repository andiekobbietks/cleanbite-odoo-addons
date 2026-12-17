# Blindside BBB Test Server: Specs, Age, Hardening and Breach Record

Server: `test-install.blindsidenetworks.com` (BigBlueButton API)
Dossier date: 2026-12-17
Purpose: evidence for CleanBite demo decisions. Synthetic data only. No real patient data, ever, on this server.

## Verdict first

- Hardened enough for synthetic demos on the public internet: yes.
- Hardened enough for production, real consultations, recordings of real people, or any personal or health data: no. By design it is a public, open, shared test server with a published demo secret.
- Age: documented running since at least 2011-10-21. That is 5,536 days (15.1 years) to 2026-12-17 (computed).
- Breaches of this server: none found by the searches listed below. That is "not found by those methods", not proof that none ever happened.
- BigBlueButton product vulnerabilities: many, patched continuously. Latest GitHub advisories were published 2026-12-15, two days before this dossier. Patch level of this test server cannot be confirmed (its version endpoint returns 404).
- Future: its own default slide says "This service is being retired" (seen in our 2026-12-17 screenshots). Plan on it disappearing.

## Specs, with basis and confidence

| Spec | Value | Basis | Confidence |
|---|---|---|---|
| Pool size | 4 IPs (2 IPv4 + 2 IPv6), likely 2 servers | Measured DNS over 10 resolutions; all reverse to EC2 `compute-1` names | High (4 IPs); medium (2 servers dual-stack) |
| Cloud and region | AWS EC2, US-East, Ashburn Virginia, AS14618 Amazon | Measured reverse DNS and IP-info for all 4 IPs | High |
| Web server | Apache 2.4.52 (Ubuntu) | Measured HTTP `Server` header, 2026-12-17 | High |
| OS generation | Likely Ubuntu 22.04 | Inferred: Apache 2.4.52 is the Ubuntu 22.04 package base; BBB 3.0 installs on Ubuntu 22.04 | Medium |
| BBB generation | Likely 3.x-era install | Inferred from OS generation; BBB 4.0 targets Ubuntu 24.04 | Medium (about 60%) |
| TLS certificate | Amazon cert for `test-install.blindsidenetworks.com`, expires 2027-04-07, same on all 4 IPs | Measured per-IP TLS fetch | High |
| Latency from this PC | TCP+TLS handshake: min 165.5 ms, median 174.8 ms, mean 177.6 ms, p95 193.5 ms, stdev 10.0 ms (n=30) | Measured, computed by script (`scripts/probe_public.py`) | High for numbers |
| Max users per meeting | 10 (`maxUsers=10`) | Measured: `getMeetingInfo` on a probe meeting created 2026-12-17 | High |
| Meeting duration field | `duration=10` returned on create and info, meaning unconfirmed | Measured API field | Low. Needs a timed 11-minute join test |
| Recording on probe meeting | `recording=false` (we did not request recording) | Measured API field | High for that meeting |
| API version endpoint | Absent (404 signed and unsigned) | Measured | High |
| CPU, RAM, disk, bandwidth per node | Unknown. No external probe can read them | Absence of evidence, stated plainly | Judgement only: about 50% on BBB production sizing (8 cores, 16 GB), 30% on dev minimum (4 cores, 8 GB), 20% other. Low confidence. |

Official BBB sizing for a self-hosted production server (BBB 3.0 docs): Ubuntu 22.04, 16 GB RAM, 8 CPU cores, 500 GB disk for recordings (50 GB if recording disabled), 250 Mbit/s symmetrical bandwidth, IPv4 and IPv6. Source: https://docs.bigbluebutton.org/3.0/administration/install/

## How long it has been around

- 2007 or 2008: BigBlueButton project started by Blindside Networks. Sources found differ by one year (a 2011 Moodle post says Blindside started the project in 2007; the current Moodle plugin page says started in 2008). Either way, Blindside is the original author company.
- 2011-10-21: Fred Dixon (Blindside Networks) confirmed in the bigbluebutton-dev group that `test-install.blindsidenetworks.com` was running 0.8-beta-2, then the latest beta. This is the earliest dated evidence found in this dossier's searches.
- 2011: Moodle integration posts describe test-install as the public server Blindside maintains for testing integrations, with recordings stored only 14 days on test-install.
- 2012-07-05: bigbluebutton-dev post published the test server URL and its shared secret in plain text. The secret value is intentionally not reproduced in this dossier. The same published demo secret is still in the current official Greenlight install script, labelled "testing purposes ONLY, DO NOT use for production".
- 2017-05-09: Moodle forum guidance from Blindside staff: free, public, open server; anyone can access sessions; maximum capacity may be reached; administrators may shut it down any time; maintenance interruptions can be unscheduled.
- 2019-07-31: Blindside staff guidance: neither demo server has a preset user limit; unrecorded sessions had no default duration limit; recorded sessions on test-install were cut at 6 hours; recordings deleted after 14 days and could not be downloaded. Treat as possibly stale.
- 2024-10-08: Moodle.org users still actively using test-install; overloaded at busy times.
- 2025-02-28: BigBlueButton 3.0.0 released (Ubuntu 22.04 generation). The test server's Apache generation is consistent with this generation, but its exact BBB version is not confirmable (see above).
- 2026-12-17: measured working today by this project (create `SUCCESS`, moderator and attendee joined a real room). Its default slide announces retirement.

## Hardening assessment

Strengths (measured 2026-12-17 unless stated):
- TLS on every probed IP with a valid Amazon certificate to 2027-04-07.
- API calls are checksum-signed; our signed create, join, info and end calls all worked, and unsigned version probing returns 404.
- Per-meeting cap measured at 10 users, which limits blast radius for a demo.
- Recording was off on our probe meeting (we did not request it).
- Long operational history since at least 2011 with no breach report found (see below).

Weaknesses (measured or by design):
- The shared secret is public and has been published since 2012. Anyone can create meetings. This is intentional for a demo server and disqualifying for production.
- Meetings are open to anyone holding a join link. Blindside staff have said this explicitly since 2017.
- Demo meeting passwords in common examples (`ap` / `mp`) are public knowledge. Our probe meetings used them; a leaked link plus a default password is not access control.
- Patch level is unverifiable from outside: version endpoint absent, Apache header shows upstream version only (Ubuntu patch suffix not exposed).
- Shared pool: capacity varies, can be overloaded, no SLA, admins may stop it at any time.
- Retirement slide on the server itself (2026-12-17 screenshots): assume end of life is near and unscheduled.
- Blindside's status page (https://status.blindsidenetworks.com/) reported no incidents for 2026-12-03 to 2026-12-17. Scope caveat: that page appears to cover Blindside's hosted services generally; whether test-install is covered is unknown.

Verdict: hardened enough for synthetic demos only. Not hardened enough for production, real people, recordings, or any personal or health data.

### How this setup can be abused

Yes, it can be abused easily. That is inherent to a public demo server, and it is the practical reason for the retirement and the move to registered credentials.

1. Anyone can create meetings. The demo secret has been public in official scripts since 2012. Unlimited rooms can be created on Blindside's infrastructure at no cost to the creator.
2. Anyone with a join link can join. There is no identity check; display names are self-typed, so impersonation of a dietitian or client takes seconds.
3. Public example passwords are known. Common BBB examples use the same attendee and moderator passwords everywhere. Anyone who knows them can join as moderator, present, lock others out, or end the meeting through the API.
4. In-room disruption and drain. Chat, whiteboard and screen-share abuse, plus bandwidth and CPU waste. The measured cap of 10 users limits one room, not the number of rooms.
5. Product vulnerabilities can be probed by anyone. A public server is the easiest target for the continuously published BBB advisories, and its patch level cannot be confirmed from outside.

Mitigations used in our demo: synthetic names and notes only, short-lived meetings, no recording, no personal data, and the meeting ended after capture. Mitigations required on a self-hosted CleanBite server: private random secret, per-meeting random moderator password, guest policy set to ask moderator, lock settings on, recording off by default, create-meeting API calls allowlisted to the Odoo server only, and prompt security patching.

## Breaches and vulnerabilities: what was found

This server (test-install):
- Not found by these methods on 2026-12-17: web searches for Blindside/test-install breach, hack and security incident terms; Blindside status page review. Searches returned outages and login/configuration incidents for Blindside hosted services, not a breach of test-install. Correct statement is "no breach report found by these searches", not "never breached".
- Blindside status incidents found in search results are availability issues (configuration preventing meeting launches one evening, login issues, an infrastructure regression on a Monday morning). None described unauthorised access or data exposure. Dates in those snippets were incomplete, so they are not listed as a dated breach timeline here.

BigBlueButton product (separate from this server):
- GitHub Security Advisories for bigbluebutton/bigbluebutton listed, between 2026-11-19 and 2026-12-15: two Moderate advisories on 2026-12-15 (crafted slide text can freeze a presenter tab; a participant can crash the WebRTC recorder), one Moderate denial-of-service on 2026-11-24, and seven advisories on 2026-11-19 including server-side request forgery in recording callbacks, cross-site scripting in the Learning Analytics Dashboard, cross-meeting presentation file access plus a shipped default API secret, a breakout-room recording bypass, a recording caption token race, participant-search denial of service, and recordings including another session's analytics data.
- An OpenCVE vendor search on 2026-12-17 showed 67 CVEs for BigBlueButton. Counts move over time; treat as a snapshot.
- September 2026 advisories were fixed in 3.0.37 and 4.0.0 rc.2 according to the vulnerability listing found. Whether test-install runs a fixed build cannot be confirmed from outside (version endpoint absent).
- Pattern: a steady stream of moderate web and recording-pipeline flaws, patched in point releases. That is normal for a large open-source conferencing system, and it means a self-hosted CleanBite server needs a patch cadence, disabled recording by default, and no public demo secret.

## What this means for CleanBite

1. Keep using test-install only for synthetic demos, with fresh meeting IDs and no real names, contact details, health notes or recordings.
2. Do not put the demo secret in code, screenshots of settings, or this repository. Our Odoo demo keeps BBB settings in the Codespace database only.
3. For any pilot with real people: self-host BigBlueButton 4.0 on a dedicated Ubuntu 24.04 server (8 cores, 16 GB RAM minimum, domain + TLS, private secret), recording off by default, consent and retention rules before any recording, and apply BBB point-release security fixes promptly.
4. Re-check this dossier before relying on test-install again. It may be retired without notice.

## Retirement: why, and CleanBite options (added 2026-12-17)

Why it is happening (documented):
- The slide served inside every test-install meeting on 2026-12-17 says the service is being retired and directs users to the Blindside Networks Registration Portal to keep hosting meetings. No retirement date was stated in that slide or in the sources below. Retirement date: not found by searches on 2026-12-17.
- Moodle news (2024-03-27): from 2024-04-22, Blindside free-tier hosting for Moodle still existed but required per-administrator credentials obtained through the Registration Portal. The announcement states the offer itself was unchanged at that time; it does not state a reason.
- The Registration Portal now sells tiered hosting (table below), which is consistent with folding the anonymous legacy test server into account-based hosting.

Why (inference, ranked. Judgement, not a Blindside quotation): no official statement of motive was found in the sources fetched for this dossier (Moodle announcement 2024-03-27, portal pages fetched 2026-12-17, and search results checked the same day). Ranked inferred reasons:
1. Cost control (high confidence as a contributing factor): an anonymous pool carried public load from 2011 to 2026 with a secret published since 2012. Anyone could create unlimited meetings on Blindside's AWS bill. Registered accounts make usage attributable and rationable.
2. Abuse control and accountability (high confidence): with no accounts there is no per-user quota, ban or audit trail. The portal Free tier limits themselves are evidence of rationing: 1 concurrent session, 5 users, 30 minutes (fetched 2026-12-17).
3. Productisation (medium-high confidence): the portal sells Starter at $49.95 per month as listed and Enhanced by contact. A free registered tier is the funnel into paid tiers, and ending the anonymous legacy endpoint removes the free unregistered alternative.
4. Capacity and liability protection (medium confidence): shared public pools were reported overloaded in 2024 community posts, and an open server with known passwords carries reputational and security risk that accounts and quotas reduce.

Registration Portal tiers (fetched 2026-12-17 from https://registration-portal.blindsidenetworks.com/tiers):
- Free ($0): 1 concurrent session, 5 users per session, 30 minute sessions, no recordings listed, webcams moderator only, self-service support.
- Starter ($49.95 per month as listed): 3 concurrent sessions, 25 users per session, 60 minute sessions, recordings kept 7 days with no download, webcams moderator only at low resolution, self-service support.
- Enhanced (contact): custom concurrent sessions, up to 400 users per session, unlimited duration, permanent downloadable recordings, HD webcams for all, breakouts, analytics and lock settings, email support.

Note: a separate older Moodle free-service page lists different limits (60 minutes, 25 users, recordings expire after 7 days and are not downloadable). That page describes the Moodle free service, not necessarily the current portal Free tier. Use the portal tiers table for portal sign-ups.

CleanBite options when test-install goes away:
1. Register on the Registration Portal (Free tier). Fastest path to keep real-room demos. Fits short joins under 30 minutes with up to 5 users. Effort estimate (judgement): about 15 minutes plus account verification.
2. Registration Portal Starter ($49.95 per month as listed). Fits a 45 to 60 minute 1-to-1 consultation, 25 users, 3 concurrent sessions. Still hosted by Blindside; no server admin burden; still not suitable for real patient data without a proper agreement, retention terms and processing terms reviewed.
3. Self-host BigBlueButton 4.0 on a dedicated Ubuntu 24.04 server (8 cores, 16 GB RAM, 500 GB disk if recording or 50 GB if not, own domain with TLS). Full control, private secret, recordings possible under CleanBite retention rules. You own patching and uptime. Effort estimate (judgement): 1 to 3 hours to first working server, plus ongoing admin.
4. Stay on the fake BBB demo (`demo/cleanbite-bbb-demo/`) for product walkthroughs. Zero hosting cost, no real video. Already screenshot-documented in the README.
5. Use Odoo Discuss video for the first 1-to-1 pilot and defer BigBlueButton until group sessions, whiteboard or managed recordings are actually needed.

Recommended sequence for CleanBite (judgement): register a Free portal account now for short Phil demos; self-host before any pilot involving real people or recordings; keep test-install evidence as history only.

## Methods and sources

Methods used 2026-12-17:
- `scripts/probe_public.py` (committed): DNS union over 10 resolutions, reverse DNS, per-IP TLS certificate fetch, 30 TCP+TLS handshake samples with computed statistics, HTTP header fetch, ipinfo lookup per IP.
- Signed BBB API probes (script kept local, not committed, because it embeds the published demo secret): version, create, isMeetingRunning, getMeetingInfo, end. Secret values and signed URLs were not printed.
- Real room joins with headless Chrome (fake media devices): moderator and attendee screenshots in `docs/images/cleanbite-consultation-flow/` (14/15 series).

Key sources:
- BBB 3.0 install and sizing: https://docs.bigbluebutton.org/3.0/administration/install/
- BBB 4.0 install: https://docs.bigbluebutton.org/4.0/administration/install/
- Official Greenlight install script naming the public test server and testing-only warning: https://github.com/bigbluebutton/greenlight/blob/master/gl-install.sh
- 2011-10-21 test-install running 0.8-beta-2: https://groups.google.com/g/bigbluebutton-dev/c/BUhg_Qip4P8/m/7DUWOQ7dNqQJ
- 2017-05-09 test server terms (Moodle): https://moodle.org/mod/forum/discuss.php?d=352068
- BBB security advisories: https://github.com/bigbluebutton/bigbluebutton/security/advisories
- Blindside status: https://status.blindsidenetworks.com/
- BBB 3.0.0 release (2025-02-28): https://github.com/bigbluebutton/bigbluebutton/releases/tag/v3.0.0
- Registration Portal tiers (fetched 2026-12-17): https://registration-portal.blindsidenetworks.com/tiers
- Moodle news on free-tier credentials from 2024-04-22 (2024-03-27): https://moodle.com/news/moodle-certified-integration-bigbluebutton-now-requires-credentials-for-their-free-tier-hosting
- Moodle free service restrictions page (separate Moodle offer, different limits): https://bigbluebutton.org/free-bigbluebutton-service-for-moodle/
