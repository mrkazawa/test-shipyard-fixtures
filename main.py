"""Shipyard fixture: a Gradio app (an AI demo's usual front), mounted on
FastAPI at /ui and started by Railpack as `uvicorn main:app` (it sees FastAPI)."""

import os

import gradio as gr
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse

from contract import broken, crash_if_asked, greeting

crash_if_asked()
api = FastAPI()


@api.middleware("http")
async def fail_when_asked(request: Request, call_next):
    if request.url.path == "/" and broken():
        return PlainTextResponse("greeting.txt starts with ERROR500", status_code=500)
    return await call_next(request)


@api.get("/", response_class=PlainTextResponse)
def home():
    return f"Gradio on Shipyard: {greeting()} (the demo is at /ui)"


@api.get("/greeting", response_class=PlainTextResponse)
def show_greeting():
    return greeting()


def reverse(text: str) -> str:
    return text[::-1]


demo = gr.Interface(fn=reverse, inputs="text", outputs="text", title="Reverse a sentence")
app = gr.mount_gradio_app(api, demo, path="/ui")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
