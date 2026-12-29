# CleanBite BBB Cohort SOP (Simple Version)

**For:** Niyo cohort learners (teenager / new to IT is OK)  
**Project:** CleanBite BBB demo in Odoo (synthetic data only)  
**Version:** v0.1 (draft)  
**Date:** 2026-12-29

## What this SOP is for

This SOP tells you how to do the work safely, step by step.  
It is for the demo system only. It is not for real patients.

## Important safety rules (read first)

1. **Use fake data only.** No real names, no real phone numbers, no real emails, no real health records.
2. **Use fake email addresses** like `name@example.test`.
3. **Do not upload real patient audio or files.**
4. **Do not push code to GitHub** unless the team lead says “push it”.
5. **Ask before you delete or change something big.**
6. If you are not sure, **stop and ask**.

## Simple words

- **SOP:** Step-by-step instructions.
- **Synthetic/fake data:** Made-up practice data.
- **BBB:** BigBlueButton, the video meeting tool.
- **Odoo:** The system where appointments and notes are saved.
- **Transcript:** Text made from speech.
- **Raw transcript:** The first transcript, before fixes.
- **Corrected transcript:** The improved transcript after fixes.
- **Flag:** A warning mark that says “this part may be wrong”.
- **WER:** Word Error Rate. A number that shows how many words were wrong.

---

## SOP-01: Access and setup

**Why:** You need safe access before you start.

**Steps**
1. Get your login details from the team lead.
2. Turn on MFA (multi-factor authentication) if asked.
3. Open Odoo, GitHub, and the VS Code workspace.
4. Check that you can log in.
5. Do not use personal accounts for project data.

**Done when:** You can log in and MFA is on.

---

## SOP-02: Make fake data (synthetic data)

**Why:** We need test data, but real patient data is not allowed.

**Steps**
1. Open the project folder.
2. Run:
   ```powershell
   python scripts/generate_synthetic_cleanbite_data.py --rows 20 --out demo/synthetic_clients.csv
   ```
3. Open the CSV file.
4. Check the data is fake:
   - emails end with `@example.test`
   - phone numbers are fake
   - names and notes are not real people
5. If you see real-looking data, stop and tell the team lead.

**Done when:** The CSV has fake data only.

---

## SOP-03: Run the BBB demo in Odoo

**Why:** This checks the main flow works.

**Steps**
1. Log in to Odoo.
2. Open the CleanBite BBB settings.
3. Check the BBB Server URL and Secret are set (demo values only).
4. Open or create a fake appointment.
5. Click **Create BBB Meeting**.
6. Check that two links appear:
   - moderator link
   - attendee link
7. Open the link in a test browser if asked.
8. After the demo, click **Mark Completed**.
9. Add a fake follow-up note.

**Done when:** One fake appointment goes from “No room” to “Room ready” to “Completed”.

---

## SOP-04: Save evidence

**Why:** Evidence shows what happened. It helps with bugs and handover.

**Steps**
1. Make a folder for today’s test (example: `evidence/2026-12-29/`).
2. Take screenshots of each important step.
3. Name files clearly:
   - `01-settings.png`
   - `02-create-meeting.png`
   - `03-links.png`
4. Write a short note: what worked, what failed.
5. Save logs or error messages if there are any.

**Done when:** Another person can understand your test from your folder.

---

## SOP-05: Test transcription (narrow test)

**Why:** We need to know if speech-to-text works.

**Steps**
1. Use a fake script (text you wrote).
2. Make fake audio from that script (synthetic voice only).
3. Run the transcription tool chosen by the team lead.
4. Save the result as `raw_transcript.txt`.
5. Do not edit the raw transcript.

**Done when:** You have the original script and the raw transcript.

---

## SOP-06: Measure WER (word errors)

**Why:** “Looks good” is not enough. We need a number.

**Steps**
1. Keep two files:
   - `reference.txt` (the correct script)
   - `hypothesis.txt` (the transcript)
2. Run the WER check tool/script.
3. Write down the score.
4. Write down common mistakes (names, numbers, medical words).
5. Repeat with 3 or more fake audio tests.

**Done when:** You have a WER score for each test.

---

## SOP-07: Review corrected transcript

**Why:** AI can guess wrong. A human must check.

**Steps**
1. Open the raw transcript and corrected transcript side by side.
2. Look for changed words.
3. Mark words that were unclear or “filled from context”.
4. Accept correct fixes.
5. Reject wrong guesses.
6. Keep the status as `draft_unverified` until a human approves.
7. Save the final reviewed version.

**Done when:** Every guess is checked and flagged where needed.

---

## SOP-08: Report a bug or make a patch draft

**Why:** This makes work easy to review and trace.

**Steps**
1. Write the problem in one sentence.
2. Add steps to reproduce the problem.
3. Add screenshots or logs.
4. If you make a code fix, save it as a patch/draft first.
5. Do not push to GitHub.
6. Ask for review.

**Done when:** Someone else can understand the bug and the fix draft.

---

## SOP-09: Handover note

**Why:** The next person needs to know what is done and what is not done.

**Steps**
1. Write what worked.
2. Write what did not work.
3. Write what is still risky.
4. Write the next 3 actions.
5. Add file paths and evidence links.

**Done when:** A new team member can continue without guessing.

---

## SOP-10: Data safety and close-down

**Why:** This protects people and follows the project rules.

**Steps**
1. Check there is no real personal data in files.
2. Check there are no real recordings.
3. Remove temporary access when the sprint ends.
4. Do not copy project data to personal accounts.
5. Tell the team lead when access is removed.

**Done when:** Access is closed and no real data was used.

---

## Quick check before you finish

- [ ] I used fake data only.
- [ ] I saved evidence.
- [ ] I did not push to GitHub without approval.
- [ ] I marked unclear transcript words.
- [ ] I wrote what worked and what did not work.