from django import forms 
from django.contrib.auth.forms import AuthenticationForm
from .models import Commentaire
from django.contrib.auth.models import User

class CommentForm(forms.ModelForm):
    class Meta:
        model = Commentaire
        fields = ['message']


