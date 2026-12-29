# Open Questions (CleanBite BBB Demo / PRD)

Status: draft  
Scope: demo-scope PRD (synthetic BBB + review workflow). Production clinical use needs separate gated answers.

## Product / scope

1. **Scope boundary:** Is this demo-only, or preparing for real pilot after sprint?
2. **Primary user:** Who is first: learner, admin, dietitian, mentor, or client?
3. **Success metric:** What proves it worked (completion rate, time-to-book, error count, WER/DER target)?
4. **Phase boundary:** What must be in Sprint 1-4, and what moves to Phase 2?

## Users / stories

5. **Roles:** Which roles need login and which are link-only?
6. **User stories:** Do we have one story per role with a clear “done” condition?
7. **Permissions:** Who can create meeting, join as moderator, view notes, approve transcript?
8. **Failure cases:** What happens when URL/secret is wrong, email missing, or join fails?

## Data / safety

9. **Data rule:** Is synthetic-only confirmed for all sprint work? (Yes per Niyo brief.)
10. **Real-data gate:** When can real data be used, and who signs off?
11. **Schema owner:** Who approves `SYNTHETIC-DATA-SCHEMA-v0.1` changes?
12. **Audit trail:** What evidence/logs must be saved for each test?

## BBB / technical

13. **BBB environment:** Blindside test, self-hosted BBB, or Odoo Discuss fallback?
14. **Recording/transcript:** Off by default? Who can enable later?
15. **BBB API params:** Which exact params are required for v0.1 (`record`, `duration`, `maxParticipants`, waiting room)?
16. **Transcription model:** Granite/MedASR/WhisperX/Gemini — which default, measured by WER on synthetic audio?
17. **Diarisation:** Needed in demo or Phase 2 only?
18. **Review workflow:** Who can mark transcript `approved_by_human`?

## Delivery

19. **MCP/CLI:** Local-only CLI or shared MCP tool?
20. **Handover:** What evidence must be in repo before Demo & Hire?