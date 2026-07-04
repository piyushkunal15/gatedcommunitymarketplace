from django.contrib.auth.models import User
from django.db import models


class Community(models.Model):
    name = models.CharField(max_length=120)
    invite_code = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    community = models.ForeignKey(Community, on_delete=models.CASCADE, related_name='profiles')
    flat_number = models.CharField(max_length=20)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.community.name})"


CATEGORY_CHOICES = [
    ('furniture', 'Furniture'),
    ('electronics', 'Electronics'),
    ('kids', 'Kids & Baby'),
    ('books', 'Books'),
    ('appliances', 'Appliances'),
    ('vehicles', 'Vehicles'),
    ('other', 'Other'),
]

STATUS_CHOICES = [
    ('available', 'Available'),
    ('sold', 'Sold'),
]


class Listing(models.Model):
    seller = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='listings')
    community = models.ForeignKey(Community, on_delete=models.CASCADE, related_name='listings')
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    image = models.ImageField(upload_to='listings/', blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='available')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Interest(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='interests')
    buyer = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='interests_shown')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('listing', 'buyer')

    def __str__(self):
        return f"{self.buyer} interested in {self.listing}"
