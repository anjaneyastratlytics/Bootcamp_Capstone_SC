#!/usr/bin/env python
"""Optional SQL track: run the Day 1 SQL file on a private, throwaway PostgreSQL on your own laptop.

Needs:  pip install pgserver "psycopg[binary]"      (pgserver ships PostgreSQL itself: no installer, no admin rights)

Usage, from this lab folder:
    python run_sql.py                       run day01_network_lab.sql and print the results
    python run_sql.py my_queries.sql        run another SQL file (its \\copy paths are read from data/)
    python run_sql.py --shell               open an interactive psql prompt on the same database
    python run_sql.py --stop                stop the database server when you have finished

The database lives in the folder `.pgdata` next to this file. Delete that folder to start again from nothing.
It is your own practice copy of synthetic data. Never point this script at a shared or product database.
"""
import argparse
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PGDATA = HERE / ".pgdata"
DB = "academy_practice"

try:
    import pgserver
    import psycopg
except ImportError:
    sys.exit('Missing packages. Run:  pip install pgserver "psycopg[binary]"   then try again.')


def server():
    return pgserver.get_server(PGDATA, cleanup_mode=None)   # keeps running between calls until --stop


def ensure_db(srv):
    with psycopg.connect(srv.get_uri("postgres"), autocommit=True) as c:
        if not c.execute("select 1 from pg_database where datname = %s", (DB,)).fetchone():
            c.execute(f"create database {DB}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sql_file", nargs="?", default="day01_network_lab.sql")
    ap.add_argument("--shell", action="store_true", help="open an interactive psql prompt")
    ap.add_argument("--stop", action="store_true", help="stop the local server")
    a = ap.parse_args()
    bin_dir = pgserver._commands.POSTGRES_BIN_PATH
    if a.stop:
        subprocess.run([str(bin_dir / "pg_ctl"), "-D", str(PGDATA), "stop", "-m", "fast"])
        return
    data = HERE / "data"
    if not (data / "nodes.csv").exists():
        sys.exit("No data/ folder with nodes.csv next to this script. Unzip the Day 1 package and run from its lab folder.")
    srv = server()
    ensure_db(srv)
    psql = [str(bin_dir / "psql"), "-X", "-v", "ON_ERROR_STOP=1", "-P", "pager=off"]
    if a.shell:
        print(r"Connected to your practice database. Type \q to quit. \copy paths are relative to data/.")
        sys.exit(subprocess.run(psql + [srv.get_uri(DB)], cwd=data).returncode)
    sql = (HERE / a.sql_file).resolve()
    if not sql.exists():
        sys.exit(f"SQL file not found: {sql}")
    sys.exit(subprocess.run(psql + ["-f", str(sql), srv.get_uri(DB)], cwd=data, stdin=subprocess.DEVNULL).returncode)


if __name__ == "__main__":
    main()
