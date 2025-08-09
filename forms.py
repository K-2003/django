from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

class SignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'fullname', 'email')

class LoginForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ('email', 'password')