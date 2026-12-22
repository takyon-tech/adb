# Grouped aggregation on ADB Core Free

How long does it take to group an in-memory table, add up its values and fetch the result in Python? This small benchmark varies the input size while keeping the result at 100 ordered rows.

```sql
SELECT bucket, COUNT(*) AS records, SUM(measure) AS total
FROM adb_trial
GROUP BY bucket
ORDER BY bucket
```

## Observed latency

| Input rows | Groups | Median | 95th percentile |
|---:|---:|---:|---:|
| 100,000 | 100 | 11.023 ms | 18.684 ms |
| 500,000 | 100 | 72.864 ms | 92.003 ms |
| 1,000,000 | 100 | 146.944 ms | 208.890 ms |

These measurements come from a single Linux x86-64 host with eight available logical CPUs, Intel Xeon Platinum 8175M, CPython 3.9 and an ADB Core Free Release build. [Individual measurements](samples.json) are in milliseconds. These numbers describe one warm, single-client workload. They do not predict cold starts, disk scans, joins, concurrency or remote query performance.

## Reproduce the measurement

Complete the [embedded setup](../docs/start.md#run-core-free-on-linux) and return to the repository root. Use a fresh local engine with no existing data. Each command starts a separate process.

```sh
export OMP_NUM_THREADS=2 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3.9 benchmarks/group_by.py --rows 100000
python3.9 benchmarks/group_by.py --rows 500000
python3.9 benchmarks/group_by.py --rows 1000000
```

[The program](group_by.py) generates two integer columns. The group is the row number modulo 100. The measure cycles from 1 through 997. It loads the CSV once, sets ADB parallelism to eight and warms the query three times. The next 21 timings include the Python call, SQL execution, result transfer and result cleanup. Input generation, CSV loading and checking the results are outside the timed region.

Every iteration checks all 100 counts and totals against an independent Python calculation. The median is the 11th ordered observation and the nearest-rank 95th percentile is the 20th. Search the output for `ADB_RESULT`. Record operating system, build, CPU allocation, thread settings, data types and background load when comparing runs.

[Back to ADB](../README.md)
