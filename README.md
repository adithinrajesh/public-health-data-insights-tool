# Public Health Data Insights Tool

[![CI](https://github.com/adithinrajesh/public-health-data-insights-tool/actions/workflows/ci.yml/badge.svg)](https://github.com/adithinrajesh/public-health-data-insights-tool/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)

A Flask web application for exploring a healthcare dataset of ~55,500 patient admissions. Users can filter, summarise, visualise and edit patient records, and export the results as CSV. Data is cleaned with pandas and stored in SQLite.

![Curated visualisation: average billing per insurance provider](docs/visualisation.png)

## Features

- **Filtering:** combine filters on age, gender, hospital, medical condition, doctor, admission date and billing amount, with paginated results and input validation
- **Summaries:** group by any categorical column and aggregate with mean, min, max or count
- **Curated visualisations:** 18 charts covering demographics, admissions, billing, conditions, medications, test results, length of stay and correlations (Matplotlib and Seaborn)
- **Patient management (CRUD):** create, read, update and delete patient records through a JSON API
- **CSV export:** download filtered records or summary tables
- **Activity logging:** filters, summaries, exports and record changes are logged to `logs/app.log`

![Filtered patient records](docs/filter.png)

## Architecture

```text
Browser (HTML + JavaScript fetch)
        │
        ▼
Flask blueprints (app/routes.py)
  ├── /filter, /summary, /visualisation   analysis and charts
  ├── /crud/...                           patient record API
  └── /export/...                         CSV downloads
        │
        ▼
src/analysis.py   parameterised SQL filters and summary helpers
src/cleaning.py   normalisation of text, numbers and dates
src/database.py   table creation and CSV import
        │
        ▼
SQLite (db/health_data.db)
```

Filters are built as parameterised SQL queries, and column names used in dynamic queries are checked against an allow-list.

## Getting started

Requires Python 3.10 or later.

```bash
git clone https://github.com/adithinrajesh/public-health-data-insights-tool.git
cd public-health-data-insights-tool
```

```bash
pip install -r requirements.txt
```

```bash
python run_flask.py
```

Then open http://127.0.0.1:5000/ in your browser.

The repository includes a ready-to-use database at `db/health_data.db`. To rebuild it from the raw CSV, delete the file and run:

```bash
python run_db.py
```

```bash
python run_cleaning.py
```

### Configuration

| Variable | Purpose | Default |
|---|---|---|
| `HEALTH_DB_PATH` | Path to the SQLite database | `db/health_data.db` |
| `SECRET_KEY` | Flask secret key | development placeholder |

## Running tests

```bash
pytest -v
```

The tests build a temporary SQLite database with sample patients, so they never touch the real data. They cover filtering, summaries, cleaning, every page, the visualisation endpoint, the CRUD API and the CSV exports.

## Project structure

```text
app/
├── __init__.py           Flask application factory
├── routes.py             Page, analysis, visualisation, CRUD and export routes
└── templates/            HTML pages
src/
├── analysis.py           Filtering and summary logic
├── cleaning.py           Data cleaning
├── config.py             Database path configuration
├── database.py           Table creation and CSV loading
└── logging_setup.py      File and console logging
data/raw/                 Source CSV
db/                       SQLite database
tests/                    pytest suite
run_flask.py              Start the web app
run_db.py                 Create the database from the CSV
run_cleaning.py           Clean the data stored in the database
```

## Dataset

The data is a synthetic healthcare dataset (no real patients) with one row per admission: patient name, age, gender, blood type, medical condition, admission and discharge dates, doctor, hospital, insurance provider, billing amount, room number, admission type, medication and test results.

## Tech stack

Python · Flask · pandas · SQLite · Matplotlib · Seaborn · pytest
