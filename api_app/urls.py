from django.urls import path
from . import views

urlpatterns = [
    path('', views.consultar_api, name='consultar_api'),
]