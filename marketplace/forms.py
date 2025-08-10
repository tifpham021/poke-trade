from django import forms


class SellPokemonForm(forms.Form):
    pokemon_id = forms.CharField(widget=forms.HiddenInput())
    pokemon_name = forms.CharField(widget=forms.HiddenInput())
    image = forms.CharField(widget=forms.HiddenInput())
    price = forms.IntegerField(min_value=1, label="Set your price (PokéCoins)")
