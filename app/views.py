from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views import View
from django.db.models import Count
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.decorators import method_decorator
from . models import Book
from . forms import SignupForm, SigninForm

# Create your views here.
def home(request):
    featuredBooks = Book.objects.filter(featured=True)
    topSellers = Book.objects.filter(topSeller=True)
    return render(request, "app/home.html", locals())

class CategoryView(View):
    def get(self, request, val):
        book = Book.objects.filter(category=val)
        title = Book.objects.filter(category=val).values('title')
        return render(request, "app/category.html", locals())

class SearchView(View):
    def get(self, request):
        return render(request, "app/search.html", locals())
    
class SignupView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = SignupForm()
        return render(request, "app/signup.html", {'form': form})

    def post(self, request):
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('signupSuccess')
        return render(request, "app/signup.html", {'form': form})

class SignupSuccessView(View):
    def get(self, request):
        return render(request, "app/signupSuccess.html", locals())
    
class SigninView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = SigninForm()
        return render(request, "app/signin.html", {'form': form})

    def post(self, request):
        form = SigninForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
        return render(request, "app/signin.html", {'form': form})

@method_decorator(login_required, name='dispatch')
class ProfileView(View):
    def get(self, request):
        return render(request, "app/profile.html", locals())
    
@method_decorator(login_required, name='dispatch')
class ChangePwdView(View):
    def get(self, request):
        return render(request, "app/changePwd.html", locals())

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')
