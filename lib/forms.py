from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from lib.models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")