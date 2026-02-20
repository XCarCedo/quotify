from typing import Type, TypeVar

from django.db.models import Model
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.views import View
from rest_framework import request
from rest_framework.response import Response
from rest_framework.views import APIView

from . import serializers, utils
from .models import QuoteAuthor, Tag

T = TypeVar("T", bound=Model)


def resolve_params(params: str) -> list[str]:
    return [param.strip() for param in params.split(",") if param.strip()]


def search_model_with_id_name(
    model: Type[T], search_query: str | None
) -> list[T] | None:
    """Seperates search_query by comma and tries to first fetch it from the given model
    with id if its a digit, if not then tries to search it in the name of that given model
    then returns a list of model instances fetched using ids, names from that model

    Args:
        model (Type[Model]): the model to fetch objects from
        search_query (str | None): the string query containing ids and names seperated by
        comma (e.g "12,buddha,god")

    Raises:
        Http404: in case the search query wasn't a digit and there wasn't
        a similiar match searching using the name

    Returns:
        list[Model] | None: list of objects fetched or None if search_query was None
    """
    # search_query is always None if there's nothing passed
    if search_query is None:
        return

    # seperates and strips the search_query
    query_list = resolve_params(search_query)

    model_objects_fetched = []
    for part in query_list:
        if part.isdigit():
            model_objects_fetched.append(
                get_object_or_404(model, id=int(part))
            )
        else:
            qs = model.objects.filter(name__icontains=part)
            result = qs.first()
            if result is None:
                raise Http404

            model_objects_fetched.append(result)

    return model_objects_fetched


class QuoteView(View):
    def get(self, request, *args, **kwargs):
        tags = request.GET.get("tags")
        authors = request.GET.get("authors")

        obj_tags = search_model_with_id_name(Tag, tags)
        obj_authors = search_model_with_id_name(QuoteAuthor, authors)

        rand_quote = serializers.QuoteSerializer(
            utils.random_quote(obj_tags, obj_authors)
        )

        print(rand_quote.data)
        return render(
            request, "index.html", context={"quote": rand_quote.data}
        )


class QuoteAPIView(APIView):
    def get(self, request: request.Request, *args, **kwargs):
        tags = request.query_params.get("tags")
        authors = request.query_params.get("authors")

        obj_tags = search_model_with_id_name(Tag, tags)
        obj_authors = search_model_with_id_name(QuoteAuthor, authors)

        rand_quote = serializers.QuoteSerializer(
            utils.random_quote(obj_tags, obj_authors)
        )

        return Response(rand_quote.data)
