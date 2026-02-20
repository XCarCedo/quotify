# Quotify
Quotify is a simple quote generator website that also supports API requests. See the API section for more.

## Features
- Extensible
- Pre-written abstractions for creating new collectors for additional file extensions
- Uses Django’s command system for convenience
- API support
- Filtering & querying through both the static site and the API

# Structure
The abstractions and structure for adding new quote datasets are already laid out in the `management/commands` folder of the `quotes` app for convenience. This allows you to easily run the collector using `uv run manage.py collectquotes`.

There is one Protocol abstraction for adding new collectors in `_collectors.py`. A collector is responsible for handling a specific file extension (e.g. `.txt`, `.csv`, `.json`) and returning the parsed data in a `list[dict]` format like the following:

```python
[
    {
        "text": "...",
        "author": "John F. Kennedy",
        "tags": ["test", "test2"],  # Tags are optional
        "source": "https://github.com/XCarCedo/quotify"  # Source is optional
    },
    ...
]
```

# Filtering and querying
Both the static HTML view and the API endpoints support querying and filtering using the following format:

`localhost/api?tags=1,2,abc&authors=1,2,abc`

This works by creating new QuoteAuthor and Tag objects whenever a new one is found by name. This way, the same authors and tags can be linked together across multiple datasets as long as their names match.
# Setup
```bash
git clone https://github.com/XCarCedo/quotify.git
cd quotify

pip install uv
# Skip if uv is already installed

uv sync
uv run manage.py migrate
uv run manage.py runserver
```
# API
The API is accessible at `localhost/api`. There are two optional URL query parameters: `tags` and `authors`. Each can be provided as one or more values, either by ID or by name.