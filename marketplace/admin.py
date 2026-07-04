from django.contrib import admin
from .models import Community, Profile, Listing, Interest


@admin.register(Community)
class CommunityAdmin(admin.ModelAdmin):
    list_display = ('name', 'invite_code')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'community', 'flat_number', 'phone')
    list_filter = ('community',)


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'seller', 'community', 'price', 'category', 'status', 'created_at')
    list_filter = ('community', 'category', 'status')
    search_fields = ('title', 'description')


@admin.register(Interest)
class InterestAdmin(admin.ModelAdmin):
    list_display = ('listing', 'buyer', 'created_at')
