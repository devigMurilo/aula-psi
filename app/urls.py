from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='forms.html'),
    path('adicionar_cliente/', views.adicionar_cliente, name='adicionar_cliente'),
]