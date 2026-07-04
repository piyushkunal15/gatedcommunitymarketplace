from django.contrib.auth.views import LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path('', views.listing_list, name='listing_list'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.MarketplaceLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('listing/new/', views.listing_create, name='listing_create'),
    path('listing/<int:pk>/', views.listing_detail, name='listing_detail'),
    path('listing/<int:pk>/interest/', views.express_interest, name='express_interest'),
    path('listing/<int:pk>/mark-sold/', views.mark_sold, name='mark_sold'),
    path('my-listings/', views.my_listings, name='my_listings'),
]
