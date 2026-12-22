# Editions and deployment

First choose where SQL runs. Then decide whether the application also needs managed context execution, shared access or an online workspace.

| Capability | Core Free | Licensed Core | Observatory workspace |
|---|---|---|---|
| Where a query runs | Local process | Installed engine | Engine assigned to the workspace |
| How to start | Local runtime package | Compatible runtime and grant | HTTPS endpoint and authorized identity |
| Data capacity | 1,000,000 user rows per engine instance | Governed by deployment, resources and terms | Governed by the workspace and its engine |
| Access | Local CLI, C ABI and matching Python extension | Installed native interfaces and enabled services | Browser, remote SDK and HTTP API |
| Context plans | Build and inspect offline with the SDK | Execute with ACE enabled and authorized | Submit plans to an ACE-enabled workspace |
| Server and replication | Excluded | Require corresponding build and configuration | Managed by the deployment |

Observatory is an access layer. ACE is an execution capability. Check the runtime, grant and enabled services separately before relying on either.

## How the row limit works

Core Free needs no online activation, subscription or license file. Authentication still applies. Use local identity only on a trusted single-user workstation.

- All sessions in one engine instance share the row allowance. User-created temporary tables and copied tables consume rows. Ordinary query results and internal join buffers do not consume the allowance.
- Attaching a partitioned dataset counts the live rows across its parts, including virtually loaded parts. Reading fewer columns does not lower that count.
- A growth request that exceeds available capacity is refused. Existing rows remain available for reads, exports and supported operations that do not increase the count. The row allowance is independent of available memory.
- Check `/usage` in the console, `avapy.core_usage()` in Python or `ava_core_usage_get` in C. Watch both committed and reserved rows when several sessions write at once.

**Example.** With 900,000 rows in use and none reserved, a single 150,000-row import exceeds the remaining allowance by 50,000. Select a smaller source file before import, free unneeded rows or move to an appropriately licensed deployment. A query limit applied after loading cannot reduce the import size.

## Switching deployments

Back up saved data and close local sessions. Install the compatible licensed runtime with the required grant. Verify the tables, query results and session permissions before moving a workload. A license setting does not switch a Free binary to a different edition.

[Setup guide](start.md) · [Downloads and compatibility](downloads.md) · [Distribution terms](../NOTICE.md)
