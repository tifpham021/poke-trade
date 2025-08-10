from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .utils import get_batch_of_cards
from accounts.models import Profile
import requests
import random

RARITY_COIN_VALUES = {
    'Common': 10,
    'Uncommon': 20,
    'Rare': 50,
    'Rare Holo': 70,
    'Rare Holo EX': 100,
    'Rare Ultra': 120,
    'Rare Secret': 150,
}
@login_required
def index(request):
    search_query = request.GET.get('search', '').lower()

    assigned_cards = request.user.profile.pokemon or []

    # Filter if a search query is present
    if search_query:
        filtered_cards = [
            card for card in assigned_cards
            if search_query in card['name'].lower()
        ]
    else:
        filtered_cards = assigned_cards

    template_data = {
        'title': 'Inventory',
        'inventory': filtered_cards
    }
    return render(request, 'inventory/index.html', {'template_data': template_data})

'''
def index(request):
    search_query = request.GET.get('search', '').lower()
    assigned_cards = request.session.get('assigned_pokemon_cards', [])

    # Filter if a search query is present
    if search_query:
        filtered_cards = [
            card for card in assigned_cards
            if search_query in card['name'].lower()
        ]
    else:
        filtered_cards = assigned_cards

    template_data = {
        'title': 'Inventory',
        'inventory': filtered_cards
    }
    return render(request, 'inventory/index.html', {'template_data': template_data})

'''


@login_required
def assign_pokemon(request):
    seen_ids = set()

    def get_unique_cards(rarity, count):
        batch = get_batch_of_cards(rarity)
        unique_cards = []

        while len(unique_cards) < count and batch:
            card = random.choice(batch)
            if card['id'] not in seen_ids:
                unique_cards.append({
                    'name': card['name'],
                    'id': card['id'],
                    'types': card.get('types', []),
                    'rarity': card.get('rarity', 'unknown'),
                    'image': card['images']['large'],
                    "description": card.get("flavorText", "No description available."),
                    "price": card.get("tcgplayer", {}).get("prices", {}).get("normal", {}).get("market", "N/A"),
                })
                seen_ids.add(card['id'])
        return unique_cards

    # Get unique cards by rarity
    common_cards = get_unique_cards('Common', 4)
    uncommon_cards = get_unique_cards('Uncommon', 3)
    rare_cards = get_unique_cards('Rare', 3)

    all_cards = common_cards + uncommon_cards + rare_cards

    if len(all_cards) == 10:
        # Calculate total PokéCoins based on assigned cards
        total_value = 0
        for card in all_cards:
            rarity = card.get('rarity', 'Common')
            total_value += RARITY_COIN_VALUES.get(rarity, 10)

        # Save to the user's profile
        profile = request.user.profile
        profile.pokemon = all_cards
        profile.pokecoins = total_value
        profile.has_assigned_pokemon = True
        profile.save()

        return redirect('inventory.index')
    else:
        return render(request, 'inventory/index.html', {
            'error': 'Could not fetch 10 unique Pokémon cards. Please try again.'
        })


def pokemon_details(request, id):
    api_url = f"https://api.pokemontcg.io/v2/cards/{id}"

    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            card_data = response.json()
            card = card_data['data']
            context = {
                'card': card,
            }
            return render(request, 'inventory/pokemon_details.html', context)
        else:
            return render(request, 'inventory/pokemon_details.html', {'error': 'Card not found.'})
    except Exception as e:
        return render(request, 'inventory/pokemon_details.html', {'error': f'Something went wrong: {str(e)}'})
