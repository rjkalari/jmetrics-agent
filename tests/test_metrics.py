"""Each test describes exactly what a metric should return.
Run all: pytest      Run one: pytest -k throughput
"""

from datetime import datetime, timezone

from jmetrics import metrics

AS_OF = datetime(2026, 12, 18, 12, 0, tzinfo=timezone.utc)


def ticket(key, status="To Do", *, type="Story", assignee="Asha", points=None,
           sprint=None, labels=(), created="2026-12-01T09:00:00+00:00",
           resolved=None, changelog=()):
    return {"key": key, "summary": key, "type": type, "status": status,
            "assignee": assignee, "story_points": points, "sprint": sprint,
            "labels": list(labels), "created": created, "resolved": resolved,
            "changelog": list(changelog)}


def move(at, frm, to, by="Asha"):
    return {"at": at, "by": by, "from": frm, "to": to}


# --- Worked example: passes from Day 1 ---------------------------------------

def test_reopened_tickets():
    issues = [
        ticket("A", "In Progress", changelog=[
            move("2026-12-01T10:00:00+00:00", "To Do", "Done"),
            move("2026-12-02T16:00:00+00:00", "Done", "In Progress", by="Ravi"),
        ]),
        ticket("B", "Done", changelog=[move("2026-12-01T10:00:00+00:00", "To Do", "Done")]),
    ]
    assert metrics.reopened_tickets(issues) == [
        {"key": "A", "assignee": "Asha", "reopened_by": "Ravi", "hours_done_to_reopen": 30.0}
    ]


# --- Day 2 --------------------------------------------------------------------

def test_throughput():
    issues = [
        ticket("A", "Done", resolved="2026-12-17T10:00:00+00:00"),  # this week
        ticket("B", "Done", resolved="2026-12-12T10:00:00+00:00"),  # this week
        ticket("C", "Done", resolved="2026-12-11T13:00:00+00:00"),  # this week (edge)
        ticket("D", "Done", resolved="2026-12-08T10:00:00+00:00"),  # last week
        ticket("E", "Done", resolved="2026-12-01T10:00:00+00:00"),  # too old
        ticket("F", "In Progress"),
    ]
    assert metrics.throughput(issues, AS_OF) == {"this_week": 3, "last_week": 1, "change_pct": 200.0}


def test_throughput_no_last_week():
    issues = [ticket("A", "Done", resolved="2026-12-17T10:00:00+00:00")]
    assert metrics.throughput(issues, AS_OF)["change_pct"] is None


def test_blocked_and_at_risk():
    issues = [
        ticket("A", "Blocked"),
        ticket("B", "In Progress", labels=["blocked"]),
        ticket("C", "In Progress", labels=["at-risk"]),
        ticket("D", "Done", labels=["at-risk", "blocked"]),  # done: ignore
        ticket("E", "To Do"),
    ]
    assert metrics.blocked_and_at_risk(issues) == {"blocked": ["A", "B"], "at_risk": ["C"]}


# --- Day 3 --------------------------------------------------------------------

def test_lead_time():
    issues = [
        ticket("A", "Done", created="2026-12-01T00:00:00+00:00", resolved="2026-12-03T12:00:00+00:00"),
        ticket("B", "Done", created="2026-12-01T00:00:00+00:00", resolved="2026-12-02T00:00:00+00:00"),
        ticket("C", "In Progress"),
    ]
    assert metrics.lead_time(issues) == {"average_days": 1.8, "by_ticket": {"A": 2.5, "B": 1.0}}


def test_lead_time_nothing_resolved():
    assert metrics.lead_time([ticket("A")]) == {"average_days": None, "by_ticket": {}}


def test_sprint_velocity():
    issues = [
        ticket("A", "Done", points=5, sprint="Sprint 2"),
        ticket("B", "Done", points=3, sprint="Sprint 1"),
        ticket("C", "Done", points=None, sprint="Sprint 1"),
        ticket("D", "In Progress", points=8, sprint="Sprint 2"),  # not done
        ticket("E", "Done", points=2, sprint=None),               # no sprint
        ticket("F", "Done", points=2, sprint="Sprint 2"),
    ]
    result = metrics.sprint_velocity(issues)
    assert result == {"Sprint 1": 3, "Sprint 2": 7}
    assert list(result) == ["Sprint 1", "Sprint 2"]


# --- Day 4 --------------------------------------------------------------------

def test_workload():
    issues = [
        ticket("A", assignee="Ravi"), ticket("B", assignee="Asha"),
        ticket("C", assignee="Ravi"), ticket("D", assignee=None),
        ticket("E", assignee="Asha"), ticket("F", "Done", assignee="Meera"),
    ]
    result = metrics.workload(issues)
    assert result == {"Asha": 2, "Ravi": 2, "Unassigned": 1}
    assert list(result) == ["Asha", "Ravi", "Unassigned"]


def test_bug_summary():
    issues = [
        ticket("A", "In Progress", type="Bug", created="2026-12-15T10:00:00+00:00"),
        ticket("B", "Done", type="Bug", created="2026-12-01T10:00:00+00:00",
               resolved="2026-12-16T10:00:00+00:00"),
        ticket("C", "To Do", type="Bug", created="2026-12-02T10:00:00+00:00"),
        ticket("D", "In Progress", type="Story", created="2026-12-15T10:00:00+00:00"),
    ]
    assert metrics.bug_summary(issues, AS_OF) == {
        "open": 2, "created_last_7_days": 1, "closed_last_7_days": 1}
