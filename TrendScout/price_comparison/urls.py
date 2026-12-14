import json
from django.conf import settings
from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.urls import path
from django.views.decorators.http import require_safe


@require_safe
def home(request):
    return HttpResponse((settings.ROOT / "index.html").read_bytes())


@require_safe
def catalog(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT item FROM demo ORDER BY id")
        return JsonResponse([json.loads(row[0]) for row in cursor], safe=False)


urlpatterns = [path("", home), path("api/catalog/", catalog)]
