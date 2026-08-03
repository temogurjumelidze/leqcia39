from django.urls import path
from .views import *

urlpatterns = [
    path('', MovieListView.as_view(), name="movie-list"),
    path('<int:pk>/', MovieDetailView.as_view(), name="movie-details"),
    path('add/', AddMovieView.as_view(), name='add-movie'),
    path('contact/', contact_view, name='contact'),
    path('update/<int:pk>/', AdminUpdateMovieView.as_view(), name="admin_update_movie"),
]
