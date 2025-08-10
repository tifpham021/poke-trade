# views.py in the marketplace app
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .models import MarketplaceListing
from .forms import SellPokemonForm
from django.contrib import messages
from django.shortcuts import get_object_or_404

@login_required
def buy_listing(request, listing_id):
    listing = get_object_or_404(MarketplaceListing, id=listing_id, is_sold=False)

    if listing.user == request.user:
        messages.error(request, "You can't buy your own Pokémon.")
        return redirect('marketplace.listings')

    buyer = request.user
    seller = listing.user

    if buyer.profile.pokecoins < listing.price:
        messages.error(request, "Not enough PokéCoins.")
        return redirect('marketplace.listings')

    # Transfer Pokémon
    buyer.profile.pokemon.append({
        'id': listing.pokemon_id,
        'name': listing.pokemon_name,
        'image': listing.image,
        'types': listing.types,
        'rarity': listing.rarity
    })

    buyer.profile.pokecoins -= listing.price
    seller.profile.pokecoins += listing.price

    buyer.profile.save()
    seller.profile.save()

    listing.is_sold = True
    listing.save()

    messages.success(request, f"You bought {listing.pokemon_name} for {listing.price} PokéCoins!")
    return redirect('marketplace.listings')



@login_required
def sell_pokemon(request, pokemon_id):
    profile = request.user.profile
    pokemon = next((card for card in profile.pokemon if card['id'] == pokemon_id), None)

    if not pokemon:
        return redirect('inventory.index')  # Redirect if Pokémon not found in user's inventory

    # Check if the Pokémon is already listed
    existing_listing = MarketplaceListing.objects.filter(pokemon_id=pokemon_id, user=request.user, is_sold=False).first()

    if existing_listing:
        # Remove from marketplace if already listed
        existing_listing.delete()
        profile.pokemon.append(pokemon)  # Optionally return Pokémon to inventory
        profile.save()
    else:
        # Add to marketplace
        # price = 100  # Set default price or use a form to set the price
        price = request.POST.get('price')
        try:
            price = int(price)
        except (ValueError, TypeError):
            price = 100  # fallback to 100 if somehow bad input

        MarketplaceListing.objects.create(
            user=request.user,
            pokemon_id=pokemon['id'],
            pokemon_name=pokemon['name'],
            image=pokemon['image'],
            types=pokemon.get('types', []),
            rarity=pokemon.get('rarity', 'Unknown'),
            price=price
        )
        # Optionally remove from inventory
        profile.pokemon = [card for card in profile.pokemon if card['id'] != pokemon_id]
        profile.save()

    return redirect('inventory.index')

def listings(request):
    # Get all active marketplace listings
    listings = MarketplaceListing.objects.filter(is_sold=False)
    return render(request, 'marketplace/listings.html', {'listings': listings})


def unlist_pokemon(request, listing_id):
    listing = MarketplaceListing.objects.filter(id=listing_id, user=request.user, is_sold=False).first()

    if listing:
        profile = request.user.profile
        # Restore Pokémon to inventory
        profile.pokemon.append({
            'id': listing.pokemon_id,
            'name': listing.pokemon_name,
            'image': listing.image
        })
        profile.save()
        listing.delete()

    return redirect('marketplace.listings')
