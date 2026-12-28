"""Single-attempt recovery. Durable ledger is GitHub issue 3, not runner storage."""
import datetime as dt
import json
import os
import sys
import time
import urllib.request
import uuid
from importlib.machinery import SourceFileLoader

PROJECT = "nqfdlucupdzdoslgtzkl"
LEDGER = "/issues/3"
MARKER = "supabase-pilot-restore-ledger-v1"

def call(url, token, method="GET", data=None):
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
               "Content-Type": "application/json", "User-Agent": "EFI-pilot-healthcheck"}
    body = None if data is None else json.dumps(data).encode()
    with urllib.request.urlopen(urllib.request.Request(url, body, headers, method=method), timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}

def should_attempt(status, ledger):
    return status == "INACTIVE" and ledger["state"] in ("resolved", "ready")

def recover():
    token = os.environ.get("SUPABASE_MANAGEMENT_TOKEN", "")
    if not token:
        raise RuntimeError("Cloud recovery not activated: GitHub secret SUPABASE_PILOT_MANAGEMENT_TOKEN is missing.")
    gh = os.environ["GH_TOKEN"]
    repo = os.environ["GH_REPO"]
    base = "https://api.github.com/repos/" + repo
    management = "https://api.supabase.com/v1/projects/" + PROJECT
    issue = call(base + LEDGER, gh)
    if issue["title"] != "Supabase pilot restore incident ledger":
        raise RuntimeError("Unexpected incident ledger; refusing recovery")
    ledger = json.loads(issue["body"])
    if ledger.get("marker") != MARKER or ledger.get("project") != PROJECT:
        raise RuntimeError("Invalid incident ledger; refusing recovery")
    if ledger.get("state") not in ("ready", "resolved", "attempted"):
        raise RuntimeError("Invalid recovery state")
    def save(state):
        body = json.dumps(state, sort_keys=True)
        call(base + LEDGER, gh, "PATCH", {"body": body})
        if call(base + LEDGER, gh)["body"] != body:
            raise RuntimeError("Could not verify durable incident state")
    def status():
        return call(management, token)["status"]
    current = status()
    if should_attempt(current, ledger):
        ledger.update(state="attempted", attempt_id=str(uuid.uuid4()),
                      attempted_at=dt.datetime.now(dt.timezone.utc).isoformat())
        # Record and verify BEFORE the non-retried POST, including uncertain responses.
        save(ledger)
        call(management + "/restore", token, "POST", {})
        print("One resume request accepted; waiting for healthy state.")
        current = status()
    elif current == "INACTIVE":
        raise RuntimeError("Pause incident already has a recorded attempt. No second request will be sent.")
    deadline = time.monotonic() + 600
    while current in ("COMING_UP", "RESTORING") and time.monotonic() < deadline:
        time.sleep(30)
        current = status()
    if current != "ACTIVE_HEALTHY":
        raise RuntimeError("Recovery not verified; current project status: " + current)
    monitor = SourceFileLoader("pilot_monitor", os.path.join(os.path.dirname(__file__), "supabase-pilot-monitor.py")).load_module()
    monitor.probe()
    # Reset eligibility only after confirmed healthy status AND the real three-table probe.
    if ledger["state"] == "attempted":
        ledger.update(state="resolved", resolved_at=dt.datetime.now(dt.timezone.utc).isoformat())
        save(ledger)
    print("PASS: healthy project and all three tables readable. Recovery owner is GitHub Actions only.")

if __name__ == "__main__":
    try:
        if len(sys.argv) > 1 and sys.argv[1] == "self-test":
            assert should_attempt("INACTIVE", {"state":"ready"})
            assert should_attempt("INACTIVE", {"state":"resolved"})
            assert not should_attempt("INACTIVE", {"state":"attempted"})
            assert not should_attempt("COMING_UP", {"state":"ready"})
            assert not should_attempt("RESTORING", {"state":"ready"})
            assert not should_attempt("ACTIVE_HEALTHY", {"state":"ready"})
            print("PASS: one attempt per incident; no attempt on transient or healthy status.")
        else:
            recover()
    except Exception as error:
        # Do not log response bodies, headers, credentials, or account details.
        print("ERROR: " + str(error), file=sys.stderr)
        sys.exit(1)
