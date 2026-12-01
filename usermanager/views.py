from django.contrib.auth import login
from django.shortcuts import render, redirect
from lib.forms import SignupForm


def signup(request):
    form = SignupForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("book_list")
    return render(request, "usermanager/signup.html", {"form": form})