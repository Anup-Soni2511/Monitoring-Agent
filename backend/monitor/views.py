from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Snapshot, ProcessRow

@api_view(["POST"])
def ingest_processes(request):
    api_key = request.headers.get("X-API-Key")
    if api_key not in settings.AGENT_API_KEYS:
        return Response({"detail": "Invalid API key"}, status=401)

    payload = request.data
    processes = payload.get("processes", [])
    snapshot = Snapshot.objects.create(
        hostname=payload["hostname"],
        total_procs=len(processes),
        created_at=timezone.now()
    )
    rows = [
        ProcessRow(
            snapshot=snapshot,
            pid=p["pid"], ppid=p.get("ppid"), name=p["name"],
            cpu_percent=p.get("cpu_percent"),
            rss_bytes=p.get("rss_bytes"),
            mem_percent=p.get("mem_percent"),
            cmdline=p.get("cmdline", "")
        )
        for p in processes
    ]
    ProcessRow.objects.bulk_create(rows, batch_size=500)
    return Response({"snapshot_id": snapshot.id, "total": len(processes)})

@api_view(["GET"])
def latest_snapshot(request):
    hostname = request.query_params.get("hostname")
    snap = Snapshot.objects.filter(hostname=hostname).order_by("-created_at").first()
    if not snap:
        return Response({"detail": "no data"}, status=404)
    rows = list(snap.rows.values())
    return Response({"hostname": snap.hostname, "created_at": snap.created_at, "rows": rows})
