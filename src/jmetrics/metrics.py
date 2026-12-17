"""Delivery metrics, ported from the n8n "Jmetrics" flow.

Each function takes the list of ticket dicts described in data.py.
`reopened_tickets` is already ported as a worked example. The rest are
yours: read the docstring, run `pytest`, and make the matching test pass.

Plan: Day 2 throughput + blocked_and_at_risk, Day 3 lead_time +
sprint_velocity, Day 4 workload + bug_summary.
"""

from datetime import datetime, timedelta

from jmetrics.data import is_done, parse_time


# --- Worked example (ported from "Code: Identify Reopened Ticket") ---------

def reopened_tickets(issues: list[dict]) -> list[dict]:
    """Tickets that reached Done and were later moved out of Done.

    Returns one dict per reopened ticket:
        {"key", "assignee", "reopened_by", "hours_done_to_reopen"}
    Only the first reopen of each ticket counts.
    """
    results = []
    for issue in issues:
        done_at = None
        for change in issue["changelog"]:
            if change["to"] == "Done":
                done_at = parse_time(change["at"])
            elif done_at is not None and change["from"] == "Done":
                reopened_at = parse_time(change["at"])
                hours = (reopened_at - done_at).total_seconds() / 3600
                results.append({
                    "key": issue["key"],
                    "assignee": issue["assignee"] or "Unassigned",
                    "reopened_by": change["by"],
                    "hours_done_to_reopen": round(hours, 1),
                })
                break  # first reopen only
    return results


# --- Day 2 ------------------------------------------------------------------

def throughput(issues: list[dict], as_of: datetime) -> dict:
    """How many tickets were resolved this week vs last week.

    "This week" = resolved in the 7 days up to and including `as_of`.
    "Last week" = resolved in the 7 days before that.
    Ignore tickets with no `resolved` time.

    Returns {"this_week": int, "last_week": int, "change_pct": float | None}
    change_pct = (this_week - last_week) / last_week * 100, rounded to 1 decimal,
    or None when last_week is 0.
    """
    raise NotImplementedError("Day 2")


def blocked_and_at_risk(issues: list[dict]) -> dict:
    """Open tickets that need attention.

    Only look at tickets that are not Done.
    blocked = status is "Blocked" OR the labels include "blocked"
    at_risk = the labels include "at-risk"

    Returns {"blocked": [keys], "at_risk": [keys]} with keys in input order.
    """
    raise NotImplementedError("Day 2")


# --- Day 3 ------------------------------------------------------------------

def lead_time(issues: list[dict]) -> dict:
    """Days from created to resolved, for resolved tickets only.

    Returns {"average_days": float | None, "by_ticket": {key: days}}
    Round every number to 1 decimal. average_days is None if nothing is resolved.
    Hint: (resolved - created).total_seconds() / 86400
    """
    raise NotImplementedError("Day 3")


def sprint_velocity(issues: list[dict]) -> dict:
    """Story points completed (status Done) per sprint.

    Skip tickets with no sprint. Treat missing story_points as 0.
    Returns {sprint_name: points}, sorted by sprint name.
    """
    raise NotImplementedError("Day 3")


# --- Day 4 ------------------------------------------------------------------

def workload(issues: list[dict]) -> dict:
    """Open (not Done) tickets per person.

    Use "Unassigned" when assignee is None.
    Returns {person: count}, highest count first (ties: name A to Z).
    Hint: collections.Counter
    """
    raise NotImplementedError("Day 4")


def bug_summary(issues: list[dict], as_of: datetime) -> dict:
    """Bug health. Only tickets with type "Bug".

    open                = bugs not Done
    created_last_7_days = bugs created in the 7 days up to `as_of`
    closed_last_7_days  = bugs resolved in the 7 days up to `as_of`

    Returns {"open": int, "created_last_7_days": int, "closed_last_7_days": int}
    """
    raise NotImplementedError("Day 4")


def _in_window(when: datetime, start: datetime, end: datetime) -> bool:
    """True if start < when <= end. Handy for throughput and bug_summary."""
    return start < when <= end


WEEK = timedelta(days=7)
