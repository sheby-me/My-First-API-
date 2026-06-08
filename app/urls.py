from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'Program', ProgramViewSet, basename='program')
router.register(r'Student', StudentViewSet, basename='student')
router.register(r'Fee', FeeViewSet, basename='fee')

urlpatterns = [
    path('', include(router.urls))
]
