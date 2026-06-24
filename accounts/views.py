from django.shortcuts import render, redirect
from .forms import EmailSignupForm # Naya form import kiya
from django.contrib.auth import login
from django.utils.http import url_has_allowed_host_and_scheme

def signup_view(request):
    next_url = request.POST.get('next') or request.GET.get('next')
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = ''

    if request.user.is_authenticated:
        return redirect(next_url or 'dashboard')

    if request.method == 'POST':
        form = EmailSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(next_url or 'dashboard')
    else:
        form = EmailSignupForm()
    return render(request, 'accounts/signup.html', {'form': form, 'next': next_url})


