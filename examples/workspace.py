"""Run one constant SELECT on the user's authorized ADB Observatory workspace."""
import os
import sys

from ava_client import AvaClient, AvaClientError


def run():
    url = os.environ.get("ADB_BASE_URL", "").strip()
    key = os.environ.get("ADB_API_KEY", "").strip()
    if not url or not key:
        raise ValueError("Set ADB_BASE_URL and ADB_API_KEY for your workspace.")
    with AvaClient(url, api_key=key, timeout=30) as db:
        page = db.execute("SELECT 7 AS n", limit=1)
        if page.get("rows") != [[7]]:
            raise RuntimeError("Unexpected result. Check the response format on this workspace.")
    print("ADB returned 7")


if __name__ == "__main__":
    try:
        run()
    except AvaClientError as exc:
        sys.exit("Workspace request failed (HTTP %s)." % exc.status)
    except OSError:
        sys.exit("Could not reach the workspace. Check the URL and TLS configuration.")
    except (RuntimeError, ValueError) as exc:
        sys.exit(str(exc))
