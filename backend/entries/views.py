from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions

from .models import Entry, Category
from .serializers import (
    CategorySerializer,
    EntryCreateSerializer,
    EntryDetailSerializer,
    EntryListSerializer,
)


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.filter(parent=None).prefetch_related("children")
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class EntryListView(generics.ListAPIView):
    queryset = Entry.objects.filter(is_published=True).select_related("category")
    serializer_class = EntryListSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["category__slug"]
    search_fields = ["title", "description", "address"]
    ordering_fields = ["created_at", "title"]


class EntryDetailView(generics.RetrieveAPIView):
    queryset = Entry.objects.filter(is_published=True).select_related("category", "created_by")
    serializer_class = EntryDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"


class EntryCreateView(generics.CreateAPIView):
    serializer_class = EntryCreateSerializer
    permission_classes = [permissions.IsAuthenticated]
