from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Movie(models.Model):
    # fields for the book table (using Movie model name for compatibility)
    name = models.CharField(max_length=300)
    author = models.CharField(max_length=300)
    imdb = models.CharField(max_length=20, blank=True, null=True)  # This is actually ISBN for books
    publisher = models.CharField(max_length=200, blank=True, null=True)
    publication_date = models.DateField(blank=True, null=True)
    language = models.CharField(max_length=50, default='English')
    pages = models.PositiveIntegerField(blank=True, null=True)
    averageRating = models.FloatField(default=0)
    genres = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='book_covers/', null=True, blank=True)
    pdf_file = models.FileField(upload_to='book_pdfs/', null=True, blank=True)
    description = models.TextField(max_length=2000, null=True, blank=True)
    amazon_link = models.URLField(blank=True, null=True)
    audiobook_link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.name

    def __unicode__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)  # Using movie for compatibility
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField(max_length=100000)
    rating = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.movie.name}"

    class Meta:
        ordering = ['-created_at']
