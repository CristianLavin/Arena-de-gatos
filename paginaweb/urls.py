from django.urls import path
from paginaweb.views import app_info

urlpatterns = [
    path('', app_info, name='app_info'),
    
]
