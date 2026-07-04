from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .forms import SignupForm, ListingForm
from .models import Listing, Interest, Profile


class MarketplaceLoginView(LoginView):
    template_name = 'marketplace/login.html'


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            community = form.community
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
            )
            Profile.objects.create(
                user=user,
                community=community,
                flat_number=form.cleaned_data['flat_number'],
                phone=form.cleaned_data.get('phone', ''),
            )
            login(request, user)
            messages.success(request, f"Welcome to {community.name} marketplace!")
            return redirect('listing_list')
    else:
        form = SignupForm()
    return render(request, 'marketplace/signup.html', {'form': form})


@login_required
def listing_list(request):
    profile = request.user.profile
    listings = Listing.objects.filter(community=profile.community, status='available')

    category = request.GET.get('category')
    if category:
        listings = listings.filter(category=category)

    return render(request, 'marketplace/listing_list.html', {
        'listings': listings,
        'category_filter': category,
    })


@login_required
def listing_detail(request, pk):
    profile = request.user.profile
    listing = get_object_or_404(Listing, pk=pk, community=profile.community)

    is_seller = listing.seller == profile
    has_expressed_interest = False
    if not is_seller:
        has_expressed_interest = Interest.objects.filter(listing=listing, buyer=profile).exists()

    interested_buyers = None
    if is_seller:
        interested_buyers = Interest.objects.filter(listing=listing).select_related('buyer__user')

    return render(request, 'marketplace/listing_detail.html', {
        'listing': listing,
        'is_seller': is_seller,
        'has_expressed_interest': has_expressed_interest,
        'interested_buyers': interested_buyers,
    })


@login_required
def express_interest(request, pk):
    profile = request.user.profile
    listing = get_object_or_404(Listing, pk=pk, community=profile.community)

    if listing.seller != profile and request.method == 'POST':
        Interest.objects.get_or_create(listing=listing, buyer=profile)
        messages.success(request, "Interest sent! The seller's flat number is now visible below.")

    return redirect('listing_detail', pk=pk)


@login_required
def listing_create(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.seller = profile
            listing.community = profile.community
            listing.save()
            messages.success(request, "Your listing is live!")
            return redirect('listing_detail', pk=listing.pk)
    else:
        form = ListingForm()
    return render(request, 'marketplace/listing_form.html', {'form': form})


@login_required
def my_listings(request):
    profile = request.user.profile
    listings = Listing.objects.filter(seller=profile)
    return render(request, 'marketplace/my_listings.html', {'listings': listings})


@login_required
def mark_sold(request, pk):
    profile = request.user.profile
    listing = get_object_or_404(Listing, pk=pk, seller=profile)
    if request.method == 'POST':
        listing.status = 'sold'
        listing.save()
        messages.success(request, "Marked as sold.")
    return redirect('my_listings')
