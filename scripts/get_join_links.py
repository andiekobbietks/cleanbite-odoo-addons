#!/usr/bin/env python3
"""Print BBB meeting id and join links for demo appointment id 1."""
import psycopg2

conn = psycopg2.connect(host="127.0.0.1", port=5432, user="odoo", password="odoo", dbname="cleanbite_demo")
cur = conn.cursor()
cur.execute(
    "SELECT cleanbite_bbb_meeting_id, cleanbite_bbb_moderator_link, cleanbite_bbb_attendee_link "
    "FROM calendar_event WHERE id = 1"
)
row = cur.fetchone()
print("MEETING_ID", row[0] if row else None)
print("MODERATOR_LINK", row[1] if row else None)
print("ATTENDEE_LINK", row[2] if row else None)
cur.close()
conn.close()
