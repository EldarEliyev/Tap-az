from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("tap_az/", include("tap_az.urls")),
    path("api/", include("tap_az.api_urls")),
    path("api/auth/", include("rest_framework.urls")),  # <- bu sətri əlavə et
]

if settings.DEBUG:  
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
