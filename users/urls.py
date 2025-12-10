from django.urls import path
from .views import auth_login, get_users, add_user

urlpatterns = [
    path("auth/", auth_login),       
    path("", get_users),             
    path("users/add/", add_user),    
]
