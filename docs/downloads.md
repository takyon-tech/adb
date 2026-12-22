# SDKs, drivers and API access

[Developer release v1.2.1-rc.2](https://github.com/takyon-tech/adb-developers/releases/tag/v1.2.1-rc.2) · [All source materials](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/adb-developers-v1.2.1-rc.2.zip) · [SHA-256 checksums](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/SHA256SUMS)

This is a **developer preview**. Its version identifies the SDKs and references. The engine has its own release cycle. These downloads do not install the ADB database runtime or create a hosted account.

## Choose an interface

| Interface | Download or reference | Requirements |
|---|---|---|
| Python over HTTPS | [Remote SDK wheel](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/ava_client-1.2.1rc2-py3-none-any.whl) · [Source](https://github.com/takyon-tech/adb-developers/tree/v1.2.1-rc.2/python) | Python 3.9+ for offline plans and authorized workspace calls |
| Embedded Python | [Embedded wrapper wheel](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/adb_embedded-1.2.1rc2-py3-none-any.whl) · [89 native callables](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/native/avapy.md) | Matching CPython 3.9 `avapy` extension and installed native libraries |
| C and C++ | [35 ABI functions](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/native/functions.md) · [Headers and examples](https://github.com/takyon-tech/adb-developers/tree/v1.2.1-rc.2/native) | ADB runtime with ABI 2 |
| JDBC | [JAR](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/ava-jdbc-1.2.1rc2.jar) · [JNI bridge and build instructions](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/drivers/README.md) | JDK 17, matching JNI bridge and engine installation |
| Java, C# and R | [Language examples](https://github.com/takyon-tech/adb-developers/tree/v1.2.1-rc.2/bindings) | See the per-language runtime and build dependencies |
| JavaScript and TypeScript | [Server-side client and declarations](https://github.com/takyon-tech/adb-developers/tree/v1.2.1-rc.2/javascript) | Compatible Fetch runtime and workspace |
| ODBC | [Direct query diagnostic](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/drivers/odbc/query.c) | Native driver and unixODBC headers. Parameter binding is incomplete. |
| ADBC | [Arrow diagnostic](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/drivers/adbc/query.py) | Requires Arrow export. The tested V1 build did not return a readable stream. |
| MCP | [11 tool definitions and discovery helpers](https://github.com/takyon-tech/adb-developers/tree/v1.2.1-rc.2/mcp) | Connect an initialized session to a compatible MCP server |

## REST and context

The route catalog documents what exists in the workspace. Start with the reviewed contract when building a client. Discovery grants no permissions, and deployment-specific or internal routes may change.

| Scope | Read | Download |
|---|---|---|
| 12 operations with reviewed request and response schemas | [SQL, sessions and context](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/docs/api.md) | [OpenAPI](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/adb-v1.json) |
| 221 registered workspace operations | [Route index](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/docs/workspace.md) | [OpenAPI route catalog](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/workspace-v1.json) |
| 36 ACE operations included in the workspace total | [Context, views and evidence](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/docs/ace.md) | [ACE route catalog](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/ace-v1.json) |
| Context plans, evidence and tools | [Build and inspect a plan](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/docs/context.md) | [Schemas](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/adb-schemas-v1.2.1-rc.2.zip) |

## Connect an external source

[Browse 66 registered entries](https://github.com/takyon-tech/adb-developers/blob/v1.2.1-rc.2/docs/connectors.md) · [Configuration schemas](https://github.com/takyon-tech/adb-developers/releases/download/v1.2.1-rc.2/connector-catalog.json) · [Discovery and preview example](https://github.com/takyon-tech/adb-developers/tree/v1.2.1-rc.2/connectors)

| Family | Entries |
|---|---:|
| SaaS and HTTPS APIs | 47 |
| Relational databases | 5 |
| Cloud data warehouses | 4 |
| File services | 4 |
| Object storage | 3 |
| Data sharing | 2 |
| Streaming | 1 |

OpenSharing is an alias for Delta Sharing. Oracle is planned. Kafka supports a bounded read in this catalog. A registration does not establish live vendor connectivity. Check the specific workspace, installed driver, source credentials and permitted operations before importing.

## Verify a download

Download the checksum file and the artifact into the same directory. On Linux, compare the remote SDK wheel with its recorded hash.

```sh
grep '  ava_client-1.2.1rc2-py3-none-any.whl$' SHA256SUMS | sha256sum --check
```

The [quickstart dependency file](../requirements.txt) pins the same wheel and hash. [Installation](start.md) · [Edition boundaries](editions.md) · [Back to ADB](../README.md)
