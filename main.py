"""Shipyard fixture: FastAPI, started by Railpack with uvicorn (main:app)."""

from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

from contract import broken, crash_if_asked, greeting
from db import database_version

crash_if_asked()
app = FastAPI()


@app.get("/", response_class=PlainTextResponse)
def home():
    if broken():
        raise RuntimeError("greeting.txt starts with ERROR500")
    return f"FastAPI on Shipyard: {greeting()}"


@app.get("/greeting", response_class=PlainTextResponse)
def show_greeting():
    return greeting()


@app.get("/db")
def db():
    return {"ok": True, "version": database_version()}
