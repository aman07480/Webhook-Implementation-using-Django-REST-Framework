from django.db import models
from django.utils import timezone

class WebhookEvent(models.Model):
    event_name = models.CharField(max_length=100)
    payload = models.JSONField()
    received_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, default="pending")

    def __str__(self):
        return self.event_name
