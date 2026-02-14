from django.db import models


class QuoteAuthor(models.Model):
    name = models.CharField(max_length=300)

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Quote(models.Model):
    author = models.ForeignKey(
        QuoteAuthor, on_delete=models.CASCADE, related_name="quotes"
    )
    tags = models.ManyToManyField(
        Tag,
        related_name="quotes",
        blank=True,
    )

    text = models.CharField(max_length=1000)
    source = models.CharField(max_length=1000, blank=True, null=True)

    def __str__(self):
        return f'"{self.text}" - {self.author}'
