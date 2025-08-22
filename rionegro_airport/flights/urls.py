from django.urls import path
from . import views

urlpatterns = [
    path('', views.flight_list, name='flight_list'),
    path('registrar/', views.flight_create, name='flight_create'),
    path('estadisticas/', views.flight_stats, name='flight_stats'),
]
