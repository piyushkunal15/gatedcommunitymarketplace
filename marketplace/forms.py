from django import forms
from django.contrib.auth.models import User
from .models import Community, Listing

TEXT_ATTRS = {'class': 'form-control'}


class SignupForm(forms.Form):
    invite_code = forms.CharField(label='Community invite code', widget=forms.TextInput(attrs=TEXT_ATTRS))
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs=TEXT_ATTRS))
    first_name = forms.CharField(max_length=100, label='Full name', widget=forms.TextInput(attrs=TEXT_ATTRS))
    flat_number = forms.CharField(max_length=20, label='Flat / unit number', widget=forms.TextInput(attrs=TEXT_ATTRS))
    phone = forms.CharField(max_length=20, required=False, widget=forms.TextInput(attrs=TEXT_ATTRS))
    password = forms.CharField(widget=forms.PasswordInput(attrs=TEXT_ATTRS))
    password_confirm = forms.CharField(label='Confirm password', widget=forms.PasswordInput(attrs=TEXT_ATTRS))

    def clean_invite_code(self):
        code = self.cleaned_data['invite_code'].strip()
        try:
            self.community = Community.objects.get(invite_code=code)
        except Community.DoesNotExist:
            raise forms.ValidationError("That invite code doesn't match any community.")
        return code

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("That username is already taken.")
        return username

    def clean(self):
        cleaned = super().clean()
        pw = cleaned.get('password')
        pw2 = cleaned.get('password_confirm')
        if pw and pw2 and pw != pw2:
            raise forms.ValidationError("Passwords don't match.")
        return cleaned


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['title', 'description', 'price', 'category', 'image']
        widgets = {
            'title': forms.TextInput(attrs=TEXT_ATTRS),
            'description': forms.Textarea(attrs={**TEXT_ATTRS, 'rows': 4}),
            'price': forms.NumberInput(attrs=TEXT_ATTRS),
            'category': forms.Select(attrs=TEXT_ATTRS),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
