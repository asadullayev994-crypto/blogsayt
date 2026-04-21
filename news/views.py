from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from .models import News, Category, Like, Comment


# HOME
def home(request):
    news = News.objects.all()
    categories = Category.objects.all()

    return render(request, 'home.html', {
        'news': news,
        'categories': categories,
        'query': ""
    })


# DETAIL
def detail(request, id):
    news = get_object_or_404(News, id=id)
    categories = Category.objects.all()
    comments = Comment.objects.filter(news=news)
    likes_count = Like.objects.filter(news=news).count()

    liked = False
    if request.user.is_authenticated:
        liked = Like.objects.filter(user=request.user, news=news).exists()

    return render(request, 'detail.html', {
        'news': news,
        'categories': categories,
        'comments': comments,
        'likes_count': likes_count,
        'liked': liked
    })


# CATEGORY
def category_view(request, id):
    news = News.objects.filter(category_id=id)
    categories = Category.objects.all()

    return render(request, 'home.html', {
        'news': news,
        'categories': categories,
        'query': ""
    })


# SEARCH
def search_view(request):
    query = request.GET.get('q', '')
    categories = Category.objects.all()

    news = News.objects.all()

    if query:
        news = news.filter(
            Q(title__icontains=query) |
            Q(text__icontains=query)
        )

    return render(request, 'home.html', {
        'news': news,
        'categories': categories,
        'query': query
    })


# LIKE (TOGGLE)
@login_required(login_url='login')
def like_news(request, id):
    news = get_object_or_404(News, id=id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        news=news
    )

    if not created:
        like.delete()

    return redirect('detail', id=id)


# COMMENT
@login_required(login_url='login')
def add_comment(request, id):
    news = get_object_or_404(News, id=id)

    if request.method == "POST":
        text = request.POST.get('text')

        if text and text.strip():
            Comment.objects.create(
                user=request.user,
                news=news,
                text=text
            )

    return redirect('detail', id=id)


# REGISTER
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            return render(request, 'register.html', {'error': "Parollar mos emas"})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': "Username band"})

        User.objects.create_user(username=username, password=password)

        return redirect('login')

    return render(request, 'register.html')


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')

        return render(request, 'login.html', {'error': "Login xato"})

    return render(request, 'login.html')