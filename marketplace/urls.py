# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('sell/<str:pokemon_id>/', views.sell_pokemon, name='sell_pokemon'),
    path('listings/', views.listings, name='marketplace.listings'),
    path('unlist/<int:listing_id>/', views.unlist_pokemon, name='marketplace.unlist'),
    path('buy/<int:listing_id>/', views.buy_listing, name='marketplace.buy'),

]
