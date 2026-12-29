# OpenCode Desktop Update Flow (Reference)

Status: reference note (inspected 2026-12-29)  
Source repo: `anomalyco/opencode` (`dev` branch)

## Why keep this

- Helps debug "update not showing / stuck / wrong version" issues.
- Shows how a desktop app can check, download, verify, and install updates safely.
- Useful pattern for CleanBite desktop/tooling release checks (separate from clinical data).

## Update flow (code map)

### Core updater (Rust)
- `packages/desktop/features/updater/src/lib.rs` - updater state/view (`checking`, `downloading`, `ready`, `download-required`, `installing`, `disabled`, etc.).
- `packages/desktop/features/updater/src/host.rs` - updater service bridge, wake/poll loop, quit/restart handoff.
- `packages/desktop/features/updater/src/state.rs` - state transitions.
- `packages/desktop/features/updater/src/config.rs` - config.
- `packages/desktop/features/updater/src/store.rs` - persisted updater data.
- `packages/desktop/features/updater/src/requests.rs` - check/download/install requests.
- `packages/desktop/features/updater/src/apply.rs` - apply/install.
- `packages/desktop/features/updater/src/quit_timing.rs` - quit/install timing.

### Desktop app integration (Rust)
- `packages/desktop/apps/desktop/src/plugin_host/services/updater.rs`
- `packages/desktop/apps/desktop/src/surfaces/updater.rs`
- `packages/desktop/apps/desktop/src/surfaces/web_updater.rs`
- `packages/desktop/apps/desktop/src/surfaces/updater_progress.rs`
- `packages/desktop/apps/desktop/src/dialogs/settings/updater_fallback.rs`

### UI/plugin (JS)
- `packages/desktop/plugins/updater/init.js` - registers Settings > Updates UI, palette command, titlebar/sidebar update pill, toasts, What's New/release notes.
- `packages/desktop/plugins/updater/app.js` - app-menu "Check for updates..." item; publishes updater check contract.
- `packages/desktop/plugins/updater/action.js` - chooses action button label/behavior by phase.
- `packages/desktop/plugins/updater/render.js` - renders Settings > Updates row/progress and install-on-quit control.

## Where the update button lives

- **Settings > Updates action button** (Check now / Download / Install and restart): decision in `packages/desktop/plugins/updater/action.js`, rendered by `packages/desktop/plugins/updater/render.js`, registered by `packages/desktop/plugins/updater/init.js`.
- **App menu "Check for Updates..."**: `packages/desktop/plugins/updater/app.js`.

## Practical behaviour (from code/docs checked)

- Check can run automatically (startup/periodic) and manually.
- Download/check/install states are explicit (`checking`, `downloading`, `ready`, `installing`).
- Ready update can become "Install and restart".
- Some installs disable self-update (for example managed/isolated cases); UI shows unavailable/disabled state.

## Use in this project

- Use this as a reference pattern when designing CleanBite release/update checks.
- Do not copy code blindly; check licence and fit first.
- For CleanBite: prefer tagged releases + tested deploy (Codespaces -> Elestio/OCI) before auto-update.