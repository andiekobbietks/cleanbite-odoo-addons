# CleanBite Odoo Addons

Private working repo for CleanBite greenfield Odoo addons and related planning notes.

## Purpose
- Build a CleanBite prototype workflow on Odoo (waitlist -> CRM -> booking -> meeting -> follow-up).
- Keep custom CleanBite code separate from Odoo core and third-party libs.
- Use synthetic (fake) data only during prototype/testing.

## Current status
- Repo created: 2026-12-16.
- No addon code yet. Planning/docs started.

## Contents
- `docs/odoo20-ai-clinical-gated-note.md` - Odoo 20 AI video transcript (cleaned) + CleanBite gated-phase interpretation.

## Related repos
- https://github.com/andiekobbietks/calendar (fork of OCA/calendar) - open OCA modules (e.g. `resource_booking`) to evaluate/adapt.
- https://github.com/andiekobbietks/bigbluebutton (fork of bigbluebutton/bigbluebutton) - BBB reference for video integration.

## Boundaries
- No real patient data.
- No clinical go-live from this prototype.
- Clinical records/AI/special-category data = separate gated phase (human review, DPIA, access controls, audit log, Clinical Lead sign-off, Phil SRO go/no-go).
- Third-party/Odoo core components keep their own licences; track exact versions in SBOM.