from django.contrib import admin
from .models import Author, Book, Article


@admin.register(Author)
class AdminAuthor(admin.ModelAdmin):
    list_display = ['name', 'email']
    search_fields = ['name', 'email']


@admin.register(Book)
class AdminBook(admin.ModelAdmin):
    list_display = ['title', 'author', 'pulished_date']
    search_fields = ['title', 'author']


@admin.register(Article)
class AdminArticle(admin.ModelAdmin):
    list_display = ['title', 'author']
    search_fields = ['title', 'author']

