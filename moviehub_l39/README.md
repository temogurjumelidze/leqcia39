# MovieHub — ლექცია 39

დავალება: „თქვენს საკუთარ პროექტს დაამატეთ: სტატიკური ფაილები (css),
მედიის ფოლდერი, პაგინაცია, ფილტრაცია და სორტინგი."

`adminnn`-ის (MVT, Class-Based Views + templates) ზუსტი სტილი, ფილმების
დომენში.

## რა შედის ამ ეტაპზე

- **Static ფაილები**: `static/css/style.css`, `STATICFILES_DIRS`
- **Media ფოლდერი**: `media/movie_posters/`, `MEDIA_URL`/`MEDIA_ROOT`,
  `MoviePoster` მოდელი
- **Pagination**: `MovieListView.paginate_by = 5`
- **Filtering**: `q` (სათაურით ძებნა), `genre`, `min_price`, `max_price`
- **Sorting**: `sort` პარამეტრი (`price_asc`, `price_desc`, `title_asc`,
  `title_desc`, `newest`)

ეს ყველაფერი `MovieListView.get_queryset()`-შია.

*(middleware და MovieLog ჯერ არ არის ამ ვერსიაში — ეს ლექცია 40-ის
დავალებაა, იხ. ცალკე ფაილი)*

## გაშვება

```bash
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`http://127.0.0.1:8000/movies/` — ფილმების სია.

გატესტილია: `manage.py check`, `makemigrations`, pagination (7 ფილმი →
5 გვერდზე), ფილტრი+სორტი ჟანრით/ფასით.
