from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Category, Photo
from .forms import PhotоForm

def index(request):
    category = Category.objects.all()
    return render(request,
                  'tour/index.html',
                  {"category": category})


def category_list(request):
    category = Category.objects.all()
    return render(request,
                  'tour/categories.html',
                  {"category": category})


def category_gallery(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    photos = Photo.objects.filter(category=category)
    form = PhotоForm()
    return render(request,
                  'tour/contest-details.html',
                  {'category': category,
                   'photos': photos,
                   'form': form
                   })


def index(request):
    category = Category.objects.all()
    return render(request, 'tour/index.html', {"category": category})

def category_list(request):
    category = Category.objects.all()
    return render(request, 'tour/categories.html', {"category": category})

def category_gallery(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    photos = Photo.objects.filter(category=category).order_by('-date')
    form = PhotоForm()  # пустая форма для блока “Добавить фото”
    return render(request, 'tour/contest-details.html', {
        'category': category,
        'photos': photos,
        'form': form
    })

@login_required(login_url='login')
def add_photo_to_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        form = PhotоForm(request.POST, request.FILES)
        if form.is_valid():
            new_photo = form.save(commit=False)
            new_photo.category = category
            # author в базе сейчас строка — подставим имя вошедшего пользователя
            new_photo.author = request.user.username
            new_photo.save()
    return redirect('category_gallery', category_id=category_id)

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()          # создаёт пользователя
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request,
                  'tour/signup.html',
                  {'form': form})
