"""Shipyard fixture: a Plotly Dash dashboard, served by gunicorn (app:server)."""

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html
from flask import abort, request

from contract import broken, crash_if_asked, greeting

crash_if_asked()
app = Dash(__name__)
server = app.server
frame = pd.DataFrame({"day": [1, 2, 3, 4, 5], "requests": [3, 5, 2, 8, 6]})
app.layout = html.Div([html.H1("Dash on Shipyard"), html.P(greeting()), dcc.Graph(figure=px.line(frame, x="day", y="requests"))])


@server.before_request
def fail_when_asked():
    if request.path == "/" and broken():
        abort(500)


@server.get("/greeting")
def show_greeting():
    return greeting()
