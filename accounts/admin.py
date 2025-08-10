import requests
from django.contrib import admin
from .models import Profile
from .models import User

class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'pokecoins', 'has_assigned_pokemon')
    search_fields = ('user__username',)

    # Show pokemon field as editable text area
    readonly_fields = ()
    fields = ('user', 'pokecoins', 'pokemon', 'has_assigned_pokemon')

    def save_model(self, request, obj, form, change):
        # Optional: You can do extra validation here
        super().save_model(request, obj, form, change)

admin.site.register(Profile, ProfileAdmin)
