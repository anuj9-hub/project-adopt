# Setup, provenance and direct verification

## Windows and Anaconda

Extract the whole ZIP. In Anaconda Prompt, use `cd /d "C:\path\to\project-adopt"` with your actual folder. For exact library versions use the two-stage lock. The first file locks Conda's interpreter and system packages; the second locks Python dependencies for the same platform.

```bat
conda create -n adopt --file locks\conda-win-64.txt
conda activate adopt
python -m pip install -r locks\pip-win-64.txt
python -m pip install --no-deps -e .
python -m ipykernel install --user --name adopt --display-name "Python (ADOPT)"
jupyter notebook
```

In Anaconda Navigator, the equivalent launch after setup is Home → select the adopt environment → Jupyter Notebook → Launch. Open notebooks/00_start_here.ipynb, choose Python (ADOPT) and run from the top. If pandas or DuckDB is missing, compare the notebook's printed executable with `where python` in the activated prompt and re-register that kernel. For a regular unlocked install use `conda env create -f environment.yml`, activate, then run the editable install and ipykernel commands. Unzip before opening files. The included aggregate tables make every notebook and the Streamlit demo usable without a Google account.

## Recreate results

```bat
python -m adopt.pipeline --fetch
python -m adopt.diagnostics
python docs/experiments_build.py
python scripts/build_scenario.py
python scripts/build_figures.py
python -m pytest -q
streamlit run app/streamlit_app.py
```

The first command downloads version-pinned public extracts and uses their SHA-256 hashes. An already verified cache can run with `python -m adopt.pipeline`. The second command produces reconciliation, sensitivity and profile tables. Check `data/aggregates/dbt_checks.json`. A failed download can be retried and a checksum mismatch requires source-version review. To regenerate dbt documentation on Windows, run `set ADOPT_DB=%CD%\data\build\adopt.duckdb` and `dbt docs generate --project-dir dbt_adopt --profiles-dir dbt_adopt`. Use one writer at a time during rebuilds and close open DuckDB write connections on Windows. DuckDB is recreated locally; the large row-level database is omitted from distribution.

The slim archive may be obtained manually from the Kaggle version page if that host rate-limits automated downloads. Copy the seven Parquet partitions into data/raw. For the four source-B CSVs use the exact base URL and names in config.json. Save the first-open version CSV from release_url as data/raw/first_open_versions.csv. Re-run the loader to verify the fingerprints. For SHA mismatches compare the version and original bytes, including newlines, before replacing a fingerprint.

## Optional cross-check directly against Google

The original BigQuery API returned HTTP 401 without an authenticated project in this run. The local historical analysis used the three public extracts described in the source register. For independent verification create a BigQuery Sandbox project with billing disabled, open BigQuery Studio, and run sql/extraction/01_inventory.sql followed by 02_reconcile.sql. Inspect the estimated bytes first and set a maximum bytes billed in query settings. Compare row counts, distinct users, timestamps and table counts with baseline.csv. Run 04_telemetry.sql to verify event parameter availability.

For an optional separate row-level cross-check, authenticate on your machine with the Google Cloud CLI using `gcloud auth application-default login`. In Anaconda Prompt run `python -m adopt.bigquery_extract --project YOUR_SANDBOX_PROJECT --start 2018-06-12 --end 2018-06-12`. Extend the dates after reviewing the dry-run estimate and usage log. It writes daily CSVs to data/raw/direct and never overwrites canonical Parquet inputs. The local ledger reserves a conservative estimate before each request, caps a daily job at 512 MiB and caps one run history at 32 GiB per calendar month. Keep one extractor running; the ledger does not account for usage from other projects or clients. Google's published sandbox allowance is 1 TiB of queries per month and 10 GiB storage; the sandbox expires tables after 60 days. No hosted tables are created.

For the console-only fallback, replace @day in 03_events.sql with a quoted literal such as '20180612'. Save results → CSV (local file). If the UI result-size limit is reached, add `AND MOD(MOD(FARM_FINGERPRINT(COALESCE(user_pseudo_id,'')),16)+16,16)=0` to the WHERE clause. Repeat buckets 0 through 15, append the results once per day, verify counts against 02_reconcile.sql filtered to that day, and log the bytes for each query. These day partitions are a verification route; the standard analysis rebuild uses the checksum-pinned projection. Keep original source tables and the manual audit separate.

## Architecture and maintenance

Bronze Parquet + metadata → local DuckDB source tables → dbt staging/ordered facts → aggregate CSVs → Jupyter, Streamlit and Power BI → decisions, experiments and monitoring. The file names in dbt_adopt/models form the source-to-target map and their ref calls define lineage. Data dictionary and definitions are in Methods_and_data.md and KPI_Dictionary.csv. If a schema or event changes, inspect the inventory, update the relevant taxonomy or SQL, rerun regression tests, regenerate outputs, reconcile counts and record the decision.

The frozen system locks were generated from conda-forge with a Python 3.12 and pip solve on win-64 and linux-64. For lock maintenance resolve that environment on each target and export the explicit URLs and checksums with `conda list --explicit --md5`. Regenerate a matching fully pinned pip requirements file from requirements.txt for each target, then validate a clean installation before release. GitHub Actions uses the same locked Conda base and Python package file. Public CI uses a synthetic fixture and published aggregates; it never fetches the event files.

The build favors one DataFrame library and one CLI. Pandas reads small aggregates, DuckDB and dbt handle large files, SciPy and statsmodels handle inference, Matplotlib and Plotly draw charts, XlsxWriter generates the scenario workbook and Jupyter is the analysis interface. A scheduler, ML model and commercial hosted platform would add no evidence to this static engagement. Power BI Desktop is the only Windows-specific report surface. Dataset URLs and publisher restrictions are in the source register. All optional deployment steps require a separate publishing decision.

## Offline and local handover files

Open data/adopt_aggregates.duckdb to query the exported, aggregate-only results without downloading event rows. For example, run `SELECT * FROM rollup_funnel WHERE hours=24`. Use `python scripts/export_warehouse.py` to rebuild this file after refreshing the analysis. The architecture diagram is in Architecture.md and the executed verification scope is in QA.md.

## Local dashboard and case study

Open `portfolio/index.html` with a browser to view the case study offline. The Streamlit app reads the aggregate CSV files. Run `streamlit run app/streamlit_app.py` from the project folder in your active Anaconda environment.
