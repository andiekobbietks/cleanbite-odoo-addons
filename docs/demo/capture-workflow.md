# Demo capture workflow (before/after evidence)

This workflow captures CleanBite demo evidence (screenshots + metadata) for sprint tickets.

## Safety rules

- Synthetic data only. No real patient data.
- Do not record secrets, tokens, or personal data.
- Evidence is supporting material, not proof alone. "Worked" means acceptance criteria met + evidence attached + sign-off recorded.

## What it produces

Artifacts in `artifacts/capture/`:
- `before-*.png` or `after-*.png` screenshots
- `before-meta.json` or `after-meta.json` (URL, title, synthetic dataset id)

## Local run (Codespace or machine with Playwright)

```bash
python -m pip install playwright
python -m playwright install chromium

python scripts/capture_demo_evidence.py \
  --base-url "https://<codespace>-8069.app.github.dev" \
  --prefix before \
  --out artifacts/capture \
  --synthetic-dataset-id synthetic-demo-v1
```

After the change, run again with `--prefix after`.

## GitHub Actions (manual)

Workflow: `.github/workflows/demo-capture.yml` (workflow_dispatch).

Inputs:
- `base_url`: demo base URL
- `prefix`: `before` or `after`
- `synthetic_dataset_id`: synthetic dataset/persona id

Secrets (optional, defaults to admin/admin for local demo only):
- `ODOO_DEMO_LOGIN`
- `ODOO_DEMO_PASSWORD`

## Evidence to attach to ticket/PR

- build/commit SHA
- environment/base URL
- synthetic dataset id
- before/after artifact link
- pass/fail result
- reviewer sign-off (CTO; CSO when clinical/business impact)

## Optional narration/mux (Presenter SDK)

Use only after capture is correct.

1. Generate narration audio with Presenter SDK (TTS).
2. Mux narration over the captured video using ffmpeg (or future Presenter SDK evidence command).
3. Validate output (duration, silence, file exists) before attaching.

Presenter SDK local path (this machine): `C:\Users\Admin\presenter-sdk` (`@aktcloud/producttspresentersdk`).

Current limit: Presenter SDK provides TTS/audio/validation building blocks, but not full browser capture + timed video mux as one command yet.
