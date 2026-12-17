# CleanBite Odoo addon roadmap (demo)

Status: draft working note (2026-12-17). Scope: `cleanbite_bbb` demo addon and the Odoo 19 consultation flow.

## Why this file exists

Odoo can block a save with a missing-field error. For a teen or an English-as-a-second-language user, the message is often not descriptive enough to answer three questions:

1. What is missing?
2. Where is it (which tab or section)?
3. What should I do next?

This roadmap records the problem, public evidence, and the fixes we should build into the CleanBite flow.

## The problem (observed / reported)

Common Odoo save error pattern (as reported by users and module vendors):

- Generic message: "Missing required fields" (field name may be missing or unclear).
- No pointer to the tab/notebook page containing the field.
- "Invalid fields" wording can sound like the value is wrong, not empty.
- The user is blocked but not told the next action.

Programmatic check (Codespace, 2026-12-17, Odoo shell): `res.partner/3` ("Administrator") had 0 model-required missing fields and 0 form-view required missing fields. So a missing-field popup on that record would likely come from a conditional rule, a custom/module rule, a different action, or a confusing message context, not from an obvious empty required partner field.

## Public evidence (threads / listings)

| Evidence | What it shows | Link |
|---|---|---|
| Odoo forum: "Message \"MISSING REQUIRED FIELDS\" in setting" (2026, Odoo 19 context) | Users hit a generic missing-required-fields message in Settings and cannot tell which field/module is responsible. | https://www.odoo.com/forum/help-1/message-missing-required-fields-in-setting-295644 |
| Reddit r/Odoo: "Odoo 19 - Missing Required fields" | User workaround is "save tab per tab so it highlights which field exactly"; if changes are made across tabs, the user has no clue which tab has the required field. | https://www.reddit.com/r/Odoo/comments/1q4lakk/odoo_19_missing_required_fields/ |
| Reddit r/Odoo: "Missing required fields Error Message" | Users report confusion from missing-required-fields errors and look for the hidden cause. | https://www.reddit.com/r/Odoo/comments/1onwisb/missing_required_fields_error_message/ |
| Odoo Apps listing: "Required Field Hints" (mindscript_required_field_hints, Odoo 19) | Vendor description states: "when a save is blocked you get a single generic notification reading \"Missing required fields\", with no clue which field, on which tab, is the problem." Also notes no required marker on the label. | https://apps.odoo.com/apps/modules/19.0/mindscript_required_field_hints |
| Odoo Apps listing: "Form UX - Visible Form Fields" (baha_form_ux, Odoo 19) | Vendor description states: "Failed saves become actionable \| \"Missing required fields\" now names them, opens the notebook tab holding the first one, and scrolls it into view." | https://apps.odoo.com/apps/modules/19.0/baha_form_ux |
| Odoo GitHub issue #12955 (2016) | Older example of confusing validation messaging on invoice lines ("invalid" warning not actionable for the user). | https://github.com/odoo/odoo/issues/12955 |

Note: the two Odoo Apps pages were identifiable from search results; direct fetch returned HTTP 403 in this session, so the quotes above are from search snippets, not a full page capture.

## Why this has not been fully solved

Working theory (inferred from the evidence, not an Odoo roadmap statement):

- Odoo's core form validation is generic because it serves many models, views, custom fields and modules.
- Required fields can be added by any installed module, so the source of a required constraint is not always obvious.
- Conditional visibility/invisibility and notebook tabs make the failing field hard to locate.
- Fixes exist in third-party UX modules, which suggests demand is real but the core behaviour remains generic.

## Roadmap (CleanBite demo)

### Now (demo quality)
- [ ] Use plain labels for CleanBite fields (no internal jargon).
- [ ] Keep required CleanBite fields visible on the main form (not hidden in a tab).
- [ ] Add helper text under key fields ("What this is" and "Example").
- [ ] Add tooltip/help copy for actions (done for demo buttons; extend to form fields).

### Next (make errors actionable)
- [ ] When save fails, show: field name + where it is + what to do next.
- [ ] Auto-focus/scroll to the first missing field.
- [ ] If the field is in a notebook tab, open that tab and highlight the field.
- [ ] Use plain wording: "Cannot save yet. Please fill in: Client name."

### Later (accessibility / ESL)
- [ ] Short sentences, no internal codes.
- [ ] Readable error summary near the top of the form.
- [ ] Test with a teen/ESL checklist before demo.
- [ ] Log which required-field errors happen most (synthetic/demo data only).

## Acceptance check

A teen or ESL user can answer these from the error alone:

- What is missing?
- Where do I find it?
- What do I click/type next?
- Can I try again without losing my work?
