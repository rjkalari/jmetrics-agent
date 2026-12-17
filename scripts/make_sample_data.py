"""Generate data/sample_issues.json: ~60 realistic tickets for a fake team.

Run: python scripts/make_sample_data.py
The seed is fixed, so the file is the same every time.
"""

import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

random.seed(42)
AS_OF = datetime(2026, 12, 18, 18, 0, tzinfo=timezone.utc)
PEOPLE = ["Asha", "Ravi", "Meera", "Karan", "Neha", None]
SPRINTS = ["Sprint 12", "Sprint 13", "Sprint 14"]
SUMMARIES = {
    "Story": ["Distributor order upload", "Retailer onboarding flow", "Beat plan export",
              "Scheme eligibility rules", "Van sales invoice PDF", "Outlet geo-tagging"],
    "Bug": ["Order sync fails offline", "Duplicate invoices on retry", "Wrong tax on schemes",
            "Login loop on Android 14", "Report totals off by one day"],
    "Task": ["Upgrade payment SDK", "Add API rate limiting", "Migrate cron to queue",
             "Set up error alerts"],
}


def iso(t: datetime) -> str:
    return t.isoformat(timespec="seconds")


def make_issue(n: int) -> dict:
    kind = random.choices(["Story", "Bug", "Task"], weights=[5, 3, 2])[0]
    created = AS_OF - timedelta(days=random.randint(1, 45), hours=random.randint(0, 23))
    assignee = random.choice(PEOPLE)
    t = created
    changelog = []
    final = random.choices(["To Do", "In Progress", "Blocked", "In Review", "Done"],
                           weights=[2, 3, 1, 2, 7])[0]
    path = {"To Do": [], "In Progress": ["In Progress"], "Blocked": ["In Progress", "Blocked"],
            "In Review": ["In Progress", "In Review"],
            "Done": ["In Progress", "In Review", "Done"]}[final]
    reopen = final == "Done" and random.random() < 0.15
    if reopen:
        path = ["In Progress", "In Review", "Done", "In Progress", "Done"]
    prev = "To Do"
    for status in path:
        t = min(t + timedelta(hours=random.randint(4, 96)), AS_OF - timedelta(minutes=5))
        changelog.append({"at": iso(t), "by": assignee or "Project Lead", "from": prev, "to": status})
        prev = status
    labels = []
    if final != "Done" and random.random() < 0.2:
        labels.append("at-risk")
    if final in ("In Progress", "To Do") and random.random() < 0.08:
        labels.append("blocked")
    return {
        "key": f"JM-{n}",
        "summary": random.choice(SUMMARIES[kind]),
        "type": kind,
        "status": final,
        "assignee": assignee,
        "story_points": random.choice([1, 2, 3, 5, 8]) if kind == "Story" else None,
        "sprint": random.choice(SPRINTS) if random.random() < 0.85 else None,
        "labels": labels,
        "created": iso(created),
        "resolved": iso(t) if final == "Done" else None,
        "changelog": changelog,
    }


if __name__ == "__main__":
    issues = [make_issue(n) for n in range(101, 161)]
    out = Path(__file__).resolve().parents[1] / "data" / "sample_issues.json"
    out.write_text(json.dumps(issues, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(issues)} tickets to {out}")
