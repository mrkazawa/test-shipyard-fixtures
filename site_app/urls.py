from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.urls import path

from contract import broken, greeting


def home(request):
    if broken():
        raise RuntimeError("greeting.txt starts with ERROR500")
    return HttpResponse(f"Django on Shipyard: {greeting()}")


def show_greeting(request):
    return HttpResponse(greeting())


def db(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT VERSION()")
        return JsonResponse({"ok": True, "version": cursor.fetchone()[0]})


urlpatterns = [path("", home), path("greeting", show_greeting), path("db", db)]
