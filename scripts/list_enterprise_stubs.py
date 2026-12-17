#!/usr/bin/env python3
"""List Enterprise (OEEL-1) stub modules shown with Upgrade buttons.
Run with the Odoo venv python inside the Codespace.
Prints lines: name|shortdesc  and writes /tmp/enterprise_stubs.txt
"""
import psycopg2

conn = psycopg2.connect(host="127.0.0.1", port=5432, user="odoo", password="odoo", dbname="cleanbite_demo")
cur = conn.cursor()
cur.execute(
    "SELECT name, shortdesc FROM ir_module_module "
    "WHERE license = 'OEEL-1' AND application = true ORDER BY name"
)
rows = cur.fetchall()
cur.close()
conn.close()

lines = ["%s|%s" % (name, shortdesc or "") for name, shortdesc in rows]
text = "\n".join(lines) + "\n"
with open("/tmp/enterprise_stubs.txt", "w", encoding="utf-8") as fh:
    fh.write(text)
print(text, end="")
print("COUNT %d" % len(rows))
