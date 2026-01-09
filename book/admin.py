from django.contrib import admin
from .models import Book, Review

#admin.site.register(Book)
admin.site.register(Review)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user')  # 例：title がある場合
    list_filter = ('user',)


# Register your models here.
