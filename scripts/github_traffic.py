"""Publish GitHub traffic totals and keep public interaction alerts locally."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess


OWNER = "ASHMEET555"
ROOT = Path(__file__).resolve().parents[1]
DATA = Path(os.environ["LOCALAPPDATA"]) / "AshmeetGitHubWatcher"
INTERACTIONS = {
    ("WatchEvent", "started"): "starred",
    ("ForkEvent", ""): "forked",
    ("IssuesEvent", "opened"): "opened an issue in",
    ("PullRequestEvent", "opened"): "opened a PR in",
    ("IssueCommentEvent", "created"): "commented in",
    ("PullRequestReviewCommentEvent", "created"): "left a PR comment in",
    ("CommitCommentEvent", "created"): "left a commit comment in",
}


def command(*args, quiet=False):
    return subprocess.run(
        args, cwd=ROOT, check=True, capture_output=quiet, encoding="utf-8", timeout=120
    ).stdout


def github(path, paginate=False):
    options = ("--paginate", "--slurp") if paginate else ()
    raw = command("gh", "api", path, *options, quiet=True)
    data = json.loads(raw)
    return [item for page in data for item in page] if paginate else data


def pull_repo(repo):
    name = repo["full_name"]
    traffic = {}
    errors = []
    for metric in ("views", "clones"):
        try:
            traffic[metric] = github(f"repos/{name}/traffic/{metric}")
        except (subprocess.SubprocessError, ValueError) as error:
            errors.append(f"{name} {metric}: {getattr(error, 'stderr', '') or error}")
    try:
        events = github(f"repos/{name}/events?per_page=100", paginate=True)
    except (subprocess.SubprocessError, ValueError) as error:
        events = []
        errors.append(f"{name} events: {getattr(error, 'stderr', '') or error}")
    return repo, traffic, events, errors


def detect_event(event, repo):
    actor = event["actor"]["login"]
    payload = event.get("payload") or {}
    action = INTERACTIONS.get((event["type"], payload.get("action", "")))
    if event.get("public") is not True or actor.casefold() == OWNER.casefold() or not action:
        return None
    url = repo["html_url"]
    for key in ("forkee", "comment", "issue", "pull_request"):
        item = payload.get(key)
        if isinstance(item, dict) and item.get("html_url", "").startswith("https://github.com/"):
            url = item["html_url"]
            break
    return {
        "time": event["created_at"],
        "user": actor,
        "action": action,
        "repo": repo["full_name"],
        "url": url,
    }


def save_state(state):
    temporary = DATA / "state.tmp"
    temporary.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    temporary.replace(DATA / "state.json")


def dashboard(results, state, now):
    rows = []
    end = now.date() - timedelta(days=1)
    window = {(end - timedelta(days=offset)).isoformat() for offset in range(14)}
    for repo, traffic, _, _ in results:
        counts = []
        uniques = []
        saved = state["daily"][str(repo["id"])]["days"]
        for metric in ("views", "clones"):
            days = [saved[date][metric] for date in window if date in saved and metric in saved[date]]
            total = sum(day["count"] for day in days)
            count = f"{total:,}" if days else "—"
            if days and len(days) != len(window):
                count += f" ({len(days)}/14 days)"
            snapshot = traffic.get(metric, {})
            snapshot_window = {day["timestamp"][:10] for day in snapshot.get(metric, [])}
            unique = snapshot["uniques"] if snapshot_window == window else None
            uniques.append(-1 if unique is None else unique)
            counts.extend(("—" if unique is None else f"{unique:,}", count))
        label = f'[{repo["name"]}]({repo["html_url"]})'
        rows.append((-uniques[0], -uniques[1], repo["name"].casefold(), f"| {label} | {' | '.join(counts)} |"))
    if not any(window.intersection(repo["days"]) for repo in state["daily"].values()):
        raise RuntimeError("No traffic data is available for this window. The dashboard was preserved.")

    lines = [
        "# Repository traffic",
        "",
        f"GitHub traffic for **{len(results)} public repositories**, including forks.",
        "",
        f"Last 14 completed days (UTC), **{min(window)} through {max(window)}**. "
        "Partial totals show how many days GitHub supplied. Unique counts are per repository "
        "and appear only when GitHub reports the same 14-day window.",
        "",
        "View totals include repeat visits. Full clones count operations, which can be repeated "
        "or automated. GitHub does not supply data to separate owner activity or automated traffic.",
        "",
        "| Repository | Unique visitors | Page views | Unique cloners | Full clones |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    lines.extend(row for _, _, _, row in sorted(rows))
    lines.extend((
        "",
        "These are repository totals. GitHub doesn't report which accounts viewed or cloned a repository.",
        "",
        "[GitHub traffic documentation](https://docs.github.com/en/rest/metrics/traffic)",
    ))
    (ROOT / "traffic.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def archive(state, results, now):
    retain_after = (now - timedelta(days=32)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for repo, traffic, events, _ in results:
        daily = state["daily"].setdefault(str(repo["id"]), {"name": repo["full_name"], "days": {}})
        daily["name"] = repo["full_name"]
        for metric, snapshot in traffic.items():
            for row in snapshot[metric]:
                fields = {"count": row["count"], "uniques": row["uniques"]}
                daily["days"].setdefault(row["timestamp"][:10], {})[metric] = fields
        for event in events:
            if event["id"] in state["interactions"] or event["created_at"] < retain_after:
                continue
            record = detect_event(event, repo)
            if record:
                state["interactions"][event["id"]] = record
                if record["time"] >= state["started_at"]:
                    state["pending"].append(event["id"])
    # Activity is public, but the combined activity log stays on this computer.
    history = sorted(state["interactions"].values(), key=lambda event: event["time"], reverse=True)
    lines = ["# GitHub interaction history", ""]
    lines.extend(
        f'- {event["time"]} · [@{event["user"]}](https://github.com/{event["user"]}) '
        f'{event["action"]} [{event["repo"]}]({event["url"]})'
        for event in history
    )
    (DATA / "interactions.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def notify(state):
    if not state["pending"]:
        return
    pending = [state["interactions"][event_id] for event_id in state["pending"]]
    pending.sort(key=lambda event: event["time"], reverse=True)
    summary = [
        f'@{event["user"]} {event["action"]} {event["repo"].split("/")[-1]}'
        for event in pending[:3]
    ]
    if len(pending) > 3:
        summary.append(f"{len(pending) - 3} more in the local interaction history")
    (DATA / "notification.json").write_text(
        json.dumps({"count": len(pending), "body": "\n".join(summary)}), encoding="utf-8"
    )
    command(
        "powershell.exe", "-NoProfile", "-NonInteractive", "-File",
        str(ROOT / "scripts" / "show_traffic_alert.ps1"), str(DATA / "notification.json"),
    )
    state["pending"].clear()
    save_state(state)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="Fetch and push from the dedicated watcher clone")
    args = parser.parse_args()
    DATA.mkdir(parents=True, exist_ok=True)
    if args.publish:
        if os.path.normcase(str(ROOT)) != os.path.normcase(str(DATA / "profile")):
            raise SystemExit("Publish mode must run from the dedicated watcher clone.")
        command("git", "pull", "--ff-only", "origin", "main")

    now = datetime.now(timezone.utc)
    state_file = DATA / "state.json"
    state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {
        "started_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "daily": {},
        "interactions": {},
        "pending": [],
    }
    repos = github(f"users/{OWNER}/repos?type=owner&per_page=100", paginate=True)
    # Never request or publish traffic from private repositories.
    public_repos = [repo for repo in repos if not repo["private"]]
    if not public_repos:
        raise RuntimeError("GitHub returned no public repositories.")
    with ThreadPoolExecutor(max_workers=8) as workers:
        results = list(workers.map(pull_repo, public_repos))
    for _, _, _, errors in results:
        for error in errors:
            print(error, flush=True)
    archive(state, results, now)
    save_state(state)
    dashboard(results, state, now)
    if args.publish:
        command("git", "add", "--", "traffic.md")
        if command("git", "diff", "--cached", "--name-only", quiet=True).strip():
            command("git", "-c", "user.name=GitHub Traffic Watcher", "-c",
                    "user.email=178175070+ASHMEET555@users.noreply.github.com",
                    "commit", "-m", "Refresh public repository traffic")
        command("git", "push", "origin", "main")
        notify(state)
    print(f"Fetched traffic for {len(public_repos)} public repositories.", flush=True)


if __name__ == "__main__":
    main()
