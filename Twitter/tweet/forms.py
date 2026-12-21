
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
