<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/adb-wordmark.svg">
    <img src="assets/adb-wordmark-light.svg" width="182" alt="ADB">
  </picture>
</h1>

**An in-memory columnar database and context engine for analytics and AI agents.**

ADB runs SQL over changing data. Applications can query the database directly or ask the context engine for a bounded set of facts and the evidence behind them.

[Get started](docs/start.md) · [Architecture](docs/architecture.md) · [Feature matrix](docs/features.md) · [Benchmarks](benchmarks/README.md) · [SDK downloads](docs/downloads.md)

## Choose your starting point

| I want to… | Start here | What you need |
|---|---|---|
| Inspect the data an agent would request | [Build a context plan](#try-a-context-plan) | Python 3.9+ |
| Run SQL in my own process | [Install and run Core Free](docs/start.md#run-core-free-on-linux) | ADB Core Free runtime for Linux |
| Query a hosted workspace | [Connect to Observatory](docs/start.md#query-an-observatory-workspace) | Workspace URL and read access |
| Integrate a database, tool or application | [SDKs, drivers and connectors](docs/downloads.md) | A compatible client and deployment |

## One database, two ways to use the result

A monitoring service records readings every five minutes. Calibration settings can change at any time. To correct a reading, you need the calibration that was in effect **when the reading was taken**.

```sql
SELECT t.device_id, t.ts, t.reading, c.offset, t.reading - c.offset AS corrected
FROM telemetry t ASOF JOIN calibrations c
ON t.device_id = c.device_id AND t.ts = c.applied_at
ORDER BY t.device_id, t.ts
```

| Device | Reading time | Reading | Latest applicable offset | Corrected |
|---|---|---:|---:|---:|
| unit-0417 | 14:10 | 72.418 | 0.516 | 71.902 |
| unit-0417 | 14:15 | 72.455 | 0.522 | 71.933 |

The offset changed at 14:12. In ADB's `ASOF JOIN` syntax, the timestamp equality selects the latest eligible calibration at or before each reading for that device. [Run the checked example](examples/03_asof_join.py) against the [readings](examples/data/telemetry.csv) and [calibration history](examples/data/calibrations.csv).

A dashboard can plot the corrected values directly. An agent investigating the change may also need the calibration records, source versions and a limit on how much history to return. An ACE plan describes that second request.

## How ADB fits together

```mermaid
flowchart TB
    Native["Embedded application · SQL console"] --> Core
    Remote["Python · JavaScript · REST"] --> Obs["ADB Observatory"]
    Obs -->|SQL session| Core["ADB Core · columnar SQL execution"]
    Obs -->|Context plan| ACE["ADB ACE · context execution"]
    ACE -->|Read authorized data| Core
    Core -->|Query results| Rows["Rows and columns"]
    ACE -->|Context results| Package["Selected facts and evidence"]
```

- **ADB Core** stores data by column and runs analytical SQL, time-series operations, statistical functions and machine learning close to the data.
- **ADB ACE** evaluates a plan under the caller's identity. The application receives selected data and can inspect the evidence for a run.
- **ADB Observatory** provides the workspace for SQL sessions, data connections and context workflows. Services use the same workspace over HTTPS.

[Follow a query through the engine](docs/architecture.md) · [Compare editions and deployment options](docs/editions.md)

## Try a context plan

Build and validate a plan locally without a workspace, database installation or language model. Use an isolated Python environment.

```sh
git clone https://github.com/takyon-tech/adb.git
cd adb
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
python examples/offline_plan.py > sales-plan.json
python tools/adb.py check sales-plan.json
```

The check prints `sales_context` and a plan fingerprint. Open `sales-plan.json` to see the source, selected fields and three-row limit. The plan contains no sales records. A live request requires an authorized ACE deployment.

## Explore further

| Resource | What you will find |
|---|---|
| [Developer SDKs](https://github.com/takyon-tech/adb-developers) | Python, C/C++, JDBC, JavaScript, MCP and language examples |
| [Interfaces and releases](docs/downloads.md) | Tested versions, OpenAPI documents, compatibility and known gaps |
| [Seven embedded examples](https://github.com/takyon-tech/ava-examples) | Window functions, ASOF joins, regression, random forests, vector ranking and pandas |
| [Core Free benchmark](benchmarks/README.md) | Group 100,000 to one million rows, validate the totals and compare timings |
| [Takyon Technologies](https://github.com/takyon-tech) | ADB and Quipu OS |

**Distribution.** This repository hosts product documentation, examples and benchmark code. Takyon distributes the database runtime separately. [Licensing and support](NOTICE.md)
