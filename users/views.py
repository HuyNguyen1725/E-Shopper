from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from .forms import RegisterForm, UpdateForm
from .models import User




def login_view(request):
    if request.method == "POST":
        login_form = AuthenticationForm(request, data=request.POST)
        if login_form.is_valid():
            user = login_form.get_user()
            login(request, user)
            request.session["user_id"] = user.id
            return redirect("home")
        register_form = RegisterForm(request.POST, request.FILES)
        if register_form.is_valid():
            user = register_form.save(commit=False)
            user.set_password(register_form.cleaned_data.get("password"))
            user.is_superuser = False
            user.is_staff = False
            user.save()
    else:
        login_form = AuthenticationForm()
        register_form = RegisterForm()
    return render(request, "users/login.html", {'login_form': login_form, 'form': register_form})


def logout_view(request):
    logout(request)
    return redirect("login")

def account(request):
    if request.method == "POST":
        user_id = request.session.get("user_id")
        user = User.objects.get(id=user_id)
        update_form = UpdateForm(request.POST, request.FILES)
        if update_form.is_valid():
            if update_form.cleaned_data.get("username"):
                user.username = update_form.cleaned_data.get("username")
                user.save()
            if update_form.cleaned_data.get("email"):
                user.email = update_form.cleaned_data.get("email")
                user.save()
            if update_form.cleaned_data.get("password"):
                user.set_password(update_form.cleaned_data.get("password"))
                user.save()
            if update_form.cleaned_data.get("avatar"):
                user.avatar = update_form.cleaned_data.get("avatar")
                user.save()
            return redirect("login")
    else:
        update_form = UpdateForm()
    return render(request, "users/account.html", {'form': update_form})

def delete_view(request):
    user = User.objects.get(id=request.user.id)
    User.objects.filter()

