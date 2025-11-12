from rest_framework import serializers
from .models import WebhookEvent

class WebhookSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebhookEvent
        fields = "__all__"
