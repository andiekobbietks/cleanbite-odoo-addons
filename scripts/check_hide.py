#!/usr/bin/env python3
"""Diagnostic: were hide_enterprise_upgrades records loaded?
Prints ir_model_data rows for cleanbite_bbb + accountant module values."""
import psycopg2

conn = psycopg2.connect(host="127.0.0.1", port=5432, user="odoo", password="odoo", dbname="cleanbite_demo")
cur = conn.cursor()
cur.execute(
    "SELECT module, name, model, res_id FROM ir_model_data "
    "WHERE module = 'cleanbite_bbb' ORDER BY name"
)
rows = cur.fetchall()
print("CLEANBITE_MODEL_DATA_COUNT", len(rows))
for r in rows:
    print(r)
cur.execute(
    "SELECT name, application, to_buy, state, license FROM ir_module_module WHERE name = 'accountant'"
)
print("ACCOUNTANT", cur.fetchall())
cur.execute("SELECT name, state, latest_version FROM ir_module_module WHERE name = 'cleanbite_bbb'")
print("CLEANBITE_MODULE", cur.fetchall())
cur.execute("SELECT count(*) FROM ir_model_data WHERE model = 'calendar.event'")
print("CALENDAR_EVENT_DATA_COUNT", cur.fetchone())
cur.execute("SELECT count(*) FROM calendar_event WHERE cleanbite_client_name IS NOT NULL")
print("DEMO_APPOINTMENTS", cur.fetchone())
cur.close()
conn.close()
