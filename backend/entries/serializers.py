from rest_framework import serializers
from .models import Category, Entry


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "parent"]


class EntryListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Entry
        fields = ["id", "title", "slug", "category", "address", "phone", "logo"]


class EntryDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Entry
        fields = "__all__"


class EntryCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Entry
        exclude = ["created_by", "is_published", "created_at", "updated_at"]

    def create(self, validated_data):
        request = self.context["request"]
        validated_data["created_by"] = request.user
        return super().create(validated_data)
