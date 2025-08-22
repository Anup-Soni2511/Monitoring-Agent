from django.db import models

class Snapshot(models.Model):
    hostname = models.CharField(max_length=255, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    total_procs = models.PositiveIntegerField(default=0)

class ProcessRow(models.Model):
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE, related_name="rows")
    pid = models.IntegerField()
    ppid = models.IntegerField(null=True)
    name = models.CharField(max_length=255)
    cpu_percent = models.FloatField(null=True)
    rss_bytes = models.BigIntegerField(null=True)
    mem_percent = models.FloatField(null=True)
    cmdline = models.TextField(blank=True)
