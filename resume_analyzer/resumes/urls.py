from django.urls import path
from django.contrib import admin
from django.urls import include, path
from .views import upload_resume,get_history

urlpatterns=[
    path('',upload_resume, name='upload'),
    path('upload/', upload_resume, name='upload'),
    path('history/', get_history),
    # path('', include('resumes.urls')),
    path('admin/', admin.site.urls),
]