# CleanBite repository instructions

## Repository purpose

- This is a private, greenfield Odoo 19 prototype repository.
- Keep CleanBite-specific code in `addons/cleanbite_bbb/`.
- Treat `.codespace/odoo/`, `.codespace/oca-calendar/`, and `.codespace/venv/` as generated/local reference environments. Do not edit or commit them.
- The repository may contain planning notes and OpenEduCat UI reference assets. Use them as context, but do not copy third-party assets or branding without their licensing and attribution requirements.

## Data and safety boundaries

- Use synthetic data only. Never introduce real patient, clinical, credential, or personal information.
- Keep clinical/AI records, real meetings, and production integrations outside the prototype unless the task explicitly expands the gated project scope.
- Do not commit secrets. Local demo values such as `demo-secret`, `admin`, and `odoo` are only for the Docker/Codespace demo.
- Preserve the synthetic/demo labels on fields, demo records, and UI text.

## Odoo addon conventions

- The addon manifest is `addons/cleanbite_bbb/__manifest__.py`; it declares the supported Odoo 19 module dependencies and loaded data files.
- Follow existing Odoo patterns:
  - model inheritance for `calendar.event` and `res.config.settings`;
  - XML inherited views for UI changes;
  - model imports in `addons/cleanbite_bbb/models/__init__.py`;
  - wizard imports in `addons/cleanbite_bbb/wizard/__init__.py`;
  - access records in `addons/cleanbite_bbb/security/ir.model.access.csv`.
- Use explicit `cleanbite_` names for addon-specific fields and methods.
- Keep the addon demo-safe: network failures in BBB creation should not crash a demo event, and no real email should be sent.
- Prefer extending existing views and models over duplicating core Odoo models or copied reference-addon code.
- Keep XML record IDs, field names, actions, and view inheritance XPath expressions consistent with the existing addon.

## Demo and setup behavior

- PostgreSQL is a local Docker demo service. Its database, password, and Odoo settings are demonstration defaults, not production configuration.
- `odoo.conf` defines the local addon search path. When changing addon dependencies or paths, update it only if the change is required for the local demo.
- Use `scripts/setup_codespace.sh` to prepare the Odoo/OCA environment and `scripts/start_demo.sh` to start the one-command demo.
- The fake BBB service is `demo/cleanbite-bbb-demo/fake_bbb_api.py`; it runs locally on port 8765 and must remain clearly identified as fake/demo.
- Do not turn the fake service into a real integration or change demo links to production endpoints silently.

## Validation

- Before finishing code changes, check Python syntax for edited `.py` files.
- Start with the narrowest relevant validation:
  - addon changes: start PostgreSQL and the Odoo demo, install/upgrade `cleanbite_bbb`, and exercise the affected calendar/wizard/settings view;
  - fake BBB/API changes: run `python3 demo/cleanbite-bbb-demo/fake_bbb_api.py`, then check `/`, `/state.json`, and the affected BBB-style endpoint;
  - documentation or static asset changes: run `.github/workflows/docs-check.yml` equivalent file checks.
- No full test suite is currently present. Do not claim tests pass unless they were actually run.
- When Odoo or Docker is unavailable, state the limitation and run syntax/static checks instead.

## Change discipline

- Make small, focused changes that preserve existing behavior.
- Update directly affected README, demo documentation, manifest, XML, or data files together.
- Do not add dependencies or tooling unless required by the task.
- Review changes for synthetic-data, secret, and third-party licensing issues before completion.
