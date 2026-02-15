import random
from typing import Iterable

from .models import Quote, QuoteAuthor, Tag

quote_count: int = Quote.objects.count()


def random_quote(
    tags: Tag | Iterable[Tag] | None = None,
    authors: QuoteAuthor | Iterable[QuoteAuthor] | None = None,
) -> Quote:
    qs = Quote.objects.all()

    if tags is not None:
        if isinstance(tags, Tag):
            qs = qs.filter(tags=tags)
        else:
            qs = qs.filter(tags__in=tags)

    if authors is not None:
        if isinstance(authors, QuoteAuthor):
            qs = qs.filter(author=authors)
        else:
            qs = qs.filter(author__in=authors)

    if qs.count() < 1:
        raise Exception("Couldn't find any quotes based on these filters.")

    return qs[random.randint(0, qs.count() - 1)]
