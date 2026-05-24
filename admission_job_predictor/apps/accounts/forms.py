"""Forms for user registration and profile management."""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()


class UserRegistrationForm(UserCreationForm):
    """
    Registration form.
    UserCreationForm handles password hashing — do NOT call set_password manually.
    """

    email      = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    last_name  = forms.CharField(max_length=50, required=True)
    region     = forms.CharField(max_length=100, required=False)
    field_of_interest = forms.CharField(max_length=100, required=False)
    role       = forms.ChoiceField(choices=User.ROLE_CHOICES, required=True)

    class Meta:
        model  = User
        fields = (
            'username', 'email', 'first_name', 'last_name',
            'role', 'region', 'field_of_interest',
            'password1', 'password2',
        )

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def clean_username(self):
        username = self.cleaned_data.get('username', '').strip()
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("That username is already taken.")
        return username

    def save(self, commit=True):
        # UserCreationForm.save() already calls set_password — no need to do it again
        user = super().save(commit=False)
        user.email = self.cleaned_data['email'].strip().lower()
        if commit:
            user.save()
        return user


class UserProfileForm(forms.ModelForm):
    """Form for updating user profile (no password fields)."""

    class Meta:
        model  = User
        fields = (
            'first_name', 'last_name', 'phone',
            'region', 'field_of_interest', 'bio', 'avatar',
        )
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }