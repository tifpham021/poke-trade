from django.contrib.sites import requests
from django.shortcuts import render
import requests
def index(request):
    pokemon_cards = []
    url = "https://api.pokemontcg.io/v2/cards?supertype=Pokémon&pageSize=50"

    while url:  # This loop will continue as long as there is a next page (pagination).
        pokemon_cards = []
        url = "https://api.pokemontcg.io/v2/cards?supertype=Pokémon&pageSize=70"
        green_limit = 5  # Set the maximum number of Grass types you want to include
        green_count = 0  # Counter for Grass type cards

        while url:  # This loop will continue as long as there is a next page (pagination).
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()
                cards = data.get('data', [])
                for card in cards:
                    # Check if the card is a Grass type
                    if 'Grass' in [type_.capitalize() for type_ in card['types']]:
                        if green_count < green_limit:
                            green_count += 1
                        else:
                            continue  # Skip this card if we've already added the maximum green cards

                    # Add the card to the list
                    image = card['images']['large']
                    name = card['name']
                    pokemon_cards.append({'name': name, 'image': image})

                # Try to get the next page URL from the 'meta' field or equivalent
                next_page_url = data.get('meta', {}).get('next', None)
                url = next_page_url  # Set the next page URL if available
            else:
                break  # Exit the loop if the request fails or is not successful.

    return render(request, 'home/index.html', {'pokemon_data': pokemon_cards})

