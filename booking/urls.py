from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.UserRegistrationView.as_view(), name='signup'),
    path('login/', views.user_login_view, name='login'),
    path('movies/', views.MovieListView.as_view(), name='movie-list'),
    path('movies/<int:movie_id>/shows/', views.ShowListView.as_view(), name='show-list'),
    path('shows/<int:show_id>/book/', views.BookingCreateView.as_view(), name='book-seat'),
    path('bookings/<int:pk>/cancel/', views.BookingCancelView.as_view(), name='cancel-booking'),
    path('my-bookings/', views.UserBookingsListView.as_view(), name='my-bookings'),
]