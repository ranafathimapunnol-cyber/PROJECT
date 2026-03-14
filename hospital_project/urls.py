from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse


def home(request):
    return HttpResponse("Hospital Project Running ✅")


urlpatterns = [
    path('admin/', admin.site.urls),   # ✅ ADD THIS
    path('', home),
    path('doctors/', include('doctors.urls')),
    path('__debug__/', include('debug_toolbar.urls')),
]
