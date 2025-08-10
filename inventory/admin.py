import requests
from django.contrib import admin
from .models import Inventory, PokemonCard
from django import forms
from django.utils.safestring import mark_safe
import json
from accounts.models import Profile

class PokemonCardForm(forms.ModelForm):
    class Meta:
        model = PokemonCard
        fields = '__all__'

    class Media:
        js = ('js/fetch_pokemon.js',)

class PokemonCardAdmin(admin.ModelAdmin):
    form = PokemonCardForm
    readonly_fields = ('formatted_json',)

    fields = ('id', 'name', 'types', 'rarity', 'image', 'formatted_json')
    actions = ['remove_from_all_inventories', 'add_to_all_inventories']

    def formatted_json(self, obj):
        if not obj:
            return ""

        data = {
            "name": obj.name,
            "id": obj.id,
            "types": obj.types or [],
            "rarity": obj.rarity,
            "image": obj.image,
            "description": "No description available.",
            "price": "N/A",
        }

        flat_json = json.dumps(data, separators=(',', ': '))

        return mark_safe(f'<pre style="white-space: pre-wrap;">{flat_json}</pre>')


    formatted_json.short_description = "Copyable JSON"

    def remove_from_all_inventories(self, request, queryset):
        """Admin action to remove selected PokemonCards from all user inventories"""
        card_ids = queryset.values_list('id', flat=True)

        profiles = Profile.objects.all()

        for profile in profiles:
            old_pokemon = profile.pokemon or []

            new_pokemon = [card for card in old_pokemon if card.get('id') not in card_ids]
            if len(new_pokemon) != len(old_pokemon):
                profile.pokemon = new_pokemon
                profile.save()

        self.message_user(request, f"Removed selected cards from all user inventories.")

    remove_from_all_inventories.short_description = "Remove selected cards from all user inventories"

    def add_to_all_inventories(self, request, queryset):
        """Admin action to add selected PokemonCards to all user inventories"""
        cards_to_add = []
        for card in queryset:
            cards_to_add.append({
                "name": card.name,
                "id": card.id,
                "types": card.types or [],
                "rarity": card.rarity,
                "image": card.image,
                "description": "No description available.",
                "price": "N/A",
            })

        profiles = Profile.objects.all()

        for profile in profiles:
            existing_ids = {poke['id'] for poke in (profile.pokemon or [])}

            new_pokemon = profile.pokemon or []
            for card_data in cards_to_add:
                if card_data['id'] not in existing_ids:
                    new_pokemon.append(card_data)
            profile.pokemon = new_pokemon
            profile.save()

        self.message_user(request, f"Added selected cards to all user inventories.")

    add_to_all_inventories.short_description = "Add selected cards to all user inventories"

admin.site.register(PokemonCard, PokemonCardAdmin)