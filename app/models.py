from django.db import models
from django.contrib import admin
from datetime import datetime
from django.urls import reverse 
from django.contrib.auth.models import User

class Blog(models.Model):
    title = models.CharField(max_length=100, unique_for_date="posted", verbose_name="Заголовок")
    description = models.TextField(verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Опубликована")
    image = models.FileField(default='temp.jpg', verbose_name="Путь к картинке", upload_to='', blank=True, null=True)

    
    def get_absolute_url(self):
        return reverse("home") 

    def __str__(self):
        return self.title

    class Meta:
        db_table = "Posts"
        ordering = ["-posted"]
        verbose_name = "статья блога"
        verbose_name_plural = "статьи блога"

admin.site.register(Blog)
class Comment(models.Model):
    text = models.TextField(verbose_name="Текст комментария")
    date = models.DateTimeField(default=datetime.now, verbose_name="Дата добавления")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    post = models.ForeignKey(Blog, on_delete=models.CASCADE, verbose_name="Статья")

    def __str__(self):
        return f"Комментарий от {self.author} к статье {self.post.title}"

    class Meta:
        db_table = "Comments"
        ordering = ["-date"] # Сортировка по убыванию даты (новые сверху)
        verbose_name = "комментарий"
        verbose_name_plural = "комментарии"

# Регистрируем модель в админке (чтобы видеть комментарии)
admin.site.register(Comment)