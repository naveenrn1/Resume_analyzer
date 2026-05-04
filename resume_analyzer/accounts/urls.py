from django.urls import path
from .views import signup_view, login_view, dashboard, logout_view

urlpatterns=[
    path('signup/', signup_view, name='siginup'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', login_view, name='logout'),
]