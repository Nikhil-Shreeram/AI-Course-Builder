from django.contrib import admin
from django.urls import path, include

# This file should be located at: backend/core/urls.py

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line includes the URLs from the file you just created
    path('api/v1/', include('course_builder.api.urls')),
]
