#!/usr/bin/env python3
"""Drop the partially-initialised demo DB. Run with the Odoo venv python.
Prints only a DB_DROPPED marker. Never prints credentials."""
import psycopg2

DB = "cleanbite_demo"


def main():
    conn = psycopg2.connect(host="127.0.0.1", port=5432, user="odoo", password="odoo", dbname="postgres")
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute(
        "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = %s AND pid <> pg_backend_pid()",
        (DB,),
    )
    cur.execute('DROP DATABASE IF EXISTS "%s"' % DB)
    cur.close()
    conn.close()
    print("DB_DROPPED")


if __name__ == "__main__":
    main()
