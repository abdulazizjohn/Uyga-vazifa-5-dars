from django.urls import path

from .views import BookListCreateAPIView, BookRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('books/', BookListCreateAPIView.as_view(), name='books'),
    path('books/<int:book_id>/', BookRetrieveUpdateDestroyAPIView.as_view(), name='book-detail'),
]