"""
Web views for the accounts app.
Login uses email + password via the custom EmailBackend.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import UserRegistrationForm, UserProfileForm
from .services import UserService


# ─── Register ─────────────────────────────────────────────────────────────────

def register_view(request):
    """Handle new user registration."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            # form.save() already hashes the password via UserCreationForm
            user = form.save()
            # Log the user in right away
            login(request, user, backend='apps.accounts.backends.EmailBackend')
            messages.success(request, f"Welcome, {user.first_name or user.username}! Account created.")
            return redirect('dashboard')
        else:
            # Surface the first form error as a message
            for field, errs in form.errors.items():
                for err in errs:
                    messages.error(request, f"{field}: {err}" if field != '__all__' else err)
    else:
        form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


# ─── Login ────────────────────────────────────────────────────────────────────

def login_view(request):
    """Handle login with email + password."""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        email    = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        if not email or not password:
            messages.error(request, "Please enter both email and password.")
            return render(request, 'accounts/login.html')

        # authenticate() will use EmailBackend (set in settings.AUTHENTICATION_BACKENDS)
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', '/dashboard/')
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            return redirect(next_url)
        else:
            messages.error(request, "No account found with that email and password. Please try again.")

    return render(request, 'accounts/login.html')


# ─── Logout ───────────────────────────────────────────────────────────────────

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


# ─── Profile ──────────────────────────────────────────────────────────────────

@login_required
def profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserProfileForm(instance=request.user)

    stats = UserService.get_user_stats(request.user)
    return render(request, 'accounts/profile.html', {'form': form, 'stats': stats})