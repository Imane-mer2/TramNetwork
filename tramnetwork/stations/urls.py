from django.urls import path
from . import views

app_name = 'stations'

urlpatterns = [
    path('', views.index, name='index'),
    path('stations/', views.liste_stations, name='liste'),
    path('stations/<int:pk>/', views.detail_station, name='detail'),
    path('lignes/', views.liste_lignes, name='lignes'),
]
