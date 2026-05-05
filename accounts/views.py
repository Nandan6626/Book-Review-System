from django.shortcuts import render, redirect
from .forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from main.models import Movie, Review

# Create your views here.
# Registration
def register(request):
    if request.user.is_authenticated:
        return redirect("main:home")
    else:
        if request.method == "POST":
            form_class = RegistrationForm
            form = RegistrationForm(request.POST or None)
            # Check if the is valid
            if form.is_valid():
                user = form.save()

                # get the raw password
                raw_password = form.cleaned_data.get('password1')

                # authenticate the user
                user = authenticate(username=user.username, password=raw_password)

                # login the user
                login(request, user)

                return redirect("main:home")
        else:
            form_class = RegistrationForm
            form = RegistrationForm()
        return render(request, "accounts/register.html", {"form": form})


# login
def login_user(request):
    if request.user.is_authenticated:
        return redirect("main:home")
    else:
        if request.method == "POST":
            username = request.POST['username']
            password = request.POST['password']

            # check the credentials
            user = authenticate(username=username, password=password)

            if user is not None:
                if user.is_active:
                    login(request, user)
                    return redirect("main:home")
                else:
                    return render(request, 'accounts/login.html', {"error": "Your account has been disabled."})
            else:
                return render(request, 'accounts/login.html', {"error": "Invalid Username or Password. Try Again."})
        return render(request, 'accounts/login.html')


def logout_user(request):
    if request.user.is_authenticated:
        logout(request)
        print("Logged out successfully.")
        return redirect("accounts:login")
    else:
        return redirect("accounts:login")

@login_required
def profile_view(request):
    try:
        # Get user's reviews
        user_reviews = Review.objects.filter(user=request.user).order_by('-created_at')
        
        # Show recent movies
        all_movies = Movie.objects.all().order_by('-created_at')[:10]
        
        # Calculate user stats
        total_reviews = user_reviews.count()
        total_movies = Movie.objects.count()
        recent_activity = user_reviews[:5]  # Last 5 reviews
        
        context = {
            'user_reviews': user_reviews,
            'all_movies': all_movies,
            'total_reviews': total_reviews,
            'total_movies': total_movies,
            'recent_activity': recent_activity,
        }
        return render(request, 'accounts/profile.html', context)
    except Exception as e:
        # Fallback context if there's an error
        context = {
            'user_reviews': [],
            'all_movies': [],
            'total_reviews': 0,
            'total_movies': 0,
            'recent_activity': [],
            'error': str(e)
        }
        return render(request, 'accounts/profile.html', context)
