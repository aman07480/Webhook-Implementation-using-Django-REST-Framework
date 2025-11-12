from django.urls import path
from .views import WebhookReceiver, WebhookSender

urlpatterns = [
    path("receive-webhook/", WebhookReceiver.as_view(), name="webhook-receiver"),
    path("send-webhook/", WebhookSender.as_view(), name="webhook-sender"),
]
