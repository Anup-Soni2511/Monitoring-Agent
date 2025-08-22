from django.urls import path
from .views import ingest_processes, latest_snapshot

urlpatterns = [
    path("ingest/", ingest_processes),
    path("latest/", latest_snapshot),
]
