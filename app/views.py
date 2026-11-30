"""
Definition of views.
"""
from datetime import datetime
from django.http import HttpRequest
from django.contrib.auth.forms import UserCreationForm
from .models import Blog, Comment
from django.shortcuts import render, redirect
from .forms import ReviewForm, CommentForm, BlogForm

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title':'Главная',
            'year':datetime.now().year,
        }
    )

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title':'Контакты',
            'message':'Страница с нашими контактами.',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'О нас',
            'message':'Сведения о клубе.',
            'year':datetime.now().year,
        }
    )

def links(request):
    """Renders the links page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/links.html',
        {
            'title':'Полезные ресурсы',
            'message':'Сайты, которые пригодятся любителям шашек.',
            'year':datetime.now().year,
        }
    )
def pool(request):
    """Renders the feedback page and processes form data."""
    assert isinstance(request, HttpRequest)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            
            data = form.cleaned_data
            return render(
                request,
                'app/pool.html',
                {
                    'title': 'Обратная связь',
                    'year': datetime.now().year,
                    'form': None, 
                    'data': data, 
                }
            )
    else:
        
        form = ReviewForm()
    return render(
        request,
        'app/pool.html',
        {
            'title': 'Обратная связь',
            'year': datetime.now().year,
            'form': form, 
        }
    )
def registration(request):
    """Renders the registration page."""
    assert isinstance(request, HttpRequest)
    
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False
            reg_f.is_active = True
            reg_f.is_superuser = False
            reg_f.date_joined = datetime.now()
            reg_f.last_login = datetime.now()
            reg_f.save()
            return redirect('home')
    else:
        regform = UserCreationForm()
        
    return render(
        request,
        'app/registration.html',
        {
            'regform': regform,
            'year': datetime.now().year,
        }
    )
def blog(request):
    """Renders the blog page."""
    assert isinstance(request, HttpRequest)
    posts = Blog.objects.all() # запрос на выбор всех статей блога из модели
    return render(
        request,
        'app/blog.html',
        {
            'title': 'Блог',
            'posts': posts, # передача списка статей в шаблон веб-страницы
            'year': datetime.now().year,
        }
    )

def blogpost(request, parametr):
    """Renders the blogpost page."""
    assert isinstance(request, HttpRequest)
    post_1 = Blog.objects.get(id=parametr)
    comments = Comment.objects.filter(post=parametr) # Получаем все комментарии к статье
    
    if request.method == "POST": # после отправки данных формы
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user # Автор - текущий пользователь
            comment_f.date = datetime.now() # Текущая дата
            comment_f.post = Blog.objects.get(id=parametr) # Привязка к статье
            comment_f.save()
            return redirect('blogpost', parametr=post_1.id) # Переадресация на ту же страницу
    else:
        form = CommentForm() # Создание пустой формы

    return render(
        request,
        'app/blogpost.html',
        {
            'post_1': post_1,
            'comments': comments, # Передаем комментарии
            'form': form,         # Передаем форму
            'year': datetime.now().year,
        }
    )
def newpost(request):
    """Renders the new post page."""
    assert isinstance(request, HttpRequest)
    
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES) # Передаем и данные, и файлы
        if form.is_valid():
            form.save()
            return redirect('blog') # Переадресация на страницу блога
    else:
        form = BlogForm()
        
    return render(
        request,
        'app/newpost.html',
        {
            'form': form,
            'year': datetime.now().year,
        }
    )

def videopost(request):
    """Renders the video page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/videopost.html',
        {
            'title': 'Видео',
            'year': datetime.now().year,
        }
    )