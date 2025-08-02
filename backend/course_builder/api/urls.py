from django.urls import path
from .views import CourseGenerateAPIView, CourseDetailAPIView

# This file should be located at: backend/course_builder/api/urls.py

urlpatterns = [
    # Endpoint to start the course generation process
    path('courses/generate/', CourseGenerateAPIView.as_view(), name='generate-course'),
    
    # Endpoint to get the details of a generated course
    path('courses/<uuid:pk>/', CourseDetailAPIView.as_view(), name='course-detail'),
]