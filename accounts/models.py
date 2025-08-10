from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    pokemon = models.JSONField(null=True, blank=True)  # Store Pokémon data as JSON
    pokecoins = models.IntegerField(default = 0)
    has_assigned_pokemon = models.BooleanField(default=False)
    def __str__(self):
        return self.user.username