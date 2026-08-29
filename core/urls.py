import os
from django.urls import path
from django.http import JsonResponse

def health_check(request):
    return JsonResponse({"status": "OK"})

def home(request):
    db_host = os.environ.get('DB_HOST', 'No database connected')
    return JsonResponse({
        "message": "Hello from Django on AWS Fargate!", 
        "db_host": db_host
    })

urlpatterns = [
    path('health', health_check),
    path('', home),
]