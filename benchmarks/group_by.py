"""Measure a grouped aggregate in a fresh local ADB process with synthetic data."""
import avapy
from avapy import asql_checked as asql
import ava
import argparse
import csv
import json
import os
from pathlib import Path
import statistics
import tempfile
from time import perf_counter_ns


SQL = ("SELECT bucket, COUNT(*) AS records, SUM(measure) AS total "
       "FROM adb_trial GROUP BY bucket ORDER BY bucket")


def fixture(count):
    totals = [[key, 0, 0] for key in range(100)]
    with open("trial.csv", "w", encoding="ascii", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["bucket", "measure"])
        for i in range(count):
            key, value = i % 100, 1 + i % 997
            writer.writerow((key, value))
            totals[key][1] += 1
            totals[key][2] += value
    return totals


def measure(db, expected):
    start = perf_counter_ns()
    with db.sql(SQL) as result:
        rows = result.fetchall()
    elapsed = perf_counter_ns() - start
    if [list(row) for row in rows] != expected:
        raise RuntimeError("Aggregate differs from the reference calculation")
    return round(elapsed / 1_000_000, 3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=100_000, choices=(100_000, 500_000, 1_000_000))
    count = parser.parse_args().rows
    start_dir = Path.cwd()
    with tempfile.TemporaryDirectory() as work:
        try:
            os.chdir(work)
            expected = fixture(count)
            with ava.connect() as db:
                asql(".load 'trial.csv' AS adb_trial parameter(format=flat, delimiter=',', header=true)")
                for _ in range(3):
                    measure(db, expected)
                times = [measure(db, expected) for _ in range(21)]
        finally:
            os.chdir(start_dir)
    print("ADB_RESULT " + json.dumps({"rows": count, "groups": len(expected),
          "median_ms": statistics.median(times), "p95_ms": sorted(times)[19], "samples_ms": times}))


if __name__ == "__main__":
    asql("/fw on")
    asql("/v off")
    asql("/pl 8")
    main()
