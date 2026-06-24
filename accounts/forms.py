from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class EmailSignupForm(UserCreationForm):
    full_name = forms.CharField(
        label="Full Name",
        required=True,
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter your full name",
            "autocomplete": "name",
        })
    )
    email = forms.EmailField(
        label="Email Address", 
        required=True,
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter your email address",
            "autocomplete": "email",
        })
    )

    class Meta:
        model = User
        fields = ("full_name", "email")

    def __init__(self, *args, **kwargs):
        super(EmailSignupForm, self).__init__(*args, **kwargs)
        
        # Labels set karna
        self.fields['password1'].label = "New Password"
        self.fields['password2'].label = "Confirm Password"

        # Copy/Paste rokne ke liye attributes add karna
        # password1 (New Password) par bhi rok diya hy
        self.fields['password1'].widget.attrs.update({
            'onpaste': 'return false;',
            'oncopy': 'return false;',
            'autocomplete': 'new-password'
        })
        
        # password2 (Confirm Password) par bhi rok diya hy
        self.fields['password2'].widget.attrs.update({
            'onpaste': 'return false;',
            'oncopy': 'return false;',
            'autocomplete': 'new-password'
        })

    def save(self, commit=True):
        user = super().save(commit=False)
        full_name = self.cleaned_data["full_name"].strip()
        name_parts = full_name.split(maxsplit=1)
        user.username = self.cleaned_data["email"]
        user.email = self.cleaned_data["email"]
        user.first_name = name_parts[0]
        user.last_name = name_parts[1] if len(name_parts) > 1 else ""
        if commit:
            user.save()
        return user
