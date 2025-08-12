from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.views import LoginView, LogoutView

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    # Simple HTML response for now
    return HttpResponse(f'''
    <h2>Register</h2>
    <form method="post">
        <input type="hidden" name="csrfmiddlewaretoken" value="{request.META.get('CSRF_COOKIE')}">
        <p>Username: <input type="text" name="username" required></p>
        <p>Password: <input type="password" name="password1" required></p>
        <p>Confirm Password: <input type="password" name="password2" required></p>
        <button type="submit">Register</button>
    </form>
    <a href="/accounts/login/">Already have an account? Login</a>
    ''')

@login_required
def user_profile(request):
    return HttpResponse(f'<h1>Welcome, {request.user.username}!</h1><a href="/accounts/logout/">Logout</a>')

@login_required
def edit_profile(request):
    return HttpResponse('<h1>Edit Profile</h1><a href="/accounts/profile/">Back to Profile</a>')

class CustomLoginView(LoginView):
    def get(self, request, *args, **kwargs):
        return HttpResponse(f'''
        <h2>Login</h2>
        <form method="post" action="/accounts/login/">
            <input type="hidden" name="csrfmiddlewaretoken" value="{request.META.get('CSRF_COOKIE')}">
            <p>Username: <input type="text" name="username" required></p>
            <p>Password: <input type="password" name="password" required></p>
            <button type="submit">Login</button>
        </form>
        <a href="/accounts/register/">Don't have an account? Register</a>
        ''')

class CustomLogoutView(LogoutView):
    next_page = '/'
