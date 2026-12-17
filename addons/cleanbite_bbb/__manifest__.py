{
    "name": "CleanBite BBB Consultations (Demo)",
    "version": "19.0.1.0.0",
    "summary": "Demo workflow: waitlist/contact to consultation booking to BBB meeting link (synthetic data only)",
    "category": "Services",
    "license": "LGPL-3",
    "author": "CleanBite (demo)",
    "depends": ["base", "web", "contacts", "calendar", "mail"],
    "data": [
        "security/ir.model.access.csv",
        "views/cleanbite_bbb_views.xml",
        "views/calendar_event_views.xml",
        "data/demo_data.xml",
        "data/hide_enterprise_upgrades.xml",
        "views/tooltip_demo_templates.xml",
    ],
    "installable": True,
    "application": True,
}
