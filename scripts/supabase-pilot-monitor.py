"""Read-only database probe and independent Actions success-age observer."""
import datetime as dt
import json
import os
import sys
import time
import urllib.request
import urllib.error

PROJECT = "nqfdlucupdzdoslgtzkl"
TITLE = "Supabase literature pilot needs attention"
MARKER = "<!-- supabase-pilot-watchdog -->"
UTC = dt.timezone.utc

def request(url, data=None, headers=None, method=None):
    payload = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(url, data=payload, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def probe():
    key = os.environ.get("SUPABASE_PILOT_KEY", "")
    if not key:
        raise RuntimeError("Missing pilot publishable key")
    headers = {"apikey": key, "Content-Type": "application/json"}
    # Modern publishable keys are API keys, not bearer JWTs.
    if key.startswith("eyJ"):
        headers["Authorization"] = "Bearer " + key
    for attempt in range(2):
        try:
            result = request("https://" + PROJECT + ".supabase.co/rest/v1/rpc/literature_pilot_healthcheck",
                             {}, headers, "POST")
            fields = ("editions_readable", "deliveries_readable", "events_readable")
            if not isinstance(result, dict) or not all(result.get(f) is True for f in fields):
                raise RuntimeError("Database probe returned an unexpected health response")
            print("PASS: all three pilot tables readable through the Data API. No row content returned.")
            return
        except urllib.error.HTTPError as error:
            if attempt or error.code < 500:
                raise RuntimeError("Data API health check failed, HTTP " + str(error.code)) from None
        except (urllib.error.URLError, TimeoutError):
            if attempt:
                raise RuntimeError("Data API health check unreachable after one read retry") from None
        time.sleep(5)
    raise RuntimeError("Database probe did not complete")

def age_hours(timestamp, now):
    return (now - dt.datetime.fromisoformat(timestamp.replace("Z", "+00:00"))).total_seconds() / 3600

def assess(last_success, latest_failed, workflow_active, now):
    if not workflow_active:
        return "The daily database workflow is disabled."
    if last_success is None:
        return "No successful real database probe is recorded."
    age = age_hours(last_success, now)
    if age >= 48:
        return f"No successful real database probe for {age:.1f} hours (limit: 48 hours)."
    if latest_failed:
        return "The latest real database probe failed."
    return None

def watch():
    repo = os.environ["GH_REPO"]
    token = os.environ["GH_TOKEN"]
    base = "https://api.github.com/repos/" + repo
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
               "Content-Type": "application/json", "X-GitHub-Api-Version": "2022-11-28"}
    def api(path, data=None, method=None):
        return request(base + path, data, headers, method)
    workflow = api("/actions/workflows/supabase-pilot-health.yml")
    runs = api("/actions/workflows/supabase-pilot-health.yml/runs?branch=main&per_page=50")["workflow_runs"]
    last_success = None
    latest_failed = False
    latest_real = None
    success_url = None
    for run in runs:
        if run["status"] != "completed":
            continue
        jobs = api("/actions/runs/" + str(run["id"]) + "/jobs?per_page=100")["jobs"]
        probes = [j for j in jobs if j["name"] == "Database probe" and j["conclusion"] != "skipped"]
        if not probes:
            continue
        job = probes[0]
        if latest_real is None:
            latest_real = run["html_url"]
            latest_failed = job["conclusion"] != "success"
        if job["conclusion"] == "success":
            last_success = job["completed_at"]
            success_url = run["html_url"]
            break
    now = dt.datetime.now(UTC)
    problem = assess(last_success, latest_failed, workflow["state"] == "active", now)
    # Public-repository schedules can be disabled after 60 days without activity.
    commit = api("/commits/main")
    commit_age = age_hours(commit["commit"]["committer"]["date"], now)
    if not problem and commit_age >= 50 * 24:
        problem = "Repository has had no commit for 50 days. Check GitHub's 60-day schedule inactivity limit."
    issues = api("/issues?state=open&creator=github-actions%5Bbot%5D&per_page=100")
    alert = next((i for i in issues if MARKER in (i.get("body") or "")), None)
    if problem:
        body = (MARKER + "\n\n" + problem + "\n\nLast successful database check: " +
                (last_success or "none") + "\n\nLast successful run: " + (success_url or "none") +
                "\n\nLatest actual probe: " + (latest_real or "none") +
                "\n\nCheck the Supabase project and Actions logs. No automatic restore, upgrade, publication or data writes are performed."
                "\n\nThis issue is assigned to @espierin for GitHub notification. Notification email depends on GitHub account preferences.")
        if alert is None:
            api("/issues", {"title": TITLE, "body": body, "assignees": ["espierin"]}, "POST")
        # Keep a single open alert. Avoid repeated notifications for the same outage.
        print("ALERT: " + problem)
        raise RuntimeError("Pilot watchdog requires attention; see the assigned GitHub issue.")
    if alert:
        number = str(alert["number"])
        api("/issues/" + number + "/comments",
            {"body": "Recovered. All three tables passed the real Data API check. Verified successful run: " + success_url}, "POST")
        api("/issues/" + number, {"state": "closed", "state_reason": "completed"}, "PATCH")
    print("PASS: successful real database probe within 48 hours; daily workflow active.")

def self_test():
    now = dt.datetime(2026, 12, 28, 12, tzinfo=UTC)
    assert assess("2026-12-26T12:00:00Z", False, True, now)
    assert assess("2026-12-26T12:00:01Z", False, True, now) is None
    assert assess(None, False, True, now)
    assert assess("2026-12-28T11:00:00Z", True, True, now)
    assert assess("2026-12-28T11:00:00Z", False, False, now)
    print("PASS: stale boundary, missing success, failure and disabled workflow.")

if __name__ == "__main__":
    try:
        {"probe": probe, "watch": watch, "self-test": self_test}[sys.argv[1]]()
    except Exception as error:
        # Never print HTTP response bodies or authentication headers.
        print("ERROR: " + str(error), file=sys.stderr)
        sys.exit(1)
