import pathlib
from typing import Type

from django.core.management.base import (
    BaseCommand,
    CommandError,
    CommandParser,
)

from quotes.models import Quote, QuoteAuthor, Tag

from ._collectors import (
    JsonQuoteCollector,
    QuoteCollector,
)

collectors: dict[str, Type[QuoteCollector]] = {
    ".json": JsonQuoteCollector,
}


class Command(BaseCommand):
    help: str = (
        "Collect's quotes and add's them to the Quote model if an appropriate Collector"
        "exists in the collectors registery"
    )

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument(
            "file_path",
            type=pathlib.Path,
            help="Path to the file that contains the quotes data",
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            help="If set, cleras all the data before inserting new ones",
        )

    def handle(self, *args, **options) -> str | None:
        ## Fetch the data  using the appropriate collector
        self.stdout.write("Getting the data from appropriate collector...")

        file_path: pathlib.Path = options["file_path"]
        if not file_path.exists():
            raise CommandError(
                f"The data file doesns't seem to appear at {file_path}"
            )

        responsible_collector = collectors.get(file_path.suffix)
        if not responsible_collector:
            raise CommandError(
                "There's no QuoteCollector class available for file extension '{file_path.suffix}'"
            )

        data = responsible_collector(file_path).collect()

        self.stdout.write(self.style.SUCCESS("Done."))
        ## Remove the old data if the flag is set
        if options["clear"]:
            self.stdout.write(
                self.style.WARNING(
                    "Clearing all the previous data from Author, QuoteAuthor, Tags"
                )
            )
            Tag.objects.all().delete()
            QuoteAuthor.objects.all().delete()
            Quote.objects.all().delete()
            self.stdout.write(self.style.SUCCESS("Done."))

        ## Use the fetched data from collector to instantiate and create model objects
        self.stdout.write(
            "Bulk creating Tag objects and creating new QuoteAuthor, Tag models if there's any..."
        )

        added_quotes: int = 0

        for row in data:
            # Get the comme seperated tags (if there's any) and instantiate
            # a list of Tag objects representing them
            tags_str = row.get("tags")
            tags: list[Tag] = []

            if tags_str:
                # Split, strip, and get or create Tag objects in one line
                tags = [
                    Tag.objects.get_or_create(name=tag.strip().lower())[0]
                    for tag in tags_str.split(",")
                ]

            # Get the source link
            source = row.get("source")
            # Get the author and use an already existing model if it exists or just create one
            author = QuoteAuthor.objects.get_or_create(
                name=row.get("author"),
            )[0]
            # Instantiate an object based on the gathered info and add it to the list
            quote = Quote(author=author, text=row["text"], source=source)
            quote.save()
            quote.tags.set(tags)

            added_quotes += 1

        self.stdout.write(
            self.style.SUCCESS(f"Done. Created {added_quotes} new objects.")
        )
