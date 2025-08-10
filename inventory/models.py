from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class PokemonCard(models.Model):
   id = models.CharField(max_length=20, primary_key=True)  # Make sure the ID is a string
   name = models.CharField(max_length=100)
   types = models.JSONField()  # Or whatever fields you have for types
   rarity = models.CharField(max_length=50)
   image = models.URLField()
   # Add other fields as needed


   def __str__(self):
       return self.name

class Inventory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inventory_items')
    pokemon_id = models.CharField(max_length=100)
    pokemon_name = models.CharField(max_length=100)
    image = models.URLField(blank=True, null=True)
    rarity = models.CharField(max_length=50, default='Unknown')
    types = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.pokemon_name} owned by {self.user.username}"

# class InventoryItem(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inventory_items')
#     card = models.ForeignKey(PokemonCard, on_delete=models.CASCADE)
#     owned_at = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return f"{self.user.username} owns {self.card.name}"
