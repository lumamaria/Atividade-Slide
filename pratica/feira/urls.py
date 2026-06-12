from django.urls import path
from . import views

urlpatterns = [
    path('', views.sobre_nos, name='sobre'),
    path('produtos/', views.produtos, name='produtos'),
]
