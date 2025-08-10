from django.shortcuts import render, get_object_or_404, redirect
from .models import TradeRequest
from .utils import TradeManager
from django.contrib import messages
from django.contrib.auth.models import User
from accounts.models import Profile
from django.contrib.auth.decorators import login_required

# For SQLite - alternative approach
from django.db import models


@login_required
def trade_dashboard(request):
    users = User.objects.filter(is_superuser=False).exclude(id=request.user.id)

    # Get incoming trades
    incoming_trades = request.user.received_trades.filter(status='pending')

    # Get outgoing trades - order by created_at in descending order (newest first)
    outgoing_trades = request.user.sent_trades.filter(
        status='pending'
    ).order_by('-created_at')  # The minus sign means descending order

    return render(request, 'trading/dashboard.html', {
        'users': users,
        'incoming_trades': incoming_trades,
        'outgoing_trades': outgoing_trades,
    })

@login_required
def accept_trade(request, trade_id):
    trade = get_object_or_404(TradeRequest, id=trade_id, receiver=request.user)

    if trade.status != 'pending':
        messages.error(request, "Trade already processed.")
        return redirect('trade.dashboard')

    success = TradeManager().execute_trade(trade)

    if success:
        messages.success(request, "Trade accepted and Pokémon exchanged!")
    else:
        trade.status = 'rejected'
        trade.save()
        messages.error(request, "Trade failed. Pokémon may no longer be available.")

    return redirect('trade.dashboard')

@login_required
def reject_trade(request, trade_id):
    trade = get_object_or_404(TradeRequest, id=trade_id, receiver=request.user)
    trade.status = 'rejected'
    trade.save()
    return redirect('trade.dashboard')


@login_required
def send_trade_request(request, user_id):
    receiver = get_object_or_404(User, id=user_id)
    sender_pokemon = request.user.profile.pokemon or []
    receiver_pokemon = receiver.profile.pokemon or []

    if request.method == 'POST':
        offered_id = request.POST.get('offered')
        requested_id = request.POST.get('requested')

        if not offered_id or not requested_id:
            return render(request, 'trading/send.html', {
                'receiver': receiver,
                'sender_pokemon': sender_pokemon,
                'receiver_pokemon': receiver_pokemon,
                'error': 'Select at least one Pokémon from each side.'
            })

        # Find the Pokémon by ID
        offered = None
        for pokemon in sender_pokemon:
            if str(pokemon['id']) == str(offered_id):
                offered = pokemon
                break

        requested = None
        for pokemon in receiver_pokemon:
            if str(pokemon['id']) == str(requested_id):
                requested = pokemon
                break

        if not offered or not requested:
            return render(request, 'trading/send.html', {
                'receiver': receiver,
                'sender_pokemon': sender_pokemon,
                'receiver_pokemon': receiver_pokemon,
                'error': 'Selected Pokémon not found.'
            })

        # Create the trade with the single Pokémon objects
        TradeRequest.objects.create(
            sender=request.user,
            receiver=receiver,
            offered_pokemon=[offered],  # Make sure it's a list
            requested_pokemon=[requested],  # Make sure it's a list
            status='pending'
        )

        # Redirect to the trading dashboard
        return redirect('trade.dashboard')

    return render(request, 'trading/send.html', {
        'receiver': receiver,
        'sender_pokemon': sender_pokemon,
        'receiver_pokemon': receiver_pokemon,
    })