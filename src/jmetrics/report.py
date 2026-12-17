"""Print every metric for the sample data.  Run: python -m jmetrics.report"""

import json
from datetime import datetime, timezone

from jmetrics import metrics
from jmetrics.data import load_issues

AS_OF = datetime(2026, 12, 18, 18, 0, tzinfo=timezone.utc)  # sample data's "today"


def build_report(issues: list[dict], as_of: datetime = AS_OF) -> dict:
    report = {"tickets": len(issues)}
    steps = {
        "reopened": lambda: metrics.reopened_tickets(issues),
        "throughput": lambda: metrics.throughput(issues, as_of),
        "blocked_and_at_risk": lambda: metrics.blocked_and_at_risk(issues),
        "lead_time_avg_days": lambda: metrics.lead_time(issues)["average_days"],
        "sprint_velocity": lambda: metrics.sprint_velocity(issues),
        "workload": lambda: metrics.workload(issues),
        "bugs": lambda: metrics.bug_summary(issues, as_of),
    }
    for name, step in steps.items():
        try:
            report[name] = step()
        except NotImplementedError as todo:
            report[name] = f"TODO ({todo})"
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(load_issues()), indent=2))
