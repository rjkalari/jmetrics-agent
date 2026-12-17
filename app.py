"""Day 7: the live demo.  Run locally: streamlit run app.py

Build: a "Run report" button that shows build_report() as metric cards,
and a text box that sends a question to agent.ask() and shows the answer.
Deploy: share.streamlit.io -> New app -> this repo -> app.py.
Put ANTHROPIC_API_KEY and JMETRICS_MODEL=claude-haiku-5-5 in the app's Secrets.
"""

import streamlit as st

st.title("Jmetrics: ask your Jira anything")
st.info("Coming on Day 7.")
