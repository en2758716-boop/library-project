from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Author, Book, Loan

admin.site.register(Author)
admin.site.register(Book)

@admin.action(description="ثبت بازگشت کتاب و محاسبه جریمه")
def return_books(modeladmin, request, queryset):
    today = timezone.localdate()

    for loan in queryset.filter(return_date__isnull=True):
        due_date = loan.loan_date + timedelta(days=14)
        overdue_days = max((today - due_date).days, 0)

        loan.return_date = today
        loan.fine = overdue_days * 1000
        loan.save()

        loan.book.available = True
        loan.book.save()


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        'member',
        'book',
        'loan_date',
        'return_date',
        'fine',
)

actions = [return_books]