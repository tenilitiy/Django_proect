"""
Definition of forms.
"""

from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _
from .models import Comment, Blog

class BootstrapAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label="Имя пользователя", max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Имя пользователя'}))
    password = forms.CharField(label=_("Пароль"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder':'Пароль'}))
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _



class ReviewForm(forms.Form):
    """Форма обратной связи для сайта Дамка"""
    
   
    name = forms.CharField(
        label='Ваше имя',
        max_length=50,
        min_length=2,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Иван'})
    )

    
    age = forms.IntegerField(
        label='Ваш возраст',
        required=False,  
        min_value=10,
        max_value=120,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '18'})
    )

    
    RATING_CHOICES = [
        ('5', 'Отлично'),
        ('4', 'Хорошо'),
        ('3', 'Нормально'),
        ('2', 'Плохо'),
        ('1', 'Ужасно'),
    ]
    rating = forms.ChoiceField(
        label='Оцените сайт',
        choices=RATING_CHOICES,
        widget=forms.RadioSelect() 
    )

    
    SECTION_CHOICES = [
        ('index', 'Главная страница'),
        ('about', 'О нас'),
        ('links', 'Полезные ресурсы'),
    ]
    favorite_section = forms.ChoiceField(
        label='Какой раздел вам понравился больше всего?',
        choices=SECTION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

   
    FEATURES_CHOICES = [
        ('design', 'Дизайн'),
        ('content', 'Содержание'),
        ('usability', 'Удобство использования'),
    ]
    features = forms.MultipleChoiceField(
        label='Что бы вы улучшили?',
        choices=FEATURES_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )

    
    message = forms.CharField(
        label='Ваши пожелания и отзыв',
        min_length=10,
        max_length=500,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Напишите здесь...'})
    )
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Ваш комментарий"}
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Напишите ваш комментарий здесь...'}),
        }
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'description', 'image', 'content')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }