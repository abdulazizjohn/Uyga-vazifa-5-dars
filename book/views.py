from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .models import Book
from .serializers import BookSerializer, BookAdminSerializer

class BookListCreateAPIView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    def get_queryset(self):
        return Book.objects.all()
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
            return BookAdminSerializer
        else:
            return BookSerializer
    
class BookRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    lookup_url_kwarg = 'book_id'
    lookup_url = 'book_id'
    
    def get_object(self):
        book = self.queryset.get(pk=self.kwargs['book_id'])
        return book
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
            return BookAdminSerializer
        else:
            return BookSerializer
    