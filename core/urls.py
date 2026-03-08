from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('skills', SkillViewSet)
router.register('letters', RecommendationLetterViewSet)

urlpatterns = [
    path('students/', StudentListCreateAPIView.as_view()),
    path('requests/<int:id>/', RecommendationRequestDetailAPIView.as_view()),
    path('', include(router.urls)),
]