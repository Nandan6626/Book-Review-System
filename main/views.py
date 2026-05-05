from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from .models import *
from .forms import *
from django.db.models import Avg
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.contrib import messages

# Create your views here.
def home(request):
    query = request.GET.get("title")
    allMovies = None
    if query:
        allMovies = Movie.objects.filter(name__icontains=query)
    else:
        allMovies = Movie.objects.all() # select * from movie
    
    # Pagination
    paginator = Paginator(allMovies, 6)  # Show 6 books per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "movies": page_obj,
        "page_obj": page_obj,
    }

    return render(request, 'main/index.html', context)

# detail page
def detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    reviews = Review.objects.filter(movie=id).order_by('-id')

    average = reviews.aggregate(Avg("rating"))["rating__avg"]
    if average is None:
        average = 0
    average = round(average, 2)

    context = {
        "movie": movie,
        "reviews": reviews,
        "average": average,
    }
    return render(request, 'main/details.html', context)

# def main(request):
#     return render(request, 'base.html')

#add books to the database
def add_movies(request):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            submitted = False
            if request.method == "POST":
                form = MovieForm(request.POST, request.FILES)
                if form.is_valid():
                    movie = form.save()
                    messages.success(request, f'Book "{movie.name}" has been added successfully!')
                    return HttpResponseRedirect('/addmovies?submitted=True')
                else:
                    messages.error(request, 'Please correct the errors below.')
            else:
                form = MovieForm()
                if 'submitted' in request.GET:
                    submitted = True

            return render(request, 'main/addbooks.html', {"form": form, "controller": "Add Book", 'submitted': submitted})
        #if they are not admin
        else:
            messages.error(request, 'You do not have permission to add books.')
            return redirect("main:home")
    #if they are not logged in
    else:
        messages.error(request, 'Please log in to add books.')
        return redirect("accounts:login")

def edit_movies(request, id):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            movie = get_object_or_404(Movie, id=id)

            if request.method == "POST":
                form = MovieForm(request.POST, request.FILES, instance=movie)

                if form.is_valid():
                    movie = form.save()
                    messages.success(request, f'Book "{movie.name}" has been updated successfully!')
                    return redirect("main:detail", id=movie.id)
                else:
                    messages.error(request, 'Please correct the errors below.')
            else:
                form = MovieForm(instance=movie)
            
            return render(request, 'main/addbooks.html', {"form": form, "controller": "Edit Book"})
        #if they are not admin
        else:
            messages.error(request, 'You do not have permission to edit books.')
            return redirect("main:home")
    #if they are not logged in
    else:
        messages.error(request, 'Please log in to edit books.')
        return redirect("accounts:login")

#delete books
def delete_movies(request, id):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            #get the book
            movie = get_object_or_404(Movie, id=id)
            movie_name = movie.name
            #delete the book
            movie.delete()
            messages.success(request, f'Book "{movie_name}" has been deleted successfully!')
            return redirect("main:home")
         #if they are not admin
        else:
            messages.error(request, 'You do not have permission to delete books.')
            return redirect("main:home")
    #if they are not logged in
    else:
        messages.error(request, 'Please log in to delete books.')
        return redirect("accounts:login")

def add_review(request, id):
    if request.user.is_authenticated:
        movie = get_object_or_404(Movie, id=id)
        if request.method == "POST":
            form = ReviewForm(request.POST or None)
            if form.is_valid():
                data = form.save(commit=False)
                data.comment = request.POST["comment"]
                data.rating = float(request.POST["rating"])
                
                # Validate rating range
                if data.rating < 0 or data.rating > 10:
                    messages.error(request, 'Rating must be between 0 and 10.')
                    return render(request, 'main/details.html', {"form": form, "movie": movie})
                
                data.user = request.user
                data.movie = movie
                data.save()
                messages.success(request, 'Your review has been added successfully!')
                return redirect("main:detail", id=id)
            else:
                messages.error(request, 'Please correct the errors in your review.')
        else:
            form = ReviewForm()
        return render(request, 'main/details.html', {"form": form, "movie": movie})
    else:
        messages.error(request, 'Please log in to add a review.')
        return redirect("accounts:login")

def edit_review(request, book_id, review_id):
    if request.user.is_authenticated:
        movie = get_object_or_404(Movie, id=book_id)
        #review
        review = get_object_or_404(Review, movie=movie, id=review_id)

        #check if the review was done by the logged in user
        if request.user == review.user:
            #grant permission
            if request.method == "POST":
                form = ReviewForm(request.POST, instance=review)
                if form.is_valid():
                    data = form.save(commit=False)
                    data.rating = float(request.POST["rating"])
                    
                    if (data.rating > 10) or (data.rating < 0):
                        messages.error(request, "Out of range. Please select rating from 0 to 10.")
                        return render(request, 'main/editreview.html', {"form": form})
                    else:
                        data.save()
                        messages.success(request, 'Your review has been updated successfully!')
                        return redirect("main:detail", book_id)
                else:
                    messages.error(request, 'Please correct the errors in your review.')
            else:
                form = ReviewForm(instance=review)
            return render(request, 'main/editreview.html', {"form": form})
        else:
            messages.error(request, 'You can only edit your own reviews.')
            return redirect("main:detail", book_id)
    else:
        messages.error(request, 'Please log in to edit reviews.')
        return redirect("accounts:login")

#Delete review:
def delete_review(request, book_id, review_id):
    if request.user.is_authenticated:
        movie = get_object_or_404(Movie, id=book_id)
        #review
        review = get_object_or_404(Review, movie=movie, id=review_id)

        #check if the review was done by the logged in user
        if request.user == review.user:
            #grant permission to delete
            review.delete()
            messages.success(request, 'Your review has been deleted successfully!')
        else:
            messages.error(request, 'You can only delete your own reviews.')

        return redirect("main:detail", book_id)
    else:
        messages.error(request, 'Please log in to delete reviews.')
        return redirect("accounts:login")

