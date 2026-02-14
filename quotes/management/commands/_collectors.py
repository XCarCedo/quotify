import json
import pathlib
from typing import Protocol


class QuoteCollector(Protocol):
    file_path: pathlib.Path

    def __init__(self, file_path: pathlib.Path) -> None: ...
    def collect(self, *args, **kwargs) -> list[dict[str, str]]: ...


class JsonQuoteCollector:
    def __init__(self, file_path: pathlib.Path) -> None:
        self.file_path = file_path

    def collect(self, *args, **kwargs) -> list[dict[str, str]]:
        with open(self.file_path, mode="r") as file:
            json_datafile = json.load(file)

        return json_datafile
