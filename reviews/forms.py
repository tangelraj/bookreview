# reviews/forms.py

from django import forms
from .models import Review

class SearchForm(forms.Form):
    query = forms.CharField(label='Search Book', max_length=100)

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
