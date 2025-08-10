from django.contrib import admin
from .models import MarketplaceListing

class MarketplaceListingAdmin(admin.ModelAdmin):
    ist_display = ('pokemon_name', 'user', 'price', 'is_sold')
    search_fields = ('pokemon_name', 'user__username')
    list_filter = ('is_sold',)
    ordering = ('user',)

admin.site.register(MarketplaceListing, MarketplaceListingAdmin)
