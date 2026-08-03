from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie
from .forms import MovieForm, ContactForm
from django.http import HttpResponseForbidden, HttpResponseNotAllowed
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q


# ------------------------------------------------------------------------------------------------
# ლექცია 39 - pagination + filter (q, genre, min_price, max_price) + sort
class MovieListView(ListView):
    model = Movie
    template_name = "movies/movie_list.html"
    context_object_name = 'movies'
    paginate_by = 5

    def get_queryset(self):
        queryset = super().get_queryset()

        query = self.request.GET.get("q")
        genre = self.request.GET.get("genre")
        min_price = self.request.GET.get("min_price")
        max_price = self.request.GET.get("max_price")
        sort = self.request.GET.get('sort')

        if query:
            queryset = queryset.filter(Q(title__icontains=query))
        if genre:
            queryset = queryset.filter(genre__name=genre)
        if min_price:
            queryset = queryset.filter(rental_price__gte=min_price)
        if max_price:
            queryset = queryset.filter(rental_price__lte=max_price)

        sort_options = {
            'price_asc': 'rental_price',
            'price_desc': '-rental_price',
            'title_asc': 'title',
            'title_desc': '-title',
            'newest': '-id',
        }

        if sort in sort_options:
            queryset = queryset.order_by(sort_options[sort])
        else:
            queryset = queryset.order_by('title')
        return queryset


# ------------------------------------------------------------------------------------------------
class MovieDetailView(DetailView):
    model = Movie
    template_name = "movies/movie_detail.html"
    context_object_name = 'movie'


# ------------------------------------------------------------------------------------------------
class AddMovieView(LoginRequiredMixin, CreateView):
    model = Movie
    form_class = MovieForm
    template_name = 'create/add_movie.html'
    success_url = reverse_lazy('movie-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


# ------------------------------------------------------------------------------------------------
def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return redirect('movie-list')
    else:
        form = ContactForm()
    return render(request, 'create/contact.html', {'form': form})


# ------------------------------------------------------------------------------------------------
class AdminUpdateMovieView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Movie
    form_class = MovieForm
    template_name = 'create/admin-update.html'
    context_object_name = "movie"

    def post(self, request, *args, **kwargs):
        method = request.POST.get('_method', "").upper()
        if method != "PUT":
            return HttpResponseNotAllowed(['PUT'])
        return super().post(request, *args, **kwargs)

    def test_func(self):
        return self.request.user.is_superuser

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            return HttpResponseForbidden("Only Admin can change the movie")
        return super().handle_no_permission()

    def get_success_url(self):
        return reverse_lazy('movie-details', kwargs={'pk': self.object.pk})
