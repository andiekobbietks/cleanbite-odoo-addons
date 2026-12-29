# CleanBite BBB Cohort Issue List (Starter)

Use these as starter issues in GitHub. All work uses synthetic data only.

## How to use
- Pick one issue from **Ready**.
- Assign yourself.
- Add evidence (screenshot/log) when done.
- Move to **Review**.

## Labels
- `good-first`
- `bug`
- `docs`
- `demo`
- `phase-2`
- `safety`

---

## Ready (Sprint 1 - BBB demo)

1. **[demo] Run BBB settings save flow with fake data**
   - Goal: Save BBB URL/secret in Odoo settings.
   - Done when: settings save works; screenshot saved.
   - Evidence: `evidence/.../01-settings.png`

2. **[demo] Create 3 synthetic appointments from CSV**
   - Goal: Load/use 3 fake rows from `demo/synthetic_clients.csv`.
   - Done when: 3 appointments exist in Odoo.
   - Evidence: screenshot/list.

3. **[demo] Create BBB meeting link for one appointment**
   - Goal: Click Create BBB Meeting.
   - Done when: moderator + attendee links appear.
   - Evidence: screenshot.

4. **[demo] Complete meeting and add fake follow-up note**
   - Goal: Mark done and save note.
   - Done when: status is Completed; note saved.
   - Evidence: screenshot.

5. **[docs] Improve SOP screenshots/steps where unclear**
   - Goal: Make SOP easier for a new learner.
   - Done when: PR draft or doc update with clear steps.
   - Evidence: changed doc section.

## Ready (Sprint 2 - Data/checks)

6. **[demo] Generate 200-row synthetic CSV and sanity check**
   - Goal: Run generator with `--rows 200`.
   - Done when: CSV created; no real-looking data.
   - Evidence: command + file path.

7. **[bug] Fix unclear save/create error message (ESL)**
   - Goal: Make error text say what is missing and what to do next.
   - Done when: message is plain English.
   - Evidence: before/after screenshot.

8. **[safety] Add synthetic-data checklist to README**
   - Goal: Make “fake data only” rule obvious.
   - Done when: README section added.
   - Evidence: README diff.

## Backlog (Sprint 3 - Review workflow)

9. **[phase-2] Add raw transcript field (draft)**
   - Goal: Store raw transcript text for a fake test.
   - Done when: field visible; fake text saved.

10. **[phase-2] Add corrected transcript + flag field**
    - Goal: Store corrected text and “context-filled” flag.
    - Done when: reviewer can see both.

11. **[phase-2] Build simple review screen/status**
    - Goal: `draft_unverified` -> `approved_by_human`.
    - Done when: human can accept/reject.

## Backlog (Sprint 4/Phase 2 - Measurement)

12. **[phase-2] Create synthetic audio test pack**
    - Goal: 5-10 fake scripts + audio files.
    - Done when: reference scripts saved.

13. **[phase-2] Run WER test and record scores**
    - Goal: Compare reference vs transcript.
    - Done when: score table saved.

14. **[phase-2] Test diarisation on 2-speaker fake call**
    - Goal: Label dietitian/client speakers.
    - Done when: speaker labels + timestamps saved.

15. **[docs] Write handover/release note**
    - Goal: What works, what fails, next steps.
    - Done when: release note in repo.