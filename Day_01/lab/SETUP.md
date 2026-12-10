# Laptop setup for the labs (do this once, before Day 1)

You need **Python with pandas**. That is all the course labs require. A database is **not** required.
PostgreSQL is used only by the **optional** SQL track on Day 1.

The data come inside each day's package, in `lab/data/`. Nothing has to be downloaded, imported or loaded into a
database. The data are synthetic: Norvane Filtration Group is a fictional company.

## 1. Get the files

1. Copy `Day-01-learner.zip` from the course shared folder to your laptop, for example to `Documents\Academy\`.
2. Right-click the file, choose **Extract All**, and open the extracted folder. Do not work inside the zip.
3. Open `Week-01\Day-01\lab\`. It contains:
   - `README.md` (the tasks);
   - `day01_network_lab.py` (the Python starter);
   - `day01_network_lab.sql` (the optional SQL track);
   - `data\` (the CSV files);
   - `capstone-M1-template.md`.

Each later day has its own package with the same layout. Extract each one next to the others.

## 2. Install Python (about 10 minutes)

Skip this section if `python --version` already shows 3.10 or later and `python -c "import pandas"` gives no error.

1. Install Python 3.12 from <https://www.python.org/downloads/>. On the first installer screen, tick **Add python.exe
   to PATH**. If your laptop is managed and blocks the installer, ask IT, or use an Anaconda installation if you already
   have one.
2. Open a new **Command Prompt** or **PowerShell** window and check:

   ```
   python --version
   ```

3. Install the two libraries the labs use:

   ```
   python -m pip install pandas numpy
   ```

   If `pip` reports a proxy or certificate error, ask IT for the company's PyPI settings. Do not disable certificate
   checks.

## 3. Check that the Day 1 starter runs

```
cd <your folder>\Week-01\Day-01\lab
python day01_network_lab.py
```

It should print `Task 1: data checks` with 10 nodes (3 plants, 7 DCs) and 11 lanes, ending with
`lanes whose reverse also exists: ['EDC->SDC', 'SDC->EDC']`. The later tasks print `None` until you fill in their
`TODO` blocks, following `README.md`.

## 4. Optional: the SQL track on Day 1

Use this only if you want to practise SQL. Choose one of the two routes.

**Route A: no installation of PostgreSQL itself (recommended for laptops).** `pgserver` brings its own PostgreSQL. It
needs no administrator rights and installs no service.

```
python -m pip install pgserver "psycopg[binary]"
cd <your folder>\Week-01\Day-01\lab
python run_sql.py                 # loads data\ into your practice database and runs day01_network_lab.sql
python run_sql.py --shell         # opens an interactive psql prompt on the same database (type \q to leave)
python run_sql.py --stop          # stops the database when you have finished
```

- The first run creates a private database in the folder `lab\.pgdata`. Delete that folder to start again.
- Add your queries to `day01_network_lab.sql` and run `python run_sql.py` again. The file drops and reloads its own
  schema each time, so a rerun always starts clean.

**Route B: you already have PostgreSQL installed.** Create a practice database of your own, then run from the
`data\` folder so the `\copy` paths resolve:

```
createdb academy_practice
cd <your folder>\Week-01\Day-01\lab\data
psql -v ON_ERROR_STOP=1 -f ..\day01_network_lab.sql -d academy_practice
```

Whichever route you use, only ever run course scripts against your own practice database, never a shared or work
database.

**Excel** is acceptable for Tasks 4 and 5 if you prefer it to code.

## If something goes wrong

| Message | What to do |
|---|---|
| `'python' is not recognized` | Python is not on PATH. Reinstall with **Add python.exe to PATH** ticked, or try `py` instead of `python` |
| `No module named pandas` | Run `python -m pip install pandas numpy` |
| `FileNotFoundError ... data` | You are not in the `lab` folder, or the zip was not extracted. `cd` into `Week-01\Day-01\lab` |
| `Missing packages` (from `run_sql.py`) | Run `python -m pip install pgserver "psycopg[binary]"` |
| `could not open file "nodes.csv"` (Route B) | Run `psql` from the `data\` folder, as shown above |

Bring any other error message to the session, with the command you ran.
