import random
import requests

API_KEY = '18a20802-bf05-4e93-a4b6-b25e168fa9a7'
BASE_URL = 'https://api.pokemontcg.io/v2/cards'

def get_random_pokemon_card(rarity=None):
    params = {}
    if rarity:
        params['rarity'] = rarity  # Filter by rarity if specified

    response = requests.get(BASE_URL, params=params, headers={'X-Api-Key': API_KEY})

    if response.status_code == 200:
        data = response.json()
        cards = data['data']

        if not cards:
            return None

        card = random.choice(cards)
        return {
            'name': card['name'],
            'id': card['id'],
            'types': card.get('types', []),
            'rarity': card.get('rarity', 'Unknown'),
            'image': card['images']['large'],
        }
    else:
        print("Failed to fetch cards. Status code:", response.status_code)
        return None

def get_batch_of_cards(rarity=None, page_size=100):
    params = {'pageSize': page_size}
    if rarity:
        params['rarity'] = rarity

    response = requests.get(BASE_URL, params=params, headers={'X-Api-Key': API_KEY})
    if response.status_code == 200:
        return response.json()['data']
    return []