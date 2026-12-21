from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from tinymce.widgets import TinyMCE
from .models import Tweet


class TweetForm(forms.ModelForm):

    class Meta:
        model = Tweet
        fields = ['text', 'photo']

        widgets = {
            'text': TinyMCE(
                attrs={'cols': 80, 'rows': 20}
            ),
        }

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ('username','email','password1','password2')