"""Shipyard fixture: a Streamlit dashboard. Streamlit draws the page in the
browser, so /greeting is a static file: /app/static/greeting.txt."""

import pandas as pd
import streamlit as st

from contract import greeting

st.title("Streamlit on Shipyard")
st.write(greeting())
st.line_chart(pd.DataFrame({"requests": [3, 5, 2, 8, 6]}))
