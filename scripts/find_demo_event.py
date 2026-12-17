#!/usr/bin/env python3
"""Print id/name/start of the synthetic CleanBite demo appointments."""
import psycopg2

conn = psycopg2.connect(host="127.0.0.1", port=5432, user="odoo", password="odoo", dbname="cleanbite_demo")
cur = conn.cursor()
cur.execute(
    "SELECT id, name, start FROM calendar_event "
    "WHERE cleanbite_client_name IS NOT NULL ORDER BY start"
)
for row in cur.fetchall():
    print(row)
cur.close()
conn.close()
