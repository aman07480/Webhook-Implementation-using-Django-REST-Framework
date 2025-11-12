import requests
from rest_framework.views import APIView
from rest_framework.response import Response

class WebhookSender(APIView):
    def post(self, request):
        url = request.data.get("url")
        payload = {
            "event_name": "user_registered",
            "payload": {"username": "aman", "email": "aman@example.com"}
        }

        response = requests.post(url, json=payload)
        return Response({
            "status_code": response.status_code,
            "response": response.json() if response.text else "No response"
        })
