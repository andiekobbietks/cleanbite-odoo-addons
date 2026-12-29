# External source archive (offline copies)

Offline viewing: HTML in this folder is rewritten to load CSS/JS/images/fonts from ./assets/. Static content renders offline. Dynamic features (search, live data, server-driven routing) do not. Failures are listed in manifest.json under offline_assets.
Fetched: 2026-12-17 08:34 UTC

Original bytes as served, except the public demo secret is replaced with [REDACTED-PUBLIC-DEMO-SECRET] where present. Ephemeral Codespace forwarded links and this repo's own GitHub links are listed as skipped, not downloaded.

- ARCHIVED `01-bigbluebutton-org-free-bigbluebutton-service-for-moodle-a12750f7.html` (121273 bytes) <https://bigbluebutton.org/free-bigbluebutton-service-for-moodle/> - Free BigBlueButton Service for Moodle - BigBlueButton - Open Source Web Conferencing
- ARCHIVED `02-doc-openeducat-org-18-0-applications-Bigbluebutton-bbb-configure-html-50492d80.html` (122326 bytes) <https://doc.openeducat.org/18.0/applications/Bigbluebutton/bbb-configure.html> - How To Configure Bigbluebutton &#8212; Odoo 18.0 documentation
- ARCHIVED `03-docs-bigbluebutton-org-3-0-administration-install-3edd676d.html` (76482 bytes) <https://docs.bigbluebutton.org/3.0/administration/install/> - Install BigBlueButton | BigBlueButton
- ARCHIVED `04-docs-bigbluebutton-org-4-0-administration-install-9529b9db.html` (337 bytes) <https://docs.bigbluebutton.org/4.0/administration/install/>
- SKIPPED (own repo): https://github.com/andiekobbietks/cleanbite-odoo-addons
- ARCHIVED `06-github-com-bigbluebutton-bigbluebutton-releases-tag-v3-0-0-26a9f0bb.html` (193725 bytes) <https://github.com/bigbluebutton/bigbluebutton/releases/tag/v3.0.0> - Release v3.0.0 · bigbluebutton/bigbluebutton · GitHub
- ARCHIVED `07-github-com-bigbluebutton-bigbluebutton-security-advisories-d465207b.html` (162571 bytes) <https://github.com/bigbluebutton/bigbluebutton/security/advisories> - Security Advisories · bigbluebutton/bigbluebutton · GitHub
- ARCHIVED `08-github-com-bigbluebutton-greenlight-blob-master-gl-install-sh-632b2865.txt` (32862 bytes) <https://github.com/bigbluebutton/greenlight/blob/master/gl-install.sh>
- ARCHIVED `09-github-com-openeducat-openeducat-erp-cd2c36fe.html` (288580 bytes) <https://github.com/openeducat/openeducat_erp> - GitHub - openeducat/openeducat_erp: Comprehensive Open Source ERP for Educational Institut
- ARCHIVED `10-groups-google-com-g-bigbluebutton-dev-c-BUhg-Qip4P8-m-7DUWOQ7dNqQJ-3f3b239a.html` (1032039 bytes) <https://groups.google.com/g/bigbluebutton-dev/c/BUhg_Qip4P8/m/7DUWOQ7dNqQJ> - Update http://test-install.blindsidenetworks.com to latest version
- FAILED (URLError): https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=attendee
- FAILED (URLError): https://meet.cleanbite.example.test/b/ami-4k2-9dm?role=moderator
- FAILED (URLError): https://meet.cleanbite.example.test/bigbluebutton/
- FAILED (URLError): https://meet.cleanbite.example.test/bigbluebutton/`
- ARCHIVED `15-moodle-com-news-moodle-certified-integration-bigbluebutton-now-require-ec7e610c.html` (132535 bytes) <https://moodle.com/news/moodle-certified-integration-bigbluebutton-now-requires-credentials-for-their-free-tier-hosting> - Update: BigBlueButton now requires credentials for their free tier hosting
- FAILED (HTTPError): https://moodle.org/mod/forum/discuss.php?d=352068
- ARCHIVED `17-newdocs-openeducat-org-integrations-bigbluebutton-cf9011a9.html` (186205 bytes) <https://newdocs.openeducat.org/integrations/bigbluebutton/> - BigBlueButton Integration | OpenEduCat Documentation
- ARCHIVED `18-openeducat-org-integrations-bigbluebutton-f7b32ebc.html` (207369 bytes) <https://openeducat.org/integrations/bigbluebutton/> - BigBlueButton Integration | OpenEduCat | OpenEduCat
- ARCHIVED `19-registration-portal-blindsidenetworks-com-tiers-83b2cbdf.html` (8562 bytes) <https://registration-portal.blindsidenetworks.com/tiers> - Registration Portal
- ARCHIVED `20-status-blindsidenetworks-com-4b6ebbfe.html` (104494 bytes) <https://status.blindsidenetworks.com/> - Blindside Networks Status
- ARCHIVED `21-www-youtube-com-watch-v-hWygLjvk4eI-555b302a.json` (827 bytes) <https://www.youtube.com/watch?v=hWygLjvk4eI>

## Fixed captures (2026-12-17, via the OpenCode Chrome extension)

- `04-...install-9529b9db.html` above was a 337-byte redirect shell. Replaced with the rendered DOM (110,995 bytes) from the canonical URL https://docs.bigbluebutton.org/administration/install/ and re-localised. Verified rendering offline.
- `16-moodle-org-mod-forum-discuss-php-d352068-345f00bf.html` (389,480 bytes) is the rendered DOM of the Moodle forum thread that blocked script fetches. The FAILED line for that URL above is superseded by this file. Some Moodle icon/plugin images still fail script fetches (Cloudflare) and are missing offline; page text and layout work.
- Original DOM captures are kept in `captured/` (`bbb4-install-dom.html`, `moodle-forum-dom.html`).
- `cleanbite-captured-pages.wacz` (about 5.4 MB) packages those two captures plus their assets as a WARC archive with CDX index (`index.yaml`, `pages.jsonl`, `datapackage.json` inside). Structure self-verified by the builder (193 gzip members). Browser replay via ReplayWeb.page was not tested in this session; try loading the .wacz file there. Builder: `scripts/build_wacz.py`.
- Remaining asset failures (bare-host URLs such as https://github.githubassets.com with no path, analytics/chat embed roots, one favicon path, groups manifest.json) are parser artifacts or third-party widgets, not missing page content. Full list in manifest.json under offline_assets.

## Why keep the .wacz file at all

Finite reasons to keep `cleanbite-captured-pages.wacz` alongside the HTML folder:

1. Single-file portability: one 5.4 MB file instead of a folder tree that breaks if copied partially.
2. Original responses preserved: WARC records hold the captured page and asset bytes as served, with per-record digests. The HTML folder copies are rewritten for offline use, so they are no longer byte-original.
3. Standard replay: WARC is the ISO web-archive format. ReplayWeb.page and pywb can replay it by original URL, including status codes and content types, without the local folder structure.
4. Insurance if sources vanish: test-install is retiring and the Moodle thread may move or disappear. The captures in this file remain readable without refetching.

Finite limits of this .wacz file:
- It covers only the two Chrome captures (BBB 4.0 install page, Moodle forum thread) plus their assets, not all 14 archived pages.
- It was built from rendered DOM captures plus separately fetched assets, not from a full browser network crawl, so later API calls a live page might make are not inside it.
- Structure was self-verified by the builder (gzip members and CDX offsets). Browser replay with ReplayWeb.page was not tested in the capture session. The HTML folder copies remain the tested way to read these pages offline.

## Replay in the Codespace (pywb, power on/off)

The WACZ file can be served by a local replay server (pywb) inside the GitHub Codespace. This is the recreated backend for captured resources: pywb answers requests by original URL from the WARC, so runtime asset fetches resolve inside the archive instead of breaking on rewritten paths.

    bash scripts/run_replay_server.sh

It copies the .wacz into a pywb collection under `.codespace/pywb/`, starts pywb on port 8080 in the background (log at `/tmp/pywb.log`), and prints replay URLs:

- http://127.0.0.1:8080/archive/20261217000000/https://docs.bigbluebutton.org/administration/install/
- http://127.0.0.1:8080/archive/20261217000000/https://moodle.org/mod/forum/discuss.php?d=352068

In the Codespace VS Code window, open the forwarded port 8080 from the Ports tab and browse those paths. Power off: `pkill -f wayback`, or stop the Codespace. Power on again: rerun the script (pywb is already installed in the Codespace user site after first run).

First run also initialises the pywb collection and indexes the WARC (192 response records indexed, measured in the Codespace on 2026-12-17; replay URLs returned HTTP 200 with article content when queried with the `id_` raw-content modifier). Port 8080 still needs forwarding in the VS Code Ports tab (the CLI cannot forward a new port on this Codespace; verified 404 from the ports API).

GitHub Actions workflow `.github/workflows/wacz-check.yml` rebuilds and verifies the WACZ from the committed DOM captures on push. It is a rebuild check, not hosting. Note: account Actions runs were already blocked by GitHub billing/spending limits in this repo (see earlier docs-check runs), so the workflow cannot go green until that account setting is fixed.
- ARCHIVED `22-docs-bigbluebutton-org-development-api-8bbc4418.html` (422188 bytes) <https://docs.bigbluebutton.org/development/api/> - API Reference | BigBlueButton
- ARCHIVED `23-docs-bigbluebutton-org-administration-customize-4feb63f7.html` (458821 bytes) <https://docs.bigbluebutton.org/administration/customize/> - Server Customization | BigBlueButton
- ARCHIVED `24-www-gov-uk-government-publications-ai-insights-ai-insights-synthetic-d-641c3b8d.html` (79944 bytes) <https://www.gov.uk/government/publications/ai-insights/ai-insights-synthetic-data-html> - AI Insights: Synthetic Data (HTML) - GOV.UK
- ARCHIVED `25-www-gov-uk-government-publications-ai-insights-4072845f.html` (136604 bytes) <https://www.gov.uk/government/publications/ai-insights> - AI Insights - GOV.UK
- ARCHIVED `26-gtr-ukri-org-projects-ref-10196229-dfb86ff5.html` (2035 bytes) <https://gtr.ukri.org/projects?ref=10196229> - GtR SPA shell (JS-rendered; see 26b rendered capture)
- ARCHIVED `27-niyo-co-group-niyo-bootcamps-934fccf4.html` (967706 bytes) <https://niyo.co/group/niyo-bootcamps> - Niyo · Step into AI with She Builds
- ARCHIVED `26b-gtr-ukri-org-projects-ref-10196229-rendered-dfb86ff5.txt` (1641 bytes) <https://gtr.ukri.org/find-research-and-innovation/project/b2f8e214-8cd5-40a9-8867-3c4b06314b86> - Niyo's She Builds AI Accelerator - Project - GTR - UKRI (rendered capture)
