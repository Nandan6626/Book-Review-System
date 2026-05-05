from django import forms
from django.forms import ModelForm
from .models import *


#create a Book Form:-
class MovieForm(ModelForm):
    class Meta:
        model = Movie
        fields = ('name', 'author', 'imdb', 'publisher', 'publication_date', 'language', 'pages', 'image', 'pdf_file', 'genres', 'amazon_link', 'audiobook_link', 'description')
        labels = {
            'name': '',
            'author': '',
            'imdb': '',
            'publisher': '',
            'publication_date': '',
            'language': '',
            'pages': '',
            'genres': '',
            'image': '',
            'pdf_file': '',
            'description': '',
            'amazon_link': '',
            'audiobook_link': ''
        }
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Please Enter the Book Title Here'}),
            'author': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Please Enter the Author Name Here'}),
            'imdb': forms.TextInput(attrs={'class':'form-control', 'placeholder':'ISBN Number (e.g., 978-0-7475-3269-9)'}),
            'publisher': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Publisher Name'}),
            'publication_date': forms.DateInput(attrs={'class':'form-control', 'type': 'date', 'placeholder':'Publication Date'}),
            'language': forms.Select(attrs={'class':'form-control'}, choices=[
                ('English', 'English'),
                ('Spanish', 'Spanish'),
                ('French', 'French'),
                ('German', 'German'),
                ('Italian', 'Italian'),
                ('Portuguese', 'Portuguese'),
                ('Russian', 'Russian'),
                ('Chinese', 'Chinese'),
                ('Japanese', 'Japanese'),
                ('Korean', 'Korean'),
                ('Arabic', 'Arabic'),
                ('Hindi', 'Hindi'),
                ('Other', 'Other')
            ]),
            'pages': forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Number of Pages', 'min': '1'}),
            'genres': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Please Enter the Book Genre Here (e.g., Fiction, Mystery, Science Fiction)'}),
            'amazon_link': forms.URLInput(attrs={'class':'form-control', 'placeholder':'Please Enter the Amazon Link Here'}),
            'audiobook_link': forms.URLInput(attrs={'class':'form-control', 'placeholder':'Please Enter the Audiobook Link Here'}),
            'pdf_file': forms.ClearableFileInput(attrs={'class':'form-control', 'placeholder':'Please Upload the Book PDF Here'}),
            'image': forms.ClearableFileInput(attrs={'class':'form-control', 'placeholder':'Please Upload the Book Cover Here'}),
            'description': forms.Textarea(attrs={'class':'form-control', 'placeholder':'Please Input the Book Description Here', 'rows': 4}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = {"comment", "rating"}

        labels = {
            'comment': '',
            'rating': '',
        }

        widgets = {
            'comment': forms.Textarea(attrs={'class':'form-control', 'placeholder': 'Comment', 'rows': 3}),
            'rating': forms.NumberInput(attrs={'class':'form-control', 'placeholder': 'Rating (0-10)', 'min': '0', 'max': '10', 'step': '0.1'})
        }
