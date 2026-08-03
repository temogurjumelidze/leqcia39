from django.contrib import admin
from .models import Genre, Movie, MoviePoster

admin.site.register(Genre)
admin.site.register(MoviePoster)


@admin.action(description="Mark selected movies as unavailable")
def mark_unavailable(modeladmin, request, queryset):
    queryset.update(is_available=False)


@admin.action(description="Mark selected movies as available")
def mark_available(modeladmin, request, queryset):
    queryset.update(is_available=True)


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "rental_price", "is_available")
    list_filter = ("is_available", "genre")
    search_fields = ("title",)
    ordering = ("-rental_price",)
    list_editable = ("rental_price", "is_available")
    actions = [mark_unavailable, mark_available]


admin.site.site_header = "MovieHub Admin"
admin.site.site_title = "MovieHub"
admin.site.index_title = "Welcome to MovieHub administration"
