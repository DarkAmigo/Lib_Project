from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=255)
    isbn = models.CharField(max_length=25, unique=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    year = models.IntegerField()
    available_copies = models.IntegerField(default=1)

    def __str__(self):
        return self.title
