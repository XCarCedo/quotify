from rest_framework import serializers

from .models import Quote, QuoteAuthor, Tag


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuoteAuthor
        fields = "__all__"


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"


class QuoteSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Quote
        fields = "__all__"
