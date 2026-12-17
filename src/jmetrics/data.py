"""Loading tickets.

Every ticket is a plain Python dict, shaped like a simplified Jira issue:

    {
        "key": "JM-12",
        "summary": "Checkout page times out",
        "type": "Bug",                     # Story, Bug or Task
        "status": "In Progress",           # To Do, In Progress, Blocked, In Review, Done
        "assignee": "Asha",                # or None when unassigned
        "story_points": 3,                 # or None
        "sprint": "Sprint 14",             # or None
        "labels": ["at-risk"],
        "created": "2026-11-20T09:00:00+00:00",
        "resolved": None,                  # ISO date-time once Done
        "changelog": [                     # status changes, oldest first
            {"at": "2026-11-21T10:00:00+00:00", "by": "Asha",
             "from": "To Do", "to": "In Progress"},
        ],
    }
"""

import json
from datetime import datetime
from pathlib import Path

SAMPLE_FILE = Path(__file__).resolve().parents[2] / "data" / "sample_issues.json"


def load_issues(path: Path = SAMPLE_FILE) -> list[dict]:
    """Read tickets from a JSON file (the sample data by default)."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def parse_time(value: str) -> datetime:
    """Turn an ISO date-time string like '2026-11-20T09:00:00+00:00' into a datetime."""
    return datetime.fromisoformat(value)


def is_done(issue: dict) -> bool:
    return issue["status"] == "Done"
