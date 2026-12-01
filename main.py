"""Shipyard fixture: Flask, started by Railpack with gunicorn (main:app)."""

from flask import Flask

from contract import broken, crash_if_asked, greeting
from db import database_version

crash_if_asked()
app = Flask(__name__)


@app.get("/")
def home():
    if broken():
        raise RuntimeError("greeting.txt starts with ERROR500")
    return f"Flask on Shipyard: {greeting()}"


@app.get("/greeting")
def show_greeting():
    return greeting()


@app.get("/db")
def db():
    return {"ok": True, "version": database_version()}
