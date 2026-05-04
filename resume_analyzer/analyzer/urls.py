from django.urls import path,include

urlpatterns = [
    path('', include('resumes.urls')),
    path('accounts/', include('accounts.urls')),
]