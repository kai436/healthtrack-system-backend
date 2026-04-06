from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import HealthRecordViewSet

router = DefaultRouter()
router.register(r'records', HealthRecordViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]