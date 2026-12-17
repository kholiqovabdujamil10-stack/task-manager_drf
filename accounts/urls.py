from django.urls import path
from .views import *

urlpatterns = [
    path('register-api-view', register_api_view),
    path('login-api-view', login_api_view),
    path('api-logout-user', api_logout_user),
  
]