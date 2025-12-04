from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import UserProfile


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    full_name = forms.CharField(max_length=100, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'full_name', 'password1', 'password2']


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['full_name', 'college', 'branch', 'year_of_study']


class ChatForm(forms.Form):
    question = forms.CharField(
        label='Ask a question on Electrical Machines',
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'e.g., Explain the torque-speed characteristics of a DC shunt motor.',
        })
    )
