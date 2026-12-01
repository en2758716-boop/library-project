from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Book, Loan
from django.contrib.auth import login
from .forms import BookForm, SignupForm


def book_list(request):
    q = request.GET.get("q", "")
    books = Book.objects.all()

    if q:
        genre_codes = []
        for code, name in Book._meta.get_field("genre").choices:
            if q.lower() in name.lower():
                genre_codes.append(code)

        books = books.filter(
            Q(title__icontains=q) |
            Q(author__first_name__icontains=q) |
            Q(author__last_name__icontains=q) |
            Q(genre__in=genre_codes)
        )

    return render(request, "lib/book_list.html", {"books": books})


def book_create(request):
    form = BookForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("book_list")

    return render(request, "lib/book_form.html", {"form": form})

def book_edit(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    form = BookForm(request.POST or None, instance=book)

    if form.is_valid():
        form.save()
        return redirect("book_list")

    return render(request, "lib/book_form.html", {"form": form, "book": book})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    loans = Loan.objects.filter(book=book)
    return render(request, "lib/book_detail.html", {"book": book, "loans": loans})

@login_required
@require_POST
def loan_request(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.available:
        Loan.objects.create(member=request.user, book=book, loan_date=timezone.now().date())
        book.available = False
        book.save()
    return redirect("my_loans")


@login_required
def my_loans(request):
    loans = Loan.objects.filter(member=request.user).order_by("-loan_date")
    return render(request, "lib/my_loans.html", {"loans": loans})

def signup(request):
    form = SignupForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("book_list")
    return render(request, "lib/signup.html", {"form": form})

@login_required
def member_list(request):
    from django.contrib.auth.models import User

    members = User.objects.all()

    return render(
        request,
    'lib/member_list.html',
    {'members': members}
)
@login_required
@require_POST
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect("book_list")