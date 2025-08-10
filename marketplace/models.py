from django.db import models
from django.contrib.auth.models import User

class MarketplaceListing(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    pokemon_id = models.CharField(max_length=100)
    pokemon_name = models.CharField(max_length=100)
    image = models.URLField()
    types = models.JSONField(default=list)
    rarity = models.CharField(max_length=50, default='Unknown')
    price = models.PositiveIntegerField()
    is_sold = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pokemon_name} by {self.user.username} for {self.price} coins"
