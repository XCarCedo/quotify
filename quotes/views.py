from typing import Type

from django.db.models import Model
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.views import View
from rest_framework import request
from rest_framework.response import Response
from rest_framework.views import APIView

from . import serializers, utils
from .models import QuoteAuthor, Tag


def resolve_params(params: str | None) -> list[str] | None:
    if not params:
        return None

    return [param.strip() for param in params.split(",") if param.strip()]


class QuoteView(View):
    pass


class QuoteAPIView(APIView):
    def get(self, request: request.Request, *args, **kwargs):
        tags = resolve_params(request.query_params.get("tags"))
        authors = resolve_params(request.query_params.get("authors"))

        obj_tags = []
        obj_authors = []

        # If there's
        if tags:
            for tag in tags:
                if tag.isdigit():
                    obj_tags.append(get_object_or_404(Tag, id=int(tag)))
                else:
                    qs = Tag.objects.filter(name__icontains=tag)
                    result = qs.first()
                    if result is None:
                        raise Http404

                    obj_tags.append(qs.first)

        if authors:
            for author in authors:
                if author.isdigit():
                    obj_authors.append(
                        get_object_or_404(QuoteAuthor, id=int(author))
                    )
                else:
                    qs = QuoteAuthor.objects.filter(name__icontains=author)
                    result = qs.first()
                    if result is None:
                        raise Http404

                    obj_authors.append(qs.first())

        # obj_tags, obj_authors = list(
        #     map(lambda x: None if x == [] else x, (obj_tags, obj_authors))
        # )

        rand_quote = serializers.QuoteSerializer(
            utils.random_quote(obj_tags, obj_authors)
        )

        return Response(rand_quote.data)
