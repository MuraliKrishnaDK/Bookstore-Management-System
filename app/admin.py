
from django.contrib import admin
from .models import Book

# Register your models here.

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['ISBN', 'category', 'title', 'author', 'featured', 'topSeller', 'buying_price', 'selling_price']
    list_filter = ['category', 'featured', 'topSeller']
    search_fields = ['title', 'author', 'ISBN']
    pass