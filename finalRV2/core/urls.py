from django.urls import path
from django.contrib.auth import views as auth_views

from . import views 

urlpatterns = [
    path('', views.index, name='index'),
    path('chat/', views.chat, name='chat'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='core/login.html'
        ),
        name='login'
    ),
    path('logout/', views.logout_view, name='logout'),  # ✅ use custom view
]
