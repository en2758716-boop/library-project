from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_year = models.IntegerField()
    birthplace = models.CharField(max_length=200)

    def __str__(self):
        return self.first_name + " " + self.last_name


class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    publisher = models.CharField(max_length=200)
    publication_date = models.DateField()
    genre = models.CharField(max_length=3, choices=(
        ('sfi', 'Science Fiction'),
        ('sci', 'Science'),
        ('fan', 'Fantasy'),
        ('nov', 'Novel'),
    ))
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Loan(models.Model):
    member = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    loan_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    fine = models.IntegerField(default=0)

    def __str__(self):
        return self.book.title
