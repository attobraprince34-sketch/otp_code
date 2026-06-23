from django.contrib.auth.models import User
from .models import OTP
from django import forms

class OTPForm(forms.ModelForm):

    code = forms.CharField(
        max_length=6,
        label="entrez votre code otp",
        widget=forms.TextInput(attrs={
            "placeholder":"code otp",
            "class": "form-control border m-2 p-2 rounded-lg  focus:outline-none"
        })
    )

    class Meta:
        model = OTP
        fields=["code"]

class LoginForm(forms.ModelForm):
    username = forms.CharField(
        label="Nom",
        max_length=150,
        required=True,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Entrez votre nom d’utilisateur",
                "class": "form-control m-2 p-2 border rounded-lg  focus:outline-none"
            }
        )
    )

    email = forms.EmailField(
        label="email",
        required=True,
        widget=forms.EmailInput(
            attrs={
                "placeholder": "exemple@mail.com",
                "class": "form-control m-2 p-2 border rounded-lg  focus:outline-none"
            }
        )
    )

    password = forms.CharField(
        max_length=128,
        required=True,
        label="password",
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "********",
                "class": "form-control border m-2 p-2 rounded-lg  focus:outline-none"
            }
        )
    )

    class Meta:
        model = User
        fields = ["username", "email", "password"]