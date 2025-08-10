from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='inventory.index'),
    #path('<int:id>/', views.show, name='cards.show'),
    path('assign/', views.assign_pokemon, name='assign_pokemon'),
    path('pokemon/<str:id>/', views.pokemon_details, name='pokemon_details'),
]