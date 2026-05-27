from django import forms
from .models import Product, Profile, Review

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'price',
            'image',
            'description',
            'stock',
            'is_available',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500'
            }),
            'category': forms.Select(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500',
                'rows': 5
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500'
            }),
            'is_available': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 accent-pink-500'
            }),
        }
        
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'phone',
            'address',
            'profile_image',
        ]

        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500'
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500',
                'rows': 4
            }),
            'profile_image': forms.ClearableFileInput(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white'
            }),
        }
        
        
class ReviewForm(forms.ModelForm):

    class Meta:
        model = Review

        fields = [
            'rating',
            'comment'
        ]

        widgets = {

           'rating': forms.Select(attrs={
                'style': 'background:white;color:black;',
                'class': 'w-full px-5 py-4 rounded-2xl border border-white/10 outline-none'
            }),

            'comment': forms.Textarea(attrs={
                'class': 'w-full px-5 py-4 rounded-2xl bg-black/40 border border-white/10 text-white outline-none focus:border-pink-500',
                'rows': 4,
                'placeholder': 'Write your review...'
            }),

        }