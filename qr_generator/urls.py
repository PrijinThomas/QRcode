# qr_generator/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.generate_qr_code, name='home'),
    path('download/', views.download_qr_code,name='download')
]