"""Day 5 and Day 6: Claude on top of the metrics.

Day 5 - summarise(): one API call.
    1. pip install -r requirements.txt, then sign in: `ant auth login`
       (or put ANTHROPIC_API_KEY in .env).
    2. Build the report with report.build_report(load_issues()).
    3. Send it to Claude with a system prompt like "You are a delivery lead.
       Write a 5-line status update for a client: wins, risks, asks."
    4. Print the text of the reply.

Day 6 - ask(): an agent with tools.
    Wrap each metric in a function decorated with @beta_tool (docstring =
    what Claude sees), then call client.beta.messages.tool_runner(...).
    Claude decides which metrics to fetch for questions like
    "Who is overloaded?" or "Why did throughput drop?".
    Pattern: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

Model: set JMETRICS_MODEL in .env. Default is claude-opus-5-5; use
claude-haiku-5-5 for the public demo to keep costs tiny.
"""

import os

from dotenv import load_dotenv

load_dotenv()
MODEL = os.getenv("JMETRICS_MODEL", "claude-opus-5-5")


def summarise() -> str:
    raise NotImplementedError("Day 5")


def ask(question: str) -> str:
    raise NotImplementedError("Day 6")


if __name__ == "__main__":
    print(summarise())
