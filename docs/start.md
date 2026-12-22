# Start using ADB

Choose a path based on where the query runs. The offline plan uses only the remote client. Embedded SQL runs in a local ADB process. Observatory runs SQL in an authorized workspace.

## Inspect a context plan locally

Follow the [offline commands](../README.md#try-a-context-plan) in the repository root. The dependency file pins the remote SDK wheel and its SHA-256 digest. Installation needs network access to GitHub. After installation you can build and validate the plan offline.

[The example](../examples/offline_plan.py) binds a fictional tenant and subject to a template. It names `sales` as its source and requests up to three rows containing `region` and `revenue`. Change the limit in the example and regenerate the file to see how the plan fingerprint changes. A limit alone does not specify which three rows should come first.

The local check validates the document. Only a workspace can check source access, apply policy and run the plan. For a live execution, follow the [ACE walkthrough](https://github.com/takyon-tech/adb-developers/blob/main/docs/context.md) using your assigned identity.

## Run Core Free on Linux

ADB Core Free runs locally without a license file or activation. Use a **Core Free runtime package supplied by Takyon**. The public SDK wheels require a separate engine for embedded SQL. There is no public Core Free engine binary in this repository.

1. Install or unpack the supplied Linux runtime using its package instructions. Point `ORHOME` at the installation directory containing `bin/ava` and `lib/libava.so`.
2. Use the runtime's environment and native dependencies. Verify that the executable is present before starting the console.
3. For a single-user test on a trusted workstation only, select local identity for this process. Shared services must use their configured authenticated identity.

```sh
test -x "$ORHOME/bin/ava" && AVA_PRINCIPAL_MODE=local "$ORHOME/bin/ava"
```

At the `ava>` prompt, enter each line separately.

```text
/usage
SELECT 7 AS n
exit
```

Expect a row with the value 7. Core Free allows 1,000,000 user rows shared by sessions in one engine instance. Read the [capacity rules](editions.md#how-the-row-limit-works) before loading a large dataset.

### Run the embedded Python examples

Use a Core Free package with the native Python extension, a compatible CPython 3.9 interpreter and NumPy. Start in the repository root. These commands assume the Linux package layout and that the runtime's native dependencies are available.

```sh
export PYTHONPATH="$ORHOME/lib/python3.9/site-packages${PYTHONPATH:+:$PYTHONPATH}"
cd examples
AVA_PRINCIPAL_MODE=local python3.9 01_quickstart.py
AVA_PRINCIPAL_MODE=local python3.9 03_asof_join.py
cd ..
```

The first program checks eight months per region. The second checks the applicable calibration for all twelve readings. Each command runs in a fresh process.

| Region | Months | Total revenue |
|---|---:|---:|
| AMER | 8 | 42,500,643 |
| APAC | 8 | 19,189,832 |
| EMEA | 8 | 32,120,085 |

If `avapy` cannot be imported, check the Python ABI and shared library paths for your runtime. If `ava` is missing but `avapy` is installed, install the compatible [embedded wrapper](downloads.md) in the same environment. Import `avapy` first in engine scripts.

## Query an Observatory workspace

Install the [remote SDK](../requirements.txt) using the virtual environment from the offline example. Have your secret manager supply `ADB_BASE_URL` and `ADB_API_KEY` for an authorized workspace. Use the HTTPS workspace origin as the base URL. Keep credentials out of source code and command history.

```sh
python examples/workspace.py
```

[The program](../examples/workspace.py) binds a session, issues `SELECT 7 AS n` with a one-row limit and checks the returned value. It does not read customer tables or create data. A successful check prints `ADB returned 7`.

For catalog discovery, use an interactive login where required. See the [workspace API](https://github.com/takyon-tech/adb-developers/blob/main/docs/api.md) for authentication, parameters, paging and cancellation. See the [source walkthrough](https://github.com/takyon-tech/adb-developers/tree/main/connectors) to inspect a configured connection before importing.

[Back to ADB](../README.md)
