# reviews/urls.py

from django.urls import path
from .views import *

urlpatterns = [
    path('', BookListView.as_view(), name='book-list'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('book/<int:pk>/review/add/', ReviewCreateView.as_view(), name='review-add'),
    path('review/<int:pk>/edit/', ReviewUpdateView.as_view(), name='review-edit'),
    path('review/<int:pk>/delete/', ReviewDeleteView.as_view(), name='review-delete'),
    path('signup/', signup_view, name='signup'),
]
