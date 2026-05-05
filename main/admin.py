from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('name', 'author', 'publisher', 'publication_date', 'language', 'averageRating', 'created_at')
    list_filter = ('language', 'genres', 'publication_date', 'created_at')
    search_fields = ('name', 'author', 'publisher', 'description')
    list_per_page = 20
    date_hierarchy = 'created_at'

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__username', 'movie__name', 'comment')
    list_per_page = 20
    date_hierarchy = 'created_at'
