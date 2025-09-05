# reviews/admin.py

from django.contrib import admin
from .models import Book, Review, Category

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author')
    list_filter = ('author', 'categories')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'rating')
    list_filter = ('rating',)

admin.site.register(Category)
