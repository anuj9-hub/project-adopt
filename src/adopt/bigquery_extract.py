"""Optional direct BigQuery check. Sequential local batches with cost caps and checkpoints."""

import argparse
import csv
import json
from datetime import UTC, date, datetime, timedelta

from google.cloud import bigquery

from .inputs import ROOT


def extract(project, start, end, base):
    if start > end or start < date(2018, 6, 12) or end > date(2018, 10, 3):
        raise ValueError("Choose a valid historical daily-table range.")
    base.mkdir(parents=True, exist_ok=True)
    client = bigquery.Client(project=project)
    query = (ROOT / "sql/extraction/03_events.sql").read_text()
    ledger = base / "usage.jsonl"
    month = datetime.now(UTC).strftime("%Y-%m")
    ledger_rows = [json.loads(s) for s in ledger.read_text().splitlines()] if ledger.exists() else []
    used = sum(row["reserved"] for row in ledger_rows if row["month"] == month)
    day = start
    while day <= end:
        label = day.strftime("%Y%m%d")
        dest = base / (label + ".csv")
        if not dest.exists():
            params = [bigquery.ScalarQueryParameter("day", "STRING", label)]
            plan = client.query(
                query,
                job_config=bigquery.QueryJobConfig(
                    dry_run=True, use_query_cache=False, query_parameters=params
                ),
            )
            cap = max(10 * 1024**2, int(plan.total_bytes_processed * 1.15) + 1024**2)
            if cap > 512 * 1024**2 or used + cap > 32 * 1024**3:
                raise RuntimeError("Project query budget reached. Inspect local ledger and Google usage.")
            with ledger.open("a") as f:
                f.write(json.dumps({"month": month, "day": label, "reserved": cap}) + "\n")
            used += cap
            job = client.query(
                query, job_config=bigquery.QueryJobConfig(maximum_bytes_billed=cap, query_parameters=params)
            )
            rows = job.result()
            temp = dest.with_suffix(".partial")
            with temp.open("w", newline="", encoding="utf-8") as out:
                w = csv.writer(out)
                w.writerow(field.name for field in rows.schema)
                for row in rows:
                    w.writerow(row.values())
            temp.replace(dest)
            with ledger.open("a") as f:
                f.write(
                    json.dumps(
                        {
                            "month": month,
                            "day": label,
                            "reserved": 0,
                            "job_id": job.job_id,
                            "billed": job.total_bytes_billed,
                        }
                    )
                    + "\n"
                )
        day += timedelta(days=1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--start", type=date.fromisoformat, required=True)
    parser.add_argument("--end", type=date.fromisoformat, required=True)
    args = parser.parse_args()
    extract(args.project, args.start, args.end, ROOT / "data/raw/direct")
