# ADB feature matrix

Use this matrix to choose a starting point. **Example** links to a runnable workload tested on Linux. **Engine** documents a capability whose behavior depends on the operation, storage path and build. **Optional** indicates an additional feature, dependency or deployment requirement. A feature listed here does not imply availability in every edition.

## SQL and computation

| Capability | How it works | Access |
|---|---|---|
| Columnar data | Read and compute on selected typed columns. Numeric and text columns can have different representations. | [Engine](architecture.md#a-query-inside-adb-core) |
| Vectorized and parallel operations | Apply operations across batches of values, with CPU-specific kernels where available. | [Benchmark](../benchmarks/README.md) |
| SQL and table definitions | Create and populate tables, project expressions, filter, sort, aggregate and update data. | [Example](../examples/01_quickstart.py) |
| Joins and derived relations | Combine tables, use subqueries, common table expressions and set operations. | Engine |
| Time alignment | Match each reading to the most recent applicable record for the same key. | [ASOF example](../examples/03_asof_join.py) |
| Window analytics | Compute lags and moving statistics within ordered partitions. | [Example](https://github.com/takyon-tech/ava-examples/blob/main/02_window_analytics.py) |
| Prepared statements | Keep SQL structure separate from bound values. | [C API](https://github.com/takyon-tech/adb-developers/blob/main/native/functions.md) and [JDBC](https://github.com/takyon-tech/adb-developers/tree/main/drivers/jdbc) |
| Statistical analysis | Estimate coefficients and fit statistics. Some routines require a compatible math runtime. | [Regression example](https://github.com/takyon-tech/ava-examples/blob/main/04_regression.py) |
| Machine learning | Train and inspect a model over tabular data. Evaluate on held-out data for real applications. | [Random forest example](https://github.com/takyon-tech/ava-examples/blob/main/05_ml_random_forest.py) |
| Python interoperability | Fetch rows or convert an aggregate to a DataFrame and NumPy array. | [Example](https://github.com/takyon-tech/ava-examples/blob/main/07_pandas_numpy.py) |

## Storage, ingestion and operations

| Capability | What to check | Access |
|---|---|---|
| Load and export | CSV format, headers, delimiters and inferred types. Save data needed across process restarts. | [Example](../examples/01_quickstart.py) |
| Binary tables and compression | Choose storage and compression with the target read and write patterns in mind. | Engine |
| Partitioned and virtual loading | Read attached data parts without requiring the same materialization strategy as a full load. Logical capacity still applies. | [Engine](editions.md#how-the-row-limit-works) |
| Streaming | Append records or apply keyed changes. Account for duplicates, ordering, checkpoints and replay. | [Optional client](https://github.com/takyon-tech/adb-developers/tree/main/embedded-python/ava_stream) |
| External data | Discover configured sources, list objects and inspect a small preview before importing. | [Observatory](https://github.com/takyon-tech/adb-developers/tree/main/connectors) |
| Session and policy | Bind an identity and check permissions on the selected data. Control resource use with statement limits. | [Native interface](https://github.com/takyon-tech/adb-developers/blob/main/native/include/ava.h) |
| Query management | Retain the query ID for cancellation, status and result paging where supported. | [Workspace API](https://github.com/takyon-tech/adb-developers/blob/main/docs/api.md) |
| Snapshot and recovery | Identify source versions and choose the storage and checkpoint path for recovery. | [Engine](architecture.md#data-lifetime) |

## Retrieval, context and agents

| Capability | What it provides | Access |
|---|---|---|
| Vector ranking | Compare vectors using a common feature space. The example uses explicit numeric features. | [Example](https://github.com/takyon-tech/ava-examples/blob/main/06_vector_search.py) |
| Text and hybrid retrieval | Combine lexical matching, vector retrieval and ranking. Match the index and embedding model to the corpus. | Optional |
| SQL assistance | Draft a read query from a natural-language request, inspect it and decide whether to execute. | Optional native assistant |
| Context plans | Declare sources, operations, principal and response bounds. | [Offline example](../examples/offline_plan.py) |
| Context execution | Validate, explain and execute plans with an authorized identity. | [ACE](https://github.com/takyon-tech/adb-developers/blob/main/docs/context.md) |
| Long context | Maintain a larger working set and select a bounded input for the next request. | [ACE](architecture.md#long-context-and-changing-data) |
| Evidence and lineage | Inspect a run's manifest, sources, plans and trace where retained. | [ACE API](https://github.com/takyon-tech/adb-developers/blob/main/docs/ace.md) |
| Context views and subscriptions | Inspect refresh status, changes, late data, events and notices. | Optional ACE workspace features |
| Agent integration | Discover advertised MCP tools and check their input schemas before calling them. | [MCP client](https://github.com/takyon-tech/adb-developers/tree/main/mcp) |

[Choose an edition](editions.md) · [Find your SDK](downloads.md) · [Back to ADB](../README.md)
