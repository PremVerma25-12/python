from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import Phoneviewset

router = DefaultRouter()
router.register(r'phones', Phoneviewset, basename='phone')

urlpatterns = [
    path('', include(router.urls)),
]
