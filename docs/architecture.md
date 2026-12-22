# ADB architecture

An application can ask for a SQL result or a context package. Both paths use the database to compute over the data the caller can access. A context request adds an explicit specification for which sources, evidence and output bounds the application needs.

## A query inside ADB Core

Consider the [regional revenue example](../examples/01_quickstart.py). Each row in the source file contains a region, a month and a revenue value. The application needs one result per region.

```sql
SELECT region, COUNT(*) AS months, SUM(revenue) AS total_revenue,
       AVG(revenue) AS avg_revenue
FROM sales
GROUP BY region
ORDER BY region
```

```mermaid
flowchart TB
    SQL["SQL statement and bound values"] --> Session["Session · identity · statement limits"]
    Session --> Parse["Parse and resolve names"]
    Catalog[("Catalog and access policies")] --> Parse
    Parse --> Read["Read region and revenue"]
    Data[("Column storage")] --> Read
    Read --> Group["Group by region · count · sum · average"]
    Group --> Sort["Order the three result rows"]
    Sort --> Client["Fetch a local result or a workspace page"]
```

**Column access.** ADB keeps values of a column together. The aggregate needs the region key and revenue values. It can count rows without using the month values. In a much wider table, the same projection avoids processing unrelated values.

**Execution.** The engine can operate on vectors of values and use parallel work for eligible operators. Data type, input size and available CPU instructions influence the path. Grouping keeps state for the distinct keys. A million rows grouped by a hundred buckets has a different memory profile from a million distinct keys.

**Results.** Native clients own a result handle until they release it. Embedded Python can use a context manager. An HTTP client retrieves result pages using the query identifier and the next offset returned by the workspace.

## Data lifetime

| Storage path | What the reader sees | What to retain |
|---|---|---|
| In-memory table | Current table state in the engine | Save or export data needed after shutdown |
| Saved table | A persisted image that can be loaded again | The image, its format and a verified backup |
| Partitioned data | A relation over the attached data parts | The part directory and its metadata |
| Stream ingestion | Updates accepted through a configured stream | Source sequence and checkpoint information for recovery |

An ordinary in-memory write does not establish a durable copy. Choose a persistence path before a service depends on restart behavior. Verify how the selected writer, storage and checkpoint configuration behave after an interruption.

## From stored data to agent context

Suppose an agent needs the calibration history behind a sensor reading. Returning the latest calibration alone could give the agent a value that was not in effect at the measurement time. The [ASOF example](../examples/03_asof_join.py) shows how to compute the value first. An application can then request the relevant records, identifiers and evidence for that computation.

```mermaid
sequenceDiagram
    participant App as Application
    participant Obs as Observatory
    participant ACE as ADB ACE
    participant DB as ADB Core
    App->>Obs: Submit a plan in an authenticated session
    Obs->>ACE: Bind identity, requested sources and limits
    ACE->>DB: Evaluate permitted reads and operations
    DB-->>ACE: Results and source metadata
    ACE-->>Obs: Bounded context and evidence references
    Obs-->>App: Context package and manifest identifier
    App->>Obs: Request evidence using the manifest identifier
    Obs-->>App: Permitted manifest details
```

This is the successful path for an ACE-enabled workspace. A request can fail validation, authorization, execution or evidence registration. A client should check the returned status before using the package.

### What the plan controls

| Decision | Example | Why it matters |
|---|---|---|
| Identity and sources | Bind the actual tenant and subject to an approved table | The server checks access independently of values in the plan |
| Selection | Read only the requested columns and eligible records | Irrelevant fields need not enter the context |
| Time | Select a version or resolve a time-dependent join | Current and historical values can differ |
| Budget | Limit returned rows and, where supported, tokens | The application controls input size |
| Evidence | Retain the run and manifest identifiers | A later investigation can trace a result to its sources |

### Long context and changing data

A source collection can be much larger than the input a model accepts in one call. ACE can organize a larger working set and select material for a particular request. The effective input still depends on the model, the request budget and the space reserved for instructions and output.

For repeated workloads, context views can maintain derived records as underlying data changes. Applications that require fresh inputs should check view admission, lag, late data and refresh state. A manifest records evidence about a run. Reproducing it later also depends on retention of the relevant data and versions.

[Build a plan](../examples/offline_plan.py) · [ACE request guide](https://github.com/takyon-tech/adb-developers/blob/main/docs/context.md) · [ACE route reference](https://github.com/takyon-tech/adb-developers/blob/main/docs/ace.md)

## Where Observatory runs

An embedded application loads the engine in its own process. An Observatory client sends HTTPS requests to a deployment that manages sessions, connections and query results. An application that only needs local SQL can use the C ABI or Python extension directly. Workspace keys and native session identities belong to different access paths.

[Feature matrix](features.md) · [Interfaces](downloads.md) · [Back to ADB](../README.md)
