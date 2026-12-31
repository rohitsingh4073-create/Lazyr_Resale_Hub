from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import RegisterUserForm
from sales.models import Member
import logging


logger = logging.getLogger(__name__)



# Create your views here.
def login_user(request):
    if request.method == "POST":
        try:
            username = request.POST.get("username")
            password = request.POST.get("password")

            logger.error("LOGIN DEBUG: Step 1 - POST received")

            user = authenticate(
                request,
                username=username,
                password=password
            )

            logger.error("LOGIN DEBUG: Step 2 - Authentication completed")

            if user is not None:
                login(request, user)
                logger.error("LOGIN DEBUG: Step 3 - Login completed")
                return redirect('sales')

            logger.error("LOGIN DEBUG: Invalid credentials")
            messages.error(request, "Invalid credentials")
            return redirect('login')

        except Exception:
            logger.exception("LOGIN DEBUG: Exception occurred")
            raise

    return render(request, 'login.html', {})

def logout_user(request):
    logout(request)
    messages.success(request, ("Logged out successfully."))
    return redirect('home')

def register_user(request):
    if (request.method == "POST"):
        form = RegisterUserForm(request.POST)
        if (form.is_valid):
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(username=username, password=password)
            login(request, user)

            new_member = Member.objects.create(username = username)

            messages.success(request, ('Registration Successful'))
            return redirect('sales')
    else:
        form = RegisterUserForm()

    return render(request, 'register.html', {'form':form})
