from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView
from lib import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(pattern_name='book_list'), name='index'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='lib/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('books/', views.book_list, name='book_list'),
    path('books/create/', views.book_create, name='book_create'),
    path('books/edit/<int:book_id>/', views.book_edit, name='book_edit'),
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),
    path('books/<int:book_id>/loan/', views.loan_request, name='loan_request'),
    path('my-loans/', views.my_loans, name='my_loans'),
    path('member/', views.member_list, name='member_list'),
    path('books/<int:pk>/delete', views.book_delete, name='book_delete'),
]